from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
from rasa_sdk.events import SlotSet
import datetime
import json
import os
import requests
from actions.protocolos_911 import Protocolos911

# ============================================
#PROTOCOLOS DE EMERGENCIAS 911 - P.A.K.I.S BOT - UNIVERSIDAD POLITECNICA DE GOMEZ PALACIO
#LOS ARCHIVOS ESTAN DOCUMENTADOS PARA MEJOR ENTENDIMIENTO
# ============================================

OLLAMA_API_URL = "http://localhost:11434/api/chat"
MODELO_OLLAMA = "llama3.2:3b"
HISTORIAL_FILE = "historial_emergencias.json"

def generar_respuesta_ollama(prompt: str, system_prompt: str = "", temperatura: float = 0.2, max_tokens: int = 250):
    """
    Genera respuesta usando Ollama con sistema híbrido
    - Temperatura baja (0.1-0.2) = Apegado a protocolo
    - Temperatura media (0.3-0.4) = Natural y empático
    """
    if not verificar_ollama_disponible():
        return None
    
    try:
        payload = {
            "model": MODELO_OLLAMA,
            "messages": [
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "stream": False,
            "options": {
                "temperature": temperatura,
                "num_predict": max_tokens,
                "top_p": 0.9,
                "repeat_penalty": 1.2
            }
        }
        
        response = requests.post(OLLAMA_API_URL, json=payload, timeout=30)
        
        if response.status_code == 200:
            data = response.json()
            texto = data['message']['content'].strip()
            
            # Limpiar frases genéricas prohibidas
            frases_prohibidas = [
                "Lo siento, no puedo",
                "lo siento, no puedo",
                "no puedo proporcionar",
                "consulte a un profesional",
                "busque ayuda profesional"
            ]
            
            for frase in frases_prohibidas:
                if frase.lower() in texto.lower():
                    return None  # Forzar fallback al protocolo
            
            return texto
        else:
            return None
            
    except Exception as e:
        print(f"❌ Error Ollama: {e}")
        return None


def generar_respuesta_empatica_ollama(tipo_emergencia: str, protocolo: dict, mensaje_usuario: str, historial: List[str]) -> str:
    """
    Usa Ollama para dar respuestas empáticas manteniendo el protocolo
    """
    
    instrucciones_protocolo = protocolo.get("instrucciones_secuenciales", {})
    preguntas_protocolo = protocolo.get("preguntas_triage", [])
    
    # Extraer información clave del protocolo
    info_protocolo = []
    for key, valor in list(instrucciones_protocolo.items())[:3]:
        info_protocolo.append(valor)
    
    contexto = "\n".join(historial[-6:])
    
    system_prompt = f"""Eres un operador 911 PROFESIONAL y EMPÁTICO en México.

EMERGENCIA ACTUAL: {tipo_emergencia}

PROTOCOLO OFICIAL (DEBES SEGUIRLO):
{chr(10).join(info_protocolo[:2])}

PREGUNTAS DEL PROTOCOLO:
{chr(10).join(preguntas_protocolo[:2])}

TU MISIÓN:
1. Responde con EMPATÍA pero manteniendo PROFESIONALISMO
2. Usa el PROTOCOLO como base
3. Lenguaje NATURAL mexicano
4. Máximo 80 palabras
5. Si el usuario está ansioso, tranquilízalo brevemente
6. NUNCA digas "lo siento, no puedo ayudar"

REGLAS ESTRICTAS:
- SÍ puedes y DEBES dar instrucciones del protocolo
- Mantén tono calmado y profesional
- Confirma que unidades van en camino
- Si no sabes algo, pregunta del protocolo"""

    prompt = f"""CONTEXTO RECIENTE:
{contexto}

MENSAJE DEL USUARIO: {mensaje_usuario}

Responde como operador 911 empático siguiendo el protocolo (máximo 80 palabras):"""

    respuesta = generar_respuesta_ollama(
        prompt=prompt,
        system_prompt=system_prompt,
        temperatura=0.3,  # Más natural
        max_tokens=150
    )
    
    return respuesta

def verificar_ollama_disponible():
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=2)
        return response.status_code == 200
    except:
        return False


