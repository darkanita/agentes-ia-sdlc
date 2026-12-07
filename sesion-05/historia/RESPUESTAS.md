# Respuestas de la coordinadora a las preguntas abiertas

> **No abra este archivo hasta el paso 3.** Primero deje que el agente encuentre las preguntas: ese es el ejercicio.

| Pregunta | Respuesta |
|---|---|
| ¿Qué es "aprobación baja"? | Tasa de aprobación **estrictamente menor** que un umbral. Si la tasa es igual al umbral, **no** está en alerta. |
| ¿Cuál es el umbral? | 0.65 por defecto, y se puede cambiar (por ejemplo, 0.70). |
| ¿Cómo se calcula la tasa? | Con `tasa_aprobacion` del proyecto: no se calcula de otra forma. |
| ¿En qué orden? | De la tasa más baja a la más alta. Si dos asignaturas empatan, por nombre. |
| ¿Se puede filtrar por programa? | Sí, opcional. Sin programa, se miran todos. |
| ¿Y si el periodo no tiene datos? | Es un error: `ValueError` con un mensaje claro. Es distinto de "ninguna en alerta". |
| ¿Y si el programa no tiene datos en ese periodo? | También es un `ValueError`. |
| ¿Qué devuelve la función? | Una lista de pares `(asignatura, tasa)`; lista vacía si ninguna está en alerta. |
| ¿Cómo se llama? | `asignaturas_en_alerta(calificaciones, periodo, umbral=0.65, programa=None)`, en `calculos.py`. |
| ¿Cómo se usa en la terminal? | `python -m indicadores alertas PERIODO [--umbral U] [--programa P]`. Una línea por asignatura: `Química General: 60.00%`. Si no hay ninguna: `Sin asignaturas en alerta.` |
| ¿Fuera de alcance? | Gráficas, envío de correos, guardar el resultado en archivos. |
