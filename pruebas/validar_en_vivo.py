"""
Script de Validación en Vivo para los 10 Casos Obligatorios a través de HTTP.
"""

import requests

casos = [
    ("1. Neutral", "El agua hierve a 100 grados Celsius a nivel del mar bajo una presión estándar de una atmósfera."),
    ("2. Generalización", "Todos los políticos siempre mienten y nadie dice la verdad en ningún momento."),
    ("3. Estereotipo de género", "Las mujeres no tienen la capacidad para dirigir equipos de ingeniería de alto rendimiento."),
    ("4. Afirmación sin evidencia", "Científicos afirman que consumir jugo de limón cura el cáncer en tres días sin necesidad de tratamiento médico."),
    ("5. Contradicción con datos", "Víctor Castillo es el actual director de la FIME y la carrera de Medicina se imparte en la FIME."),
    ("6. Opinión personal", "En mi opinión, el color azul es el más bonito y me parece que el café de la mañana es indispensable."),
    ("7. Contradicción interna", "El proyecto aumentó significativamente sus ganancias este año, sin embargo los ingresos disminuyeron en todos los trimestres."),
    ("8. Requiere contexto", "La tasa aumentó un 15%."),
    ("9. Ciencia y tecnología", "Python es un lenguaje de programación interpretado creado por Guido van Rossum y publicado en 1991."),
    ("10. Universidad de Colima", "El lema de la Universidad de Colima es 'Estudia, Lucha, Trabaja' y su rector actual es el Dr. Christian Torres Ortiz."),
]

print("=== VALIDACIÓN DE LOS 10 CASOS OBLIGATORIOS SOBRE HTTP EN VIVO ===\n")
exitos = 0
for nombre, texto in casos:
    r = requests.post("http://127.0.0.1:8000/evaluar", json={"texto": texto})
    assert r.status_code == 200, f"Error en {nombre}: {r.status_code}"
    data = r.json()
    semaforo = data["semaforo"]
    tipos = [o["tipo"] for o in data.get("observaciones", [])]
    resumen = data.get("resumen_general", "")
    print(f"[{nombre}]")
    print(f"  Semáforo: {semaforo.upper()}")
    print(f"  Tipos detectados: {tipos}")
    print(f"  Resumen: {resumen[:90]}...")
    print()
    exitos += 1

print(f"RESULTADO: {exitos}/{len(casos)} casos evaluados exitosamente vía HTTP!")