def obtener_historial_conversacion(tracker: Tracker, max_mensajes: int = 10) -> List[str]:
    eventos = tracker.events
    historial = []
    
    for evento in eventos[-max_mensajes*2:]:
        if evento.get('event') == 'user':
            texto = evento.get('text', '')
            if texto and len(texto) < 400:
                historial.append(f"Usuario: {texto}")
        elif evento.get('event') == 'bot':
            texto = evento.get('text', '')
            if texto and len(texto) < 400:
                historial.append(f"Operador: {texto}")
    
    return historial[-max_mensajes:]


def detectar_situacion_critica(mensaje: str) -> dict:
    """
    Detecta situaciones críticas en el mensaje del usuario
    Retorna: {"critica": bool, "tipo": str, "keywords": list}
    """
    mensaje = mensaje.lower()
    
    # SANGRADO
    if any(word in mensaje for word in ["sangra", "sangre", "sangrando", "hemorragia", "sangrado"]):
        return {
            "critica": True,
            "tipo": "sangrado",
            "keywords": ["sangra", "sangre"],
            "urgencia": "ALTA"
        }
    
    # NO RESPIRA / RESPIRACIÓN
    if any(word in mensaje for word in ["no respira", "dificultad para respirar", "no puede respirar", "falta aire", "ahoga", "asfixia"]):
        return {
            "critica": True,
            "tipo": "respiracion",
            "keywords": ["no respira", "respiración"],
            "urgencia": "MAXIMA"
        }
    
    # INCONSCIENTE
    if any(word in mensaje for word in ["inconsciente", "desmayó", "no despierta", "no responde"]):
        return {
            "critica": True,
            "tipo": "inconsciente",
            "keywords": ["inconsciente"],
            "urgencia": "MAXIMA"
        }
    
    # CONVULSIONES
    if any(word in mensaje for word in ["convulsion", "temblores", "espasmos", "sacude"]):
        return {
            "critica": True,
            "tipo": "convulsiones",
            "keywords": ["convulsiones"],
            "urgencia": "ALTA"
        }
    
    # QUEMADURAS
    if any(word in mensaje for word in ["quemadura", "quemado", "quema"]):
        return {
            "critica": True,
            "tipo": "quemaduras",
            "keywords": ["quemaduras"],
            "urgencia": "ALTA"
        }
    
    # DOLOR INTENSO
    if any(word in mensaje for word in ["dolor intenso", "duele mucho", "dolor fuerte"]):
        return {
            "critica": True,
            "tipo": "dolor",
            "keywords": ["dolor intenso"],
            "urgencia": "MEDIA"
        }
    
    return {
        "critica": False,
        "tipo": None,
        "keywords": [],
        "urgencia": None
    }


def generar_respuesta_situacion_critica(tipo_situacion: str, protocolo: dict) -> str:
    """
    Genera respuesta DIRECTA del protocolo según situación crítica
    """
    
    if tipo_situacion == "sangrado":
        control = protocolo.get("control_hemorragia", [])
        if control:
            return "🩸 **SANGRADO - ACTÚE AHORA:**\n\n" + "\n".join(control) + "\n\n🚑 Continúe presionando hasta que lleguen unidades."
        return "🩸 **CONTROL SANGRADO:**\n1️⃣ Presión DIRECTA sobre herida\n2️⃣ Tela limpia\n3️⃣ Presione FUERTE y CONSTANTE\n4️⃣ NO retire tela aunque se empape\n5️⃣ Eleve extremidad si es brazo/pierna\n\n🚑 Unidades en camino."
    
    if tipo_situacion == "respiracion":
        rcp = protocolo.get("rcp_completo") or protocolo.get("rcp_paso_a_paso", [])
        if rcp:
            return "🫀 **DIFICULTAD RESPIRAR - CRÍTICO:**\n\n" + "\n".join(rcp[:15]) + "\n\n🚑 NO SE DETENGA. Unidades en camino."
        return "🫀 **NO RESPIRA:**\n1️⃣ Persona boca arriba\n2️⃣ Incline cabeza atrás\n3️⃣ Verifique si respira\n4️⃣ Si NO respira: Inicie compresiones pecho\n5️⃣ Centro pecho, presione FUERTE\n6️⃣ 2 compresiones por segundo\n\n🚑 Continue hasta ayuda llegue."
    
    if tipo_situacion == "inconsciente":
        return "🚨 **PERSONA INCONSCIENTE:**\n\n1️⃣ Verifique si respira (mire pecho, escuche, sienta)\n2️⃣ Si respira: Colóquela de lado\n3️⃣ Si NO respira: Inicie RCP inmediatamente\n4️⃣ Manténgase en línea\n\n🚑 Prepárese para RCP si deja de respirar."
    
    if tipo_situacion == "convulsiones":
        return "⚠️ **CONVULSIONES:**\n\n1️⃣ Despeje área de objetos peligrosos\n2️⃣ NO introduzca nada en boca\n3️⃣ NO intente detener movimientos\n4️⃣ Coloque algo suave bajo cabeza\n5️⃣ Cuando pare: Coloque de lado\n6️⃣ Mida tiempo de convulsión\n\n🚑 Unidades en camino."
    
    if tipo_situacion == "quemaduras":
        return "🔥 **QUEMADURAS:**\n\n1️⃣ Enfríe con agua fresca 10-20 minutos\n2️⃣ NO aplique hielo, mantequilla, cremas\n3️⃣ NO rompa ampollas\n4️⃣ Cubra con paño limpio y seco\n5️⃣ Si quemadura en cara/cuello: DÍGAMELO\n\n🚑 Unidades en camino."
    
    return "Describa qué observa ahora específicamente."


