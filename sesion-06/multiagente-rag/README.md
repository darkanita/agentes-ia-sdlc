# Multiagente con RAG · la biblioteca con un agente de reglamento

Es la plantilla del trabajo final (la biblioteca) con un **tercer agente**, `reglamento`, que responde preguntas sobre las reglas de la biblioteca **buscando en documentos** con una base de datos vectorial (**ChromaDB**) y **citando la fuente**. Todo es inventado y no necesita llave ni pagar nada.

```mermaid
flowchart LR
    U([Petición]) --> S{supervisor}
    S -. reglas, plazos, multas .-> R[reglamento<br/>RAG]
    S -. catálogo .-> C[consultas<br/>solo lectura]
    S -. reservar .-> A[acciones<br/>pide aprobación]
    R --> S
    C --> S
    A --> S
    R --- D[(Chroma<br/>documentos/*.md)]
```

## Qué es nuevo respecto a la plantilla

| Archivo | Qué hace |
|---|---|
| `documentos/*.md` | Reglamento, horarios y servicios (inventados). Cada sección `##` es un fragmento. |
| `src/agente/rag.py` | **Trocear** → **indexar en Chroma** (embeddings) → **recuperar** los fragmentos más cercanos a la pregunta, con un umbral de distancia. |
| `src/agente/herramientas.py` | `buscar_en_reglamento` (lectura): devuelve los fragmentos con su fuente `[archivo.md#Sección]`. |
| `src/agente/equipo.py` | `AGENTES` tiene `reglamento`. El grafo no cambia. |
| `instrucciones/reglamento.md` | Responder solo con los fragmentos, citar la fuente y decir "no está" si no está. |
| `tests/test_rag.py` | Recupera el fragmento correcto, no inventa si no está, cita la fuente (sin red). |

## Ejecutar

```bash
python -m pip install -r requirements.txt     # incluye chromadb
python -m pytest -q                           # 28 passed (sin red: embeddings "sencillo")
```

```powershell
# PowerShell
$env:PYTHONPATH="src"
python -m agente "¿Cuántos días puedo tener un libro prestado?" --simulado
python -m agente "¿Hay parqueadero para bicicletas?" --simulado
python -m agente "Busca Cien años de soledad, resérvalo para U001 y dime cuánto es la multa por retraso" --simulado
python -m agente.rag "¿Puedo renovar un libro?"        # solo la búsqueda: fragmentos y distancias
```

En macOS o Linux, `PYTHONPATH=src python -m agente "..." --simulado`. Con su llave en `.env`, sin `--simulado`, el modelo real redacta la respuesta citando la fuente.

## Los embeddings

| `RAG_EMBEDDINGS` | Qué usa | Cuándo |
|---|---|---|
| `local` (por defecto) | `all-MiniLM-L6-v2` de Chroma, corre en su computador. **Se descarga la primera vez (unos 80 MB).** | La demo |
| `sencillo` | Un vector de palabras hecho en `rag.py`, sin descargas. No entiende sinónimos. | Pruebas, CI, o sin internet |

Si cambia de embeddings, revise `DISTANCIA_MAXIMA` en `rag.py` con `python -m agente.rag "pregunta"`: por encima de esa distancia el agente responde que no está en los documentos.

**¿Y FAISS?** FAISS es solo el índice de vectores: usted guarda aparte los textos y las fuentes, y calcula los embeddings. Chroma guarda todo junto (texto, fuente y vector) y calcula los embeddings por usted. Para unos pocos documentos, Chroma es más simple; FAISS conviene con millones de vectores.

## Llevarlo a su trabajo final (puntos extra)

1. Copie `src/agente/rag.py` y cree `documentos/` con los documentos **inventados** de su caso (políticas, manuales, preguntas frecuentes).
2. Agregue una herramienta de lectura como `buscar_en_reglamento` y un agente (o désela a `consultas`).
3. Agregue `chromadb` a `requirements.txt`, las pruebas de `tests/test_rag.py` adaptadas y el fixture `embeddings_sin_red` de `tests/conftest.py`.
