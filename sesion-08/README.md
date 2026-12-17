# Sesión 8 · Taller final y entrega

**2 horas.** Último día: se termina y se entrega el trabajo final. **Entrega: hoy, jueves 17 de diciembre, 11:59 p. m.**, sin presentación ([`TRABAJO_FINAL.md`](../TRABAJO_FINAL.md)).

| Hora | Qué |
|---|---|
| 0:00 – 0:10 | Qué se entrega y cómo se evalúa · el verificador de la entrega |
| 0:10 – 0:20 | Cada quien corre el verificador y arma su lista de pendientes |
| 0:20 – 1:25 | **Taller** con tres paradas: 0:45 herramientas y pruebas · 1:10 demo y documentos · 1:25 todo con commit |
| 1:25 – 1:40 | **Ensayo de entrega**: etiqueta, push y enlace en el canal |
| 1:40 – 2:00 | Cierre: [lo que vimos y qué sigue](RESUMEN_Y_QUE_SIGUE.md) |

## El verificador de la entrega

Desde la carpeta del repositorio del curso (con `git pull` hecho):

```powershell
git pull
python proyecto-final/verificar_entrega.py ..\mi-agente
python proyecto-final/verificar_entrega.py ..\mi-agente --plantilla-propia   # si eligió la opción C
```

Revisa, sin cambiar nada: herramientas propias y sus pruebas, `specs/`, que la demo y los datos sean de su caso, que los documentos ya no tengan texto de la plantilla, que `pytest` pase, que `.env` no esté en el repositorio y que la etiqueta `entrega-final` esté en GitHub.

- ✅ listo · ⚠️ revíselo (puede estar bien) · ❌ falta para entregar
- Es una ayuda: la nota la da la rúbrica.

El paso a paso del taller, con los problemas más comunes y cómo resolverlos, está en [`PASO_A_PASO.md`](PASO_A_PASO.md).