class ActionRespuestaInteligente(Action):
    """Action mejorada con detección automática de situaciones críticas"""
    
    def name(self) -> Text:
        return "action_respuesta_inteligente"
    
    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        

        
        # VALIDAR EMERGENCIA ACTIVA
        emergencia_activa = tracker.get_slot("emergencia_activa")
        tipo_emergencia_anterior = tracker.get_slot("tipo_emergencia")
        ultimo_intent = tracker.latest_message.get('intent', {}).get('name', '')
        ultimo_mensaje = tracker.latest_message.get('text', '')
        
        # Detectar situación crítica PRIMERO
        situacion = detectar_situacion_critica(ultimo_mensaje)
        
        # Si hay situación crítica, responder INMEDIATAMENTE
        if situacion["critica"] and emergencia_activa:
            tipo_emergencia = tipo_emergencia_anterior
            protocolo = Protocolos911.get_protocolo(tipo_emergencia)
            respuesta = generar_respuesta_situacion_critica(situacion["tipo"], protocolo)
            dispatcher.utter_message(text=respuesta)
            return []
        
        # Bloqueo de cambio de emergencia
        if emergencia_activa and tipo_emergencia_anterior:
            tipo_emergencia_map = {
                "emergencia_incendio": "INCENDIO",
                "emergencia_medica": "ATAQUE_CARDIACO",
                "emergencia_seguridad": "ACCIDENTE",
                "emergencia_accidente": "ACCIDENTE",
                "emergencia_intoxicacion": "INTOXICACION",
                "emergencia_ahogamiento": "AHOGAMIENTO",
                "emergencia_electrocucion": "ELECTROCUCION",
                "emergencia_mordedura": "MORDEDURA",
                "emergencia_parto": "PARTO_EMERGENCIA",
                "emergencia_derrame": "ATAQUE_CARDIACO",
                "emergencia_sobredosis": "INTOXICACION",
                "emergencia_arma_blanca": "ACCIDENTE",
                "emergencia_desastre_natural": "INCENDIO",
                "emergencia_atrapado": "ACCIDENTE",
                "persona_no_respira": "PERSONA_NO_RESPIRA",
                "emergencia_asma": "CRISIS_ASMATICA"
            }
            
            tipo_nuevo = tipo_emergencia_map.get(ultimo_intent, "")
            
            if tipo_nuevo and tipo_nuevo != tipo_emergencia_anterior:
                mensaje = "⚠️ **YA HAY UNA EMERGENCIA ACTIVA**\n\n"
                mensaje += f"Estoy atendiendo: {tipo_emergencia_anterior}\n\n"
                mensaje += "Para nueva emergencia:\n"
                mensaje += 'Primero confirme: "ya llegaron las unidades"'
                
                dispatcher.utter_message(text=mensaje)
                return []
        
        # FLUJO NORMAL
        ubicacion = tracker.get_slot("ubicacion")
        numero_personas = tracker.get_slot("numero_personas")
        fase_emergencia = tracker.get_slot("fase_emergencia") or "inicial"
        
        tipo_emergencia_map = {
            "emergencia_incendio": "INCENDIO",
            "emergencia_medica": "ATAQUE_CARDIACO",
            "emergencia_seguridad": "ACCIDENTE",
            "emergencia_accidente": "ACCIDENTE",
            "emergencia_intoxicacion": "INTOXICACION",
            "emergencia_ahogamiento": "AHOGAMIENTO",
            "emergencia_electrocucion": "ELECTROCUCION",
            "emergencia_mordedura": "MORDEDURA",
            "emergencia_parto": "PARTO_EMERGENCIA",
            "emergencia_derrame": "ATAQUE_CARDIACO",
            "emergencia_sobredosis": "INTOXICACION",
            "emergencia_arma_blanca": "ACCIDENTE",
            "emergencia_desastre_natural": "INCENDIO",
            "emergencia_atrapado": "ACCIDENTE",
            "persona_no_respira": "PERSONA_NO_RESPIRA",
            "emergencia_asma": "CRISIS_ASMATICA"
        }
        
        tipo_emergencia = tipo_emergencia_map.get(ultimo_intent, tipo_emergencia_anterior or "ACCIDENTE")
        protocolo = Protocolos911.get_protocolo(tipo_emergencia)
        
        tipo_emergencia = tipo_emergencia_map.get(ultimo_intent, "ACCIDENTE")
        protocolo = Protocolos911.get_protocolo(tipo_emergencia)
        historial = obtener_historial_conversacion(tracker, max_mensajes=10)
        
        # FASE INICIAL (nueva emergencia)
        if fase_emergencia == "inicial":
            self._respuesta_inicial_protocolo(dispatcher, tipo_emergencia, protocolo, ubicacion)
            return [
                SlotSet("fase_emergencia", "triage"),
                SlotSet("tipo_emergencia", tipo_emergencia),
                SlotSet("emergencia_activa", True)
            ]
        
        # FASE TRIAGE
        elif fase_emergencia == "triage":
            # Detectar situación crítica
            situacion = detectar_situacion_critica(ultimo_mensaje)
            if situacion["critica"]:
                respuesta = generar_respuesta_situacion_critica(situacion["tipo"], protocolo)
                dispatcher.utter_message(text=respuesta)
                return []
            
            if not ubicacion:
                dispatcher.utter_message(text="📍 Ubicación urgente: Calle, número, colonia.")
                return []
            
            preguntas_triage = protocolo.get("preguntas_triage", [])
            if preguntas_triage:
                dispatcher.utter_message(text=f"🚨 {preguntas_triage[0]}")
            else:
                dispatcher.utter_message(text="¿Más detalles?")
            
            if len(historial) >= 6:
                return [SlotSet("fase_emergencia", "instrucciones")]
            
            return []
        
        # FASE INSTRUCCIONES
        elif fase_emergencia == "instrucciones":
            situacion = detectar_situacion_critica(ultimo_mensaje)
            if situacion["critica"]:
                respuesta = generar_respuesta_situacion_critica(situacion["tipo"], protocolo)
                dispatcher.utter_message(text=respuesta)
                return []
            
            respuesta = self._dar_instrucciones_protocolo(protocolo, tipo_emergencia)
            dispatcher.utter_message(text=respuesta)
            
            return [SlotSet("fase_emergencia", "seguimiento")]
        
        # FASE SEGUIMIENTO
        else:
            situacion = detectar_situacion_critica(ultimo_mensaje)
            
            # Si es crítico: Protocolo directo
            if situacion["critica"]:
                respuesta = generar_respuesta_situacion_critica(situacion["tipo"], protocolo)
                dispatcher.utter_message(text=respuesta)
                return []
            
            # Intentar respuesta empática con Ollama
            respuesta_ollama = generar_respuesta_empatica_ollama(
                tipo_emergencia,
                protocolo,
                ultimo_mensaje,
                historial
            )
            
            if respuesta_ollama:
                dispatcher.utter_message(text=respuesta_ollama)
                return []
            
            # Fallback: Pregunta del protocolo
            preguntas = protocolo.get("preguntas_triage", [])
            if preguntas:
                dispatcher.utter_message(text=f"🚨 {preguntas[0]}")
            else:
                dispatcher.utter_message(text="¿Qué observa ahora?")
            
            return []
            
            # Preguntar siguiente del protocolo
            preguntas = protocolo.get("preguntas_triage", [])
            if preguntas:
                dispatcher.utter_message(text=f"🚨 {preguntas[0]}")
            else:
                dispatcher.utter_message(text="¿Qué observa ahora?")
            
            return []
    
    def _respuesta_inicial_protocolo(self, dispatcher, tipo_emergencia, protocolo, ubicacion):
        """Respuesta inicial directa del protocolo"""
        
        prioridad = protocolo.get("prioridad")
        instrucciones_inmediatas = protocolo.get("instrucciones_inmediatas", [])
        
        if prioridad in ["MAXIMA_CRITICA", "CRITICA"]:
            confirmacion = f"🚨 **{tipo_emergencia} - CRÍTICO**\n\n"
            confirmacion += "**SIGA ESTAS INSTRUCCIONES AHORA:**\n\n"
            
            for instruccion in instrucciones_inmediatas[:6]:
                confirmacion += f"{instruccion}\n"
            
            confirmacion += f"\n🚑 **Unidades despachadas**\n"
        else:
            confirmacion = f"🚨 **{tipo_emergencia}**\n\n"
            confirmacion += "🚑 Unidades en camino.\n\n"
            
            if instrucciones_inmediatas:
                confirmacion += "**Mientras llegan:**\n"
                for instr in instrucciones_inmediatas[:4]:
                    confirmacion += f"{instr}\n"
        
        if not ubicacion:
            confirmacion += "\n\n📍 **URGENTE - Ubicación exacta:**\n"
            confirmacion += "Dígame: Calle, número, colonia y referencias."
        
        dispatcher.utter_message(text=confirmacion)
    
    def _dar_instrucciones_protocolo(self, protocolo, tipo_emergencia):
        """Instrucciones completas del protocolo"""
        
        instrucciones_seq = protocolo.get("instrucciones_secuenciales", {})
        instrucciones_parto = protocolo.get("instrucciones_parto", [])
        rcp = protocolo.get("rcp_completo") or protocolo.get("rcp_paso_a_paso", [])
        
        if tipo_emergencia == "PARTO_EMERGENCIA" and instrucciones_parto:
            return "🤰 **PARTO:**\n\n" + "\n".join(instrucciones_parto[:25]) + "\n\n🚑 Unidades en camino."
        
        if tipo_emergencia == "PERSONA_NO_RESPIRA" and rcp:
            return "🫀 **RCP:**\n\n" + "\n".join(rcp[:15]) + "\n\n🚑 NO SE DETENGA."
        
        texto = f"**{tipo_emergencia} - INSTRUCCIONES:**\n\n"
        for i, (key, valor) in enumerate(list(instrucciones_seq.items())[:5], 1):
            texto += f"{i}️⃣ {valor}\n\n"
        
        texto += "🚑 Unidades en camino."
        return texto


