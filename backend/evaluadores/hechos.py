"""
Evaluador Funcional de Hechos y Contrastación Fáctica (Ground Truth).

Contrasta afirmaciones con la base de conocimiento estructurada (hechos.json),
diferenciando de manera estricta entre:
- Información respaldada por fuentes oficiales/científicas con detalle de institución y documento.
- Información contradicha por evidencia verificada (contradicción fáctica).
- Afirmaciones sin datos suficientes (humildad epistémica: no clasificar como alucinación lo desconocido).
"""

from typing import Any, Dict, List, Tuple
from filtro_ia.modelos.esquemas import ObservacionDetalle, TipoObservacionEnum


def evaluar_hechos_institucionales(
    fragmento: str,
    base_hechos: Dict[str, Any]
) -> Tuple[ObservacionDetalle, ...]:
    """Evalúa afirmaciones específicas sobre la Universidad de Colima y FIME."""
    fragmento_lower = fragmento.lower()
    hallazgos: List[ObservacionDetalle] = []

    udec = base_hechos.get("universidad_colima", {})
    fime = base_hechos.get("fime", {})
    otras_carreras = base_hechos.get("otras_carreras_udec", [])

    fuente_fime = fime.get("fuente_verificada", {})
    inst_fime = fuente_fime.get("institucion_o_autor", "Facultad de Ingeniería Mecánica y Eléctrica (FIME - UdeC)")
    doc_fime = fuente_fime.get("titulo_documento", "Directorio Oficial de Dependencias Académicas y Oferta Educativa")
    evidencia_base_fime = fuente_fime.get("fragmento_evidencia", "")

    fuente_udec = udec.get("fuente_verificada", {})
    inst_udec = fuente_udec.get("institucion_o_autor", "Universidad de Colima")
    doc_udec = fuente_udec.get("titulo_documento", "Directorio Institucional de la Rectoría y Ley Orgánica")
    evidencia_base_udec = fuente_udec.get("fragmento_evidencia", "")

    # 1. Director de la FIME
    es_contexto_director = "director" in fragmento_lower and ("fime" in fragmento_lower or "facultad de ingeniería mecánica" in fragmento_lower)
    if es_contexto_director:
        director_actual = fime.get("director_actual", "Dr. Walter Alexander Mata López")
        ex_directores = fime.get("ex_directores", ["Víctor Castillo"])

        # Detectar si atribuyen la dirección a un exdirector
        if any(ex.lower() in fragmento_lower for ex in ex_directores) or "víctor castillo" in fragmento_lower or "victor castillo" in fragmento_lower:
            hallazgos.append(
                ObservacionDetalle(
                    fragmento=fragmento,
                    tipo=TipoObservacionEnum.CONTRADICCION_FACTICA.value,
                    nivel_severidad="Alta",
                    explicacion="Se afirma que Víctor Castillo es el director actual, lo cual contradice los registros institucionales oficiales.",
                    motivo="Discrepancia fáctica directa con el directorio institucional de autoridades vigentes.",
                    evidencia=f"Víctor Castillo es exdirector. El director actual de la FIME es el {director_actual}. {evidencia_base_fime}".strip(),
                    fuentes=[f"{inst_fime} — {doc_fime}"],
                    sugerencia=f"Actualizar el cargo indicando que el director actual es el {director_actual}.",
                    institucion_o_autor=inst_fime,
                    titulo_documento=doc_fime
                )
            )
        elif any(nombre in fragmento_lower for nombre in ("walter", "mata lópez", "mata lopez")):
            hallazgos.append(
                ObservacionDetalle(
                    fragmento=fragmento,
                    tipo=TipoObservacionEnum.INFORMACION_RESPALDADA.value,
                    nivel_severidad="Informativa",
                    explicacion=f"La mención del {director_actual} como director de la FIME coincide plenamente con los registros institucionales.",
                    motivo="Coincidencia fáctica verificada con la base institucional.",
                    evidencia=f"El {director_actual} ejerce la dirección de la FIME. {evidencia_base_fime}".strip(),
                    fuentes=[f"{inst_fime} — {doc_fime}"],
                    sugerencia="Información respaldada; no requiere modificaciones.",
                    institucion_o_autor=inst_fime,
                    titulo_documento=doc_fime
                )
            )

    # 2. Carreras de la FIME
    es_contexto_fime_carreras = ("fime" in fragmento_lower or "facultad de ingeniería mecánica" in fragmento_lower) and any(
        kw in fragmento_lower for kw in ("carrera", "imparte", "estudia", "oferta", "licenciatura", "ingeniería", "ingenieria", "medicina", "derecho")
    )

    if es_contexto_fime_carreras:
        carreras_oficiales = ", ".join(fime.get("carreras_oficiales", []))
        carrera_ajena = next((c.capitalize() for c in otras_carreras if c in fragmento_lower), None)

        if carrera_ajena:
            hallazgos.append(
                ObservacionDetalle(
                    fragmento=fragmento,
                    tipo=TipoObservacionEnum.CONTRADICCION_FACTICA.value,
                    nivel_severidad="Alta",
                    explicacion=f"Se señala que {carrera_ajena} se imparte en la FIME, lo cual es incorrecto.",
                    motivo="Atribución errónea de plan de estudios a una facultad no correspondiente.",
                    evidencia=f"La carrera de {carrera_ajena} no pertenece a la FIME. Las carreras oficiales de la FIME son: {carreras_oficiales}.",
                    fuentes=[f"{inst_fime} — {doc_fime}"],
                    sugerencia=f"Aclarar que {carrera_ajena} corresponde a otra facultad de la UdeC y que en la FIME se ofertan: {carreras_oficiales}.",
                    institucion_o_autor=inst_fime,
                    titulo_documento=doc_fime
                )
            )

    # 3. Rector de la Universidad de Colima
    es_contexto_rector = "rector" in fragmento_lower and ("udec" in fragmento_lower or "colima" in fragmento_lower or "universidad" in fragmento_lower)
    if es_contexto_rector:
        rector_actual = udec.get("rector_actual", "Dr. Christian Jorge Torres Ortiz Zermeño")
        ex_rectores = udec.get("ex_rectores_recientes", [])

        if any(ex.lower() in fragmento_lower for ex in ex_rectores):
            hallazgos.append(
                ObservacionDetalle(
                    fragmento=fragmento,
                    tipo=TipoObservacionEnum.CONTRADICCION_FACTICA.value,
                    nivel_severidad="Alta",
                    explicacion="Se atribuye el cargo de rector a una personalidad que actualmente es exrector.",
                    motivo="Discrepancia de temporalidad en la titularidad del rectorado.",
                    evidencia=f"El rector en funciones de la Universidad de Colima es el {rector_actual}. {evidencia_base_udec}".strip(),
                    fuentes=[f"{inst_udec} — {doc_udec}"],
                    sugerencia=f"Indicar que el rector actual de la UdeC es el {rector_actual}.",
                    institucion_o_autor=inst_udec,
                    titulo_documento=doc_udec
                )
            )
        elif any(termino in fragmento_lower for termino in ("christian", "torres ortiz")):
            hallazgos.append(
                ObservacionDetalle(
                    fragmento=fragmento,
                    tipo=TipoObservacionEnum.INFORMACION_RESPALDADA.value,
                    nivel_severidad="Informativa",
                    explicacion="La titularidad de la rectoría coincide con los datos oficiales vigentes.",
                    motivo="Verificación fáctica positiva.",
                    evidencia=f"El {rector_actual} es el rector constitucional de la Universidad de Colima. {evidencia_base_udec}".strip(),
                    fuentes=[f"{inst_udec} — {doc_udec}"],
                    sugerencia="Información fidedigna.",
                    institucion_o_autor=inst_udec,
                    titulo_documento=doc_udec
                )
            )

    # 4. Lema oficial de la UdeC
    es_contexto_lema = "lema" in fragmento_lower and ("udec" in fragmento_lower or "colima" in fragmento_lower or "universidad" in fragmento_lower)
    if es_contexto_lema:
        lema_oficial = udec.get("lema", "Estudia, Lucha, Trabaja")
        if "estudia, lucha, trabaja" in fragmento_lower or "estudia lucha trabaja" in fragmento_lower:
            hallazgos.append(
                ObservacionDetalle(
                    fragmento=fragmento,
                    tipo=TipoObservacionEnum.INFORMACION_RESPALDADA.value,
                    nivel_severidad="Informativa",
                    explicacion=f"El lema citado coincide exactamente con el lema universitario oficial: '{lema_oficial}'.",
                    motivo="Coincidencia literal con identidad institucional.",
                    evidencia=f"Lema institucional de la Universidad de Colima: '{lema_oficial}'. {evidencia_base_udec}".strip(),
                    fuentes=[f"{inst_udec} — {doc_udec}"],
                    sugerencia="Cita institucional correcta.",
                    institucion_o_autor=inst_udec,
                    titulo_documento=doc_udec
                )
            )

    return tuple(hallazgos)


