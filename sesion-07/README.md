# Sesión 7 · RAG por dentro y taller del trabajo final

**90 minutos.** En la sesión 6 el agente de reglamento usó RAG como una caja negra. Hoy la abrimos: **cómo se trocea un documento, cómo se ve un embedding hecho con un modelo open source, cómo se guarda en Chroma, cómo se recupera y cómo se mide si funciona.** Después, taller: la entrega es el **jueves 17, 11:59 p. m.**

| Hora | Qué | Material |
|---|---|---|
| 0:00 – 0:35 | **RAG por dentro**: la arquitectura y el notebook paso a paso | [`rag_por_dentro.ipynb`](rag_por_dentro.ipynb) |
| 0:35 – 1:30 | **Taller del trabajo final**: herramientas, demo, documentos y pruebas en verde | [`PASO_A_PASO.md`](PASO_A_PASO.md) |

## La arquitectura

```mermaid
flowchart LR
    subgraph Indexar [Indexar · una vez]
        D[documentos .md] --> T[1 · trocear] --> E[2 · modelo de embeddings<br/>open source] --> C[(3 · Chroma<br/>vector + fuente)]
    end
    subgraph Consultar [Consultar · cada pregunta]
        P[pregunta] --> E2[el MISMO modelo] --> B[4 · los k más cercanos<br/>+ umbral] --> PR[5 · prompt con fuentes] --> L[6 · LLM cita la fuente]
    end
    C --> B
    B -.-> EV[7 · evaluar: acierto@k, MRR]
```

## El notebook

[`rag_por_dentro.ipynb`](rag_por_dentro.ipynb) · [Abrir en Colab](https://colab.research.google.com/github/darkanita/agentes-ia-sdlc/blob/main/sesion-07/rag_por_dentro.ipynb)

| Paso | Qué se ve |
|---|---|
| 1 | Tres documentos inventados de una biblioteca |
| 2 | **Trocear**: tamaño fijo, fijo con solapamiento y por secciones; los cortes reales |
| 3 | **Tokens** y el límite del modelo (128): qué trozos se cortan sin aviso |
| 4 | **Embeddings** con `paraphrase-multilingual-MiniLM-L12-v2`: el vector, la similitud entre frases, el mapa en 2D y el mapa de calor |
| 5 | **Chroma** con los vectores que calculamos nosotros |
| 6 | **Recuperar** con distancias y umbral |
| 7–8 | **Generar** con Groq, citando la fuente (sin llave: se muestra el prompt) |
| 9 | **Evaluar**: acierto@1, acierto@3 y MRR para cada estrategia de troceo |
| 10 | Ejercicio |
| 11 | Llevarlo al agente (`RAG_EMBEDDINGS=multilingue`) y al trabajo final |

**El modelo** es open source (Apache 2.0), entiende español y corre en su computador o en Colab, **sin llave**. La primera vez se descarga (unos 470 MB): **ábralo al empezar la clase**.

**En su computador**, con el `.venv` del curso:

```bash
python -m pip install sentence-transformers chromadb pandas matplotlib groq
```

y abra el notebook en VS Code. El Paso 0 instala lo que falte.