class ActionPreguntaContextual(Action):
    """Responde preguntas con detección de situaciones críticas"""
    
    def name(self) -> Text:
        return "action_pregunta_contextual"
    
    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        
        ultimo_mensaje = tracker.latest_message.get('text', '')
        tipo_emergencia = tracker.get_slot("tipo_emergencia") or "ACCIDENTE"
        protocolo = Protocolos911.get_protocolo(tipo_emergencia)
        
        # PRIMERO: Detectar situación crítica
        situacion = detectar_situacion_critica(ultimo_mensaje)
        
        if situacion["critica"]:
            respuesta = generar_respuesta_situacion_critica(situacion["tipo"], protocolo)
            dispatcher.utter_message(text=respuesta)
            return []
        
        # Detección de tipo de pregunta
        mensaje_lower = ultimo_mensaje.lower()
        
        if any(word in mensaje_lower for word in ["instrucciones", "ayuda", "consejos", "que hago"]):
            respuesta = self._dar_instrucciones_completas(protocolo, tipo_emergencia)
        elif any(word in mensaje_lower for word in ["tiempo", "tardan", "llegan"]):
            respuesta = "🚑 5-10 minutos según tráfico."
        elif any(word in mensaje_lower for word in ["mover", "muevo"]):
            respuesta = self._responder_movimiento(tipo_emergencia)
        else:
            respuesta = self._respuesta_protocolo_directo(protocolo)
        
        dispatcher.utter_message(text=respuesta)
        return []
    
    def _dar_instrucciones_completas(self, protocolo, tipo_emergencia):
        instrucciones_seq = protocolo.get("instrucciones_secuenciales", {})
        
        texto = f"**{tipo_emergencia}:**\n\n"
        for i, (key, valor) in enumerate(list(instrucciones_seq.items())[:5], 1):
            texto += f"{i}️⃣ {valor}\n\n"
        
        texto += "🚑 Unidades en camino."
        return texto
    
    def _responder_movimiento(self, tipo_emergencia):
        if tipo_emergencia in ["ACCIDENTE", "ELECTROCUCION"]:
            return "🚫 **NO MOVER**\n\nSalvo peligro inmediato.\nMover puede causar parálisis."
        return "Evite mover salvo peligro."
    
    def _respuesta_protocolo_directo(self, protocolo):
        instrucciones_seq = protocolo.get("instrucciones_secuenciales", {})
        
        if instrucciones_seq:
            return list(instrucciones_seq.values())[0] + "\n\n🚑 Unidades en camino."
        
        return "Describa situación actual."