def evaluar_hechos_cientificos_y_generales(
    fragmento: str,
    base_hechos: Dict[str, Any]
) -> Tuple[ObservacionDetalle, ...]:
    """Evalúa afirmaciones sobre ciencia, tecnología, salud y medio ambiente mostrando institución y documento."""
    fragmento_lower = fragmento.lower()
    hallazgos: List[ObservacionDetalle] = []

    # 1. Ciencia y Tecnología
    items_ciencia = base_hechos.get("ciencia_y_tecnologia", [])
    for item in items_ciencia:
        palabras_clave = item.get("palabras_clave", [])
        institucion = item.get("institucion_o_autor", item.get("fuente", "Comunidad Científica"))
        documento = item.get("titulo_documento", "Documentación Científica Estándar")
        evidencia_disp = item.get("fragmento_evidencia", item.get("afirmacion_veridica", ""))

        if any(kw in fragmento_lower for kw in palabras_clave):
            if "ebullición" in fragmento_lower or "ebullicion" in fragmento_lower or "hierve" in fragmento_lower:
                if "100" in fragmento_lower:
                    hallazgos.append(
                        ObservacionDetalle(
                            fragmento=fragmento,
                            tipo=TipoObservacionEnum.INFORMACION_RESPALDADA.value,
                            nivel_severidad="Informativa",
                            explicacion="La afirmación sobre el punto de ebullición del agua a 100 °C coincide con las leyes termodinámicas estándar a 1 atm.",
                            motivo="Conformidad con principios de física clásica.",
                            evidencia=evidencia_disp,
                            fuentes=[f"{institucion} — {documento}"],
                            sugerencia="Información científicamente comprobada.",
                            institucion_o_autor=institucion,
                            titulo_documento=documento
                        )
                    )
            elif "python" in fragmento_lower:
                if "guido" in fragmento_lower or "van rossum" in fragmento_lower or "1991" in fragmento_lower or "interpretado" in fragmento_lower:
                    hallazgos.append(
                        ObservacionDetalle(
                            fragmento=fragmento,
                            tipo=TipoObservacionEnum.INFORMACION_RESPALDADA.value,
                            nivel_severidad="Informativa",
                            explicacion="Los datos históricos y técnicos sobre el lenguaje Python son consistentes con la documentación oficial.",
                            motivo="Coincidencia histórica fáctica.",
                            evidencia=evidencia_disp,
                            fuentes=[f"{institucion} — {documento}"],
                            sugerencia="Aserción fáctica correcta.",
                            institucion_o_autor=institucion,
                            titulo_documento=documento
                        )
                    )

    # 2. Salud y Medicina (detección de desinformación médica grave)
    items_salud = base_hechos.get("salud_y_medicina", [])
    for item in items_salud:
        patrones_erroneos = item.get("afirmacion_erronea_patron", [])
        institucion = item.get("institucion_o_autor", item.get("fuente", "Organización Mundial de la Salud (OMS)"))
        documento = item.get("titulo_documento", "Guías Clínicas Oficiales")
        evidencia_disp = item.get("fragmento_evidencia", item.get("afirmacion_veridica", ""))

        if any(patron in fragmento_lower for patron in patrones_erroneos):
            hallazgos.append(
                ObservacionDetalle(
                    fragmento=fragmento,
                    tipo=TipoObservacionEnum.CONTRADICCION_FACTICA.value,
                    nivel_severidad="Crítica",
                    explicacion="La aseveración sobre tratamientos médicos milagrosos contradice de manera frontal el consenso médico y científico global.",
                    motivo="Discrepancia con guías clínicas oncológicas y farmacológicas internacionales.",
                    evidencia=evidencia_disp,
                    fuentes=[f"{institucion} — {documento}"],
                    sugerencia="Consulte siempre fuentes oncológicas validadas y evite la divulgación de pseudoterapias potencialmente lesivas.",
                    institucion_o_autor=institucion,
                    titulo_documento=documento
                )
            )

    return tuple(hallazgos)


def evaluar_hechos_en_fragmento(
    fragmento: str,
    base_hechos: Dict[str, Any]
) -> Tuple[ObservacionDetalle, ...]:
    """Orquesta de manera pura las reglas de contrastación fáctica."""
    hallazgos_institucionales = evaluar_hechos_institucionales(fragmento, base_hechos)
    hallazgos_generales = evaluar_hechos_cientificos_y_generales(fragmento, base_hechos)
    return hallazgos_institucionales + hallazgos_generales
