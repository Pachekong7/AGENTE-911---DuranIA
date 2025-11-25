"""
PROTOCOLOS DE EMERGENCIAS 911 - VERSIÓN COMPLETA
Sistema completo con TODOS los protocolos médicos detallados
Adaptado para operadores de emergencia en México
"""
# ============================================
#PROTOCOLOS DE EMERGENCIAS 911 - P.A.K.I.S BOT - UNIVERSIDAD POLITECNICA DE GOMEZ PALACIO
#LOS ARCHIVOS ESTAN DOCUMETADOS PARA MEJOR ENTENDIMIENTO
# ============================================

class Protocolos911:
    """
    Clase con TODOS los protocolos de emergencia completos
    """
    
    @staticmethod
    def get_protocolo(tipo_emergencia: str) -> dict:
        """
        Retorna el protocolo completo para cualquier tipo de emergencia
        """
        protocolos = {
            "ELECTROCUCION": {
                "prioridad": "CRITICA",
                "preguntas_triage": [
                    "¿La persona AÚN está en contacto con la fuente eléctrica?",
                    "¿Está consciente y responde?",
                    "¿Está respirando normalmente?",
                    "¿Tiene quemaduras visibles?",
                    "¿Cuántas personas afectadas?"
                ],
                "instrucciones_inmediatas": [
                    "🚨 **SEGURIDAD PRIMERO - NO TOQUE si aún está en contacto**",
                    "⚡ **CORTE LA CORRIENTE:** Interruptor principal (breaker)",
                    "🔌 Si no puede: Use objeto SECO y NO conductor (palo madera)",
                    "⚠️ NO use metálico ni húmedo",
                    "📞 Manténgase en línea"
                ],
                "instrucciones_secuenciales": {
                    "paso_1": "Una vez separada de corriente, AHORA SÍ acérquese seguro",
                    "paso_2": "Verifique consciencia: Llámela en voz alta, toque hombro",
                    "paso_3": "Observe pecho: ¿Sube y baja? ¿Respira?",
                    "paso_4": "Si consciente y respira: Acuéstela boca arriba, no dé agua",
                    "paso_5": "Si quemaduras: NO aplique hielo/cremas. Cubra con paño seco",
                    "paso_6": "Si NO respira: Prepárese para RCP"
                },
                "rcp_paso_a_paso": [
                    "1️⃣ Persona boca arriba en superficie dura",
                    "2️⃣ Arrodíllese a un lado de su pecho",
                    "3️⃣ Talón de mano en CENTRO del pecho",
                    "4️⃣ Otra mano encima, dedos entrelazados",
                    "5️⃣ Brazos rectos, hombros sobre manos",
                    "6️⃣ Presione FUERTE y RÁPIDO: 2 por segundo",
                    "7️⃣ Hundir pecho 5 cm",
                    "8️⃣ Cuente: 1-2-3... hasta 30",
                    "9️⃣ Continue hasta que llegue ayuda"
                ],
                "señales_criticas": [
                    "🔴 NO RESPIRA",
                    "🔴 INCONSCIENTE",
                    "🔴 Convulsiones",
                    "🔴 Quemaduras severas"
                ]
            },
            
            "MORDEDURA": {
                "prioridad": "ALTA",
                "preguntas_triage": [
                    "¿Qué animal mordió? (perro, gato, serpiente, alacrán)",
                    "¿Dónde fue la mordida? (parte del cuerpo)",
                    "¿Qué tan profunda es la herida?",
                    "¿Está sangrando abundantemente?",
                    "¿El animal está vacunado contra rabia?",
                    "¿Puede ver al animal? ¿Dónde está?"
                ],
                "instrucciones_inmediatas": [
                    "🐕 **PRIMERO: SEGURIDAD**",
                    "1️⃣ Separe al niño del animal INMEDIATAMENTE",
                    "2️⃣ Encierre al animal si es posible (sin arriesgarse)",
                    "3️⃣ NO mate al animal - debe ser examinado",
                    "4️⃣ Mantenga al niño calmado"
                ],
                "instrucciones_secuenciales": {
                    "control_sangrado": "🩸 **SI SANGRA:**\n1. Presione DIRECTAMENTE sobre herida con tela limpia\n2. Presión FUERTE y CONSTANTE\n3. Mantenga presionado 5-10 minutos\n4. NO retire la tela aunque se empape\n5. Eleve la extremidad si es brazo/pierna",
                    "lavar_herida": "🚿 **LAVAR HERIDA:**\n1. Si sangrado controlado, lave con agua limpia\n2. Agua corriente 5 minutos\n3. Jabón suave si tiene\n4. NO frote fuerte\n5. Seque con paño limpio",
                    "cubrir": "🩹 **CUBRIR:**\n1. Tape herida con gasa o tela limpia\n2. NO aplique cremas, alcohol o yodo\n3. NO cierre con cinta\n4. Mantenga limpio hasta que lleguen paramédicos",
                    "observar_sintomas": "👁️ **OBSERVE:**\n• ¿El niño está mareado o confuso?\n• ¿Tiene dificultad para respirar?\n• ¿La mordida fue en cara, cuello o cabeza?\n• ¿Sale espuma o saliva excesiva?\nSi algo de esto: DÍGAMELO INMEDIATAMENTE",
                    "informacion_animal": "📋 **INFORMACIÓN DEL ANIMAL:**\n• Intente recordar características\n• Color, tamaño, raza si es perro\n• ¿Actuaba extraño? (agresivo sin razón, baba excesiva)\n• ¿Tiene dueño conocido?\n• Esta información es CRÍTICA para rabia"
                },
                "señales_criticas": [
                    "🔴 Sangrado abundante que no se detiene",
                    "🔴 Mordida en cara, cuello o cabeza",
                    "🔴 Herida muy profunda (ve hueso/tendones)",
                    "🔴 Animal actuaba extraño (posible rabia)",
                    "🔴 Dificultad para respirar",
                    "🔴 Hinchazón rápida (serpiente/alacrán venenoso)"
                ],
                "no_hacer": [
                    "❌ NO persiga al animal",
                    "❌ NO succione veneno",
                    "❌ NO aplique hielo directo",
                    "❌ NO cosa la herida",
                    "❌ NO dé aspirina al niño"
                ]
            },
            
            "ACCIDENTE": {
                "prioridad": "ALTA",
                "preguntas_triage": [
                    "¿Cuántos vehículos involucrados?",
                    "¿Cuántas personas heridas?",
                    "¿Alguien atrapado en vehículo?",
                    "¿Alguien inconsciente?",
                    "¿Sangrado abundante?",
                    "¿Fuego, cables caídos o fuga de gasolina?"
                ],
                "instrucciones_inmediatas": [
                    "🚨 **SEGURIDAD PRIMERO:**",
                    "🚗 Si en carretera: Luces intermitentes, triángulos",
                    "⚠️ NO se acerque si hay fuego/cables/fuga",
                    "👥 Evalúe cuántas personas necesitan ayuda",
                    "📱 Manténgase en línea"
                ],
                "instrucciones_secuenciales": {
                    "regla_oro": "🚫 **REGLA CRÍTICA: NO MUEVA VÍCTIMAS** salvo peligro inmediato (fuego/explosión)",
                    "evaluacion": "Pregunte: '¿Puede mover dedos de manos y pies?' Si no pueden: posible lesión columna",
                    "inconsciente": "Si inconsciente pero respira: NO mueva, vigile",
                    "sangrado": "Si sangrado severo: Presión DIRECTA sobre herida con tela limpia, CONSTANTE y FUERTE",
                    "atrapado": "Si atrapado: Hable con víctima, manténgala calmada, NO intente sacar",
                    "cuello": "Si dolor cuello/espalda: Inmovilice cabeza sujetándola suavemente"
                },
                "control_hemorragia": [
                    "1️⃣ Presión DIRECTA sobre herida",
                    "2️⃣ Presione FUERTE y CONSTANTE - NO retire tela",
                    "3️⃣ Si sangra a través: Añada MÁS tela encima",
                    "4️⃣ Si brazo/pierna: Eleve mientras presiona",
                    "5️⃣ NO use torniquete salvo hemorragia masiva",
                    "6️⃣ Mantenga persona acostada, cálida"
                ],
                "señales_criticas": [
                    "🔴 Inconsciente o confuso",
                    "🔴 No respira o dificultad",
                    "🔴 Sangrado abundante",
                    "🔴 No puede mover extremidades",
                    "🔴 Dolor severo cuello/espalda",
                    "🔴 Objeto clavado",
                    "🔴 Huesos rotos visibles"
                ],
                "no_hacer": [
                    "❌ NO mueva víctimas (salvo peligro)",
                    "❌ NO quite casco motociclista",
                    "❌ NO retire objetos clavados",
                    "❌ NO dé comida/bebida",
                    "❌ NO enderece huesos"
                ]
            },
            
            "PERSONA_NO_RESPIRA": {
                "prioridad": "MAXIMA_CRITICA",
                "preguntas_triage": [
                    "¿Completamente inconsciente?",
                    "¿Su pecho sube y baja?",
                    "¿Algo obstruyendo boca/garganta?",
                    "¿Está solo o hay alguien más?"
                ],
                "instrucciones_inmediatas": [
                    "🚨 **EMERGENCIA CRÍTICA - ACTÚE RÁPIDO**",
                    "⏱️ CADA SEGUNDO CUENTA",
                    "1️⃣ Persona boca arriba en suelo",
                    "2️⃣ Teléfono en ALTAVOZ cerca",
                    "3️⃣ Voy a guiarle RCP AHORA"
                ],
                "rcp_completo": [
                    "**VÍA AÉREA:**",
                    "- Incline cabeza hacia atrás",
                    "- Mire en boca: ¿Ve algo? Sáquelo con dedo",
                    "",
                    "**VERIFIQUE RESPIRACIÓN:**",
                    "- Acerque mejilla a su boca",
                    "- MIRE pecho, ESCUCHE aire, SIENTA aire",
                    "- 10 segundos máximo",
                    "",
                    "**SI NO RESPIRA - COMPRESIONES:**",
                    "1. Centro del pecho, entre pezones",
                    "2. Talón de mano, otra encima",
                    "3. Brazos rectos",
                    "4. Presione FUERTE: 5 cm profundidad",
                    "5. Presione RÁPIDO: 2 por segundo",
                    "6. Cuenta: 1-2-3-4-5... hasta 30",
                    "",
                    "**RESPIRACIONES (si puede):**",
                    "7. Incline cabeza atrás",
                    "8. Tape nariz",
                    "9. Cubra su boca completamente",
                    "10. Sople 1 segundo, vea pecho subir",
                    "11. Repita: otra respiración",
                    "",
                    "**CONTINÚE:**",
                    "- 30 compresiones + 2 respiraciones",
                    "- NO DETENGA hasta ayuda llegue"
                ],
                "solo_compresiones": [
                    "**SI NO PUEDE DAR RESPIRACIONES:**",
                    "✅ Solo compresiones es MEJOR que nada",
                    "- Centro del pecho",
                    "- FUERTE y RÁPIDO",
                    "- 100-120 por minuto",
                    "- NO SE DETENGA"
                ],
                "señales_criticas": [
                    "🔴 NO RESPIRA",
                    "🔴 Labios/piel azulada",
                    "🔴 Sin pulso en cuello"
                ]
            },
            
            "INCENDIO": {
                "prioridad": "CRITICA",
                "preguntas_triage": [
                    "¿Está dentro o ya salió?",
                    "¿Personas atrapadas adentro?",
                    "¿Fuego crece rápidamente?",
                    "¿Riesgo explosión? (tanques gas)",
                    "¿Cuánto humo?",
                    "¿Salidas bloqueadas?"
                ],
                "instrucciones_inmediatas": [
                    "🔥 **SI ESTÁ ADENTRO:**",
                    "1️⃣ SALGA INMEDIATAMENTE - NO recoja nada",
                    "2️⃣ Grite para alertar otros",
                    "3️⃣ Toque puertas: Si CALIENTE, NO abra",
                    "4️⃣ Si HUMO: Agáchese, aire limpio abajo",
                    "5️⃣ Gatee si necesario",
                    "6️⃣ Cierre puertas tras usted",
                    "7️⃣ Use escaleras, NUNCA elevadores"
                ],
                "instrucciones_secuenciales": {
                    "atrapado": "🚨 Si ATRAPADO:\n- Cierre puerta\n- Selle grietas con toallas mojadas\n- Abra ventana para aire\n- Señale ubicación (grite, agite tela)\n- Manténgase bajo",
                    "salio": "✅ Si SALIÓ:\n- Punto de reunión seguro\n- Cuente personas\n- NO regrese por NADA\n- Informe si alguien quedó dentro",
                    "ropa_fuego": "🔥 Si ROPA en fuego:\n- DETÉNGASE (no corra)\n- TÍRESE al suelo\n- RUEDE para apagar\n- Cubra cara con manos",
                    "quemaduras": "🩹 Si QUEMADURAS:\n- Enfríe con agua fresca 10-20 min\n- NO hielo, mantequilla, cremas\n- Cubra con paño limpio seco\n- NO rompa ampollas",
                    "humo": "💨 Si inhaló HUMO:\n- Aire fresco\n- Siéntese, descanse\n- Si tose sangre: DÍGAMELO"
                },
                "señales_criticas": [
                    "🔴 Persona atrapada",
                    "🔴 Dificultad respiratoria severa",
                    "🔴 Quemaduras cara/cuello",
                    "🔴 Tos con sangre",
                    "🔴 Explosiones",
                    "🔴 Tanques gas cerca"
                ]
            },
            
            "AHOGAMIENTO": {
                "prioridad": "MAXIMA_CRITICA",
                "preguntas_triage": [
                    "¿Ya salió del agua?",
                    "¿Consciente y respirando?",
                    "¿Tosiendo agua?",
                    "¿Puede hablar?",
                    "¿Es seguro acercarse?"
                ],
                "instrucciones_inmediatas": [
                    "🌊 **RESCATE SEGURO:**",
                    "⚠️ NO entre al agua si no es nadador experto",
                    "✅ MEJOR: Lance algo flotante",
                    "✅ O extienda palo/rama desde orilla",
                    "✅ Si piscina: Use garrocha/red"
                ],
                "instrucciones_secuenciales": {
                    "consciente": "Si CONSCIENTE:\n- Acuéstela de lado\n- Deje que tosa agua\n- Manténgala caliente (quite ropa mojada, cúbrala)\n- Vigile respiración",
                    "inconsciente": "Si INCONSCIENTE:\n- Boca arriba\n- Verifique si respira\n- Si respira: Coloque de lado\n- Si NO respira: RCP AHORA",
                    "rcp_ahogado": "RCP ahogado:\n- Primero: 5 respiraciones de rescate\n- Luego: 30 compresiones + 2 respiraciones\n- Repita sin detenerse",
                    "vomito": "Si VOMITA:\n- Gire TODO cuerpo de lado\n- Limpie boca rápido\n- Regrese boca arriba\n- Continue RCP"
                },
                "señales_criticas": [
                    "🔴 NO RESPIRA",
                    "🔴 Labios/piel azulada",
                    "🔴 Inconsciente",
                    "🔴 Respiración irregular",
                    "🔴 Espuma en boca/nariz"
                ]
            },
            
            "INTOXICACION": {
                "prioridad": "ALTA",
                "preguntas_triage": [
                    "¿Qué sustancia? (medicamento, químico, alimento)",
                    "¿Hace cuánto?",
                    "¿Qué cantidad?",
                    "¿Consciente y puede hablar?",
                    "¿Vómito o diarrea?",
                    "¿Tiene envase del producto?"
                ],
                "instrucciones_inmediatas": [
                    "☣️ **INFORMACIÓN CRÍTICA:**",
                    "📦 Si tiene envase: GUÁRDELO",
                    "🚫 NO provoque vómito",
                    "💧 NO dé de beber todavía",
                    "👁️ Vigile si respira y está consciente"
                ],
                "instrucciones_secuenciales": {
                    "medicamentos": "MEDICAMENTOS:\n- Pregunte QUÉ y CUÁNTO\n- Guarde envases\n- Si consciente: Manténgala sentada\n- Si vomita: Gire de lado\n- NO induzca vómito",
                    "quimicos": "QUÍMICOS LIMPIEZA:\n- 🚫 NO provoque vómito\n- Si consciente: Enjuague boca (que escupa)\n- Si en piel: Lave 15 minutos\n- Si en ojos: Lave 15 minutos\n- Guarde envase",
                    "alimentos": "ALIMENTOS:\n- Hidratación (sorbos pequeños)\n- Si vomita: Deje que vomite naturalmente\n- Acuéstela de lado\n- NO medicamentos",
                    "inconsciente": "Si INCONSCIENTE:\n- De lado (posición recuperación)\n- Verifique respire\n- NO dé nada por boca\n- Prepárese para RCP"
                },
                "señales_criticas": [
                    "🔴 Inconsciente o confuso",
                    "🔴 Dificultad respirar",
                    "🔴 Convulsiones",
                    "🔴 Labios azulados",
                    "🔴 Vómito con sangre",
                    "🔴 Quemaduras en boca"
                ]
            },
            
            "PARTO_EMERGENCIA": {
                "prioridad": "ALTA",
                "preguntas_triage": [
                    "¿De cuántas semanas?",
                    "¿Cada cuánto contracciones? (minutos)",
                    "¿Rompió fuente?",
                    "¿Ve la cabeza del bebé?",
                    "¿Es su primer bebé?",
                    "¿Sangrado abundante?"
                ],
                "instrucciones_inmediatas": [
                    "🤰 **PREPARACIÓN RÁPIDA:**",
                    "1️⃣ Llame a alguien más si posible",
                    "2️⃣ Teléfono en ALTAVOZ",
                    "3️⃣ Lave manos con jabón",
                    "4️⃣ Reúna: Toallas limpias, cobijas, cordón o agujetas"
                ],
                "instrucciones_parto": [
                    "**POSICIÓN:**",
                    "- Boca arriba, rodillas dobladas",
                    "- Apoye espalda con almohadas",
                    "- Quite ropa cintura abajo",
                    "- Toallas bajo ella",
                    "",
                    "**SI VE CABEZA:**",
                    "- Bebé VIENE AHORA",
                    "- NO intente detener",
                    "- NO jale bebé",
                    "- Apoye cabeza suavemente",
                    "",
                    "**NACIMIENTO:**",
                    "1. Cuando salga cabeza: Verifique cordón NO en cuello",
                    "2. Si enrollado: Deslícelo SUAVEMENTE",
                    "3. Apoye cabeza y cuerpo",
                    "4. Bebé RESBALOSO - sujételo firme",
                    "5. ¡No lo deje caer!",
                    "",
                    "**INMEDIATAMENTE:**",
                    "1. Limpie boca/nariz con tela",
                    "2. Séquelo FROTANDO (estimula)",
                    "3. Si NO llora en 10 seg: Frote espalda firme",
                    "4. Envuélvalo SECO (mantenga caliente)",
                    "5. Coloque sobre pecho de mamá",
                    "",
                    "**CORDÓN:**",
                    "- NO corte cordón",
                    "- Déjelo conectado",
                    "- Paramédicos lo cortarán",
                    "",
                    "**PLACENTA:**",
                    "- Saldrá 5-30 minutos después",
                    "- NO jale cordón",
                    "- GUARDE en bolsa",
                    "- Médicos deben verificarla"
                ],
                "señales_criticas": [
                    "🔴 Sangrado abundante (más 2 tazas)",
                    "🔴 Bebé no llora ni respira",
                    "🔴 Bebé azul/morado",
                    "🔴 Cordón sale primero (NO cabeza)",
                    "🔴 Gemelos",
                    "🔴 Muy prematuro (menos 7 meses)"
                ],
                "rcp_bebe": [
                    "SI BEBÉ NO RESPIRA:",
                    "1. Boca arriba superficie firme",
                    "2. Incline cabeza ligeramente atrás",
                    "3. Cubra BOCA Y NARIZ con tu boca",
                    "4. Sople SUAVE",
                    "5. 2 respiraciones suaves",
                    "6. Si no responde: 30 compresiones",
                    "   - 2 dedos (medio e índice)",
                    "   - Centro pecho",
                    "   - 1/3 profundidad",
                    "   - Rápido: 2 por segundo"
                ]
            },
            
            "ATAQUE_CARDIACO": {
                "prioridad": "MAXIMA_CRITICA",
                "preguntas_triage": [
                    "¿Dolor en pecho?",
                    "¿Dolor irradia a brazo/mandíbula/espalda?",
                    "¿Dificultad respirar?",
                    "¿Sudando frío?",
                    "¿Náuseas o vómito?",
                    "¿Toma medicamentos corazón?"
                ],
                "instrucciones_inmediatas": [
                    "❤️ **POSIBLE ATAQUE CARDÍACO:**",
                    "1️⃣ Siéntela INMEDIATAMENTE",
                    "2️⃣ Afloje ropa apretada",
                    "3️⃣ NO deje que camine",
                    "4️⃣ Manténgala calmada",
                    "5️⃣ Si tiene ASPIRINA y NO es alérgico: 1 tableta MASTICAR"
                ],
                "instrucciones_secuenciales": {
                    "posicion": "POSICIÓN:\n- Sentada, espalda apoyada\n- O semi-recostada (45 grados)\n- NUNCA completamente acostada\n- Rodillas ligeramente dobladas",
                    "aspirina": "ASPIRINA (si tiene):\n- 300mg (1 tableta adultos)\n- Que la MASTIQUE\n- Solo si NO alérgico\n- Solo si NO úlcera sangrante",
                    "monitoreo": "MONITOREO:\n- Hable constantemente\n- Si pierde consciencia: Acuéstela boca arriba\n- Verifique respiración\n- Prepárese para RCP",
                    "no_hacer": "NO HAGA:\n- ❌ NO dé comida/bebida\n- ❌ NO deje sola\n- ❌ NO minimice síntomas\n- ❌ NO espere"
                },
                "señales_criticas": [
                    "🔴 Dolor intenso pecho",
                    "🔴 Dificultad severa respirar",
                    "🔴 Pérdida consciencia",
                    "🔴 Labios/piel azulada",
                    "🔴 Piel fría y sudorosa"
                ]
            },
            "CRISIS_ASMATICA": {
                "prioridad": "ALTA",
                "preguntas_triage": [
                    "¿Tiene dificultad severa para respirar?",
                    "¿Sus labios están azulados?",
                    "¿Puede hablar frases completas?",
                    "¿Tiene su inhalador/medicamento?",
                    "¿Ha tenido crisis asmáticas antes?",
                    "¿Está usando músculos del cuello para respirar?"
                ],
                "instrucciones_inmediatas": [
                    "🫁 **CRISIS ASMÁTICA:**",
                    "1️⃣ Siéntela DERECHA (nunca acostada)",
                    "2️⃣ Afloje ropa apretada cuello/pecho",
                    "3️⃣ Si tiene INHALADOR: Úselo AHORA",
                    "4️⃣ Manténgala calmada",
                    "5️⃣ Aire fresco (abra ventana)"
                ],
                "instrucciones_secuenciales": {
                    "posicion": "POSICIÓN CRÍTICA:\n- Sentada derecha, brazos apoyados\n- Nunca acostada (empeora)\n- Inclinada ligeramente hacia adelante\n- Ventana abierta para aire fresco",
                    "inhalador": "USO INHALADOR:\n1. Agite 5-10 veces\n2. Exhale completamente\n3. Coloque en boca, selle labios\n4. Presione y respire profundo\n5. Aguante aire 10 segundos\n6. Puede repetir cada 3-5 minutos",
                    "respiracion": "AYUDA A RESPIRAR:\n- Hable con calma\n- Respire LENTO con ella\n- 'Inhala... exhala... lento'\n- Evite que hiperventile\n- NO bolsa de papel (mito peligroso)",
                    "monitoreo": "MONITOREO:\n- ¿Labios/uñas azuladas?\n- ¿Deja de hablar?\n- ¿Confusión?\n- ¿Se agota?\nSi alguno: DÍGAMELO INMEDIATAMENTE",
                    "no_hacer": "NO HAGA:\n- ❌ NO acueste\n- ❌ NO dé agua mientras respira mal\n- ❌ NO spray incorrecto\n- ❌ NO deje sola"
                },
                "señales_criticas": [
                    "🔴 Labios/cara azulada",
                    "🔴 No puede hablar",
                    "🔴 Confusión/agotamiento extremo",
                    "🔴 Usa músculos cuello para respirar",
                    "🔴 Piel sudorosa y fría",
                    "🔴 Inhalador no funciona"
                ]
            }
        }

        
        
        return protocolos.get(tipo_emergencia, protocolos["ACCIDENTE"])