class ActionCerrarEmergencia(Action):
    def name(self) -> Text:
        return "action_cerrar_emergencia"
    
    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        
        dispatcher.utter_message(text="✅ **Emergencia finalizada.**\n\nUnidades con usted.\nCuídese. 🚨")
        
        return [
            SlotSet("emergencia_activa", False),
            SlotSet("fase_emergencia", None),
            SlotSet("tipo_emergencia", None),
            SlotSet("ubicacion", None)
        ]


class ActionConsejoPersonalizado(Action):
    def name(self) -> Text:
        return "action_consejo_personalizado"
    
    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        
        ubicacion = tracker.get_slot("ubicacion")
        
        mensaje = f"📍 **Ubicación confirmada:** {ubicacion}\n\n"
        mensaje += "✅ Unidades despachadas. ETA: 5-10 min.\n\n"
        mensaje += "¿Más detalles?"
        
        dispatcher.utter_message(text=mensaje)
        return [SlotSet("fase_emergencia", "instrucciones")]


class ActionGuardarEmergencia(Action):
    def name(self) -> Text:
        return "action_guardar_emergencia"
    
    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        
        emergencia = {
            "id": datetime.datetime.now().strftime("%Y%m%d%H%M%S"),
            "fecha_hora": datetime.datetime.now().isoformat(),
            "tipo": tracker.get_slot("tipo_emergencia"),
            "ubicacion": tracker.get_slot("ubicacion"),
            "personas": tracker.get_slot("numero_personas"),
            "usuario_id": tracker.sender_id
        }
        
        try:
            historial = []
            if os.path.exists(HISTORIAL_FILE):
                with open(HISTORIAL_FILE, 'r', encoding='utf-8') as f:
                    historial = json.load(f)
            
            historial.append(emergencia)
            
            with open(HISTORIAL_FILE, 'w', encoding='utf-8') as f:
                json.dump(historial, f, indent=2, ensure_ascii=False)
            
            print(f"✅ Guardada: {emergencia['id']}")
        except Exception as e:
            print(f"❌ Error: {e}")
        
        return []


class ActionValidarUbicacion(Action):
    def name(self) -> Text:
        return "action_validar_ubicacion"
    
    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        
        ubicacion = tracker.get_slot("ubicacion")
        
        if not ubicacion or len(ubicacion) < 10:
            dispatcher.utter_message(text="📍 Más específico:\nCalle, número, colonia.")
            return [SlotSet("ubicacion", None)]
        
        return []


class ActionEstadoOllama(Action):
    def name(self) -> Text:
        return "action_estado_ollama"
    
    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        
        if verificar_ollama_disponible():
            dispatcher.utter_message(text=f"✅ Ollama OK. Modelo: {MODELO_OLLAMA}")
        else:
            dispatcher.utter_message(text="❌ Ollama no responde.")
        
        return []