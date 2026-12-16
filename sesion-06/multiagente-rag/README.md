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

## Paso a paso para ejecutar la demo

Desde la raíz del repositorio del curso, con su entorno virtual activado.

**1. Entrar a la carpeta e instalar** (una sola vez; incluye `chromadb`):

```powershell
cd sesion-06\multiagente-rag
python -m pip install -r requirements.txt
```

**2. Comprobar que todo funciona** (sin red):

```powershell
python -m pytest -q          # 28 passed
```

**3. Decirle a Python dónde está el código** (en cada terminal nueva):

```powershell
$env:PYTHONPATH="src"        # macOS o Linux: export PYTHONPATH=src
```

**4. Ver la búsqueda sola: fragmentos y distancias.** La primera vez descarga el modelo de embeddings (unos 80 MB):

```powershell
python -m agente.rag "¿Puedo renovar un libro?"
python -m agente.rag "¿Hay parqueadero para bicicletas?"
```

Distancia cercana a 0 = mismo sentido. Por encima de `DISTANCIA_MAXIMA` el fragmento se descarta.

**5. Ver el equipo:** el supervisor con los tres agentes.

```powershell
python -m agente --dibujar --simulado
```

**6. La demo con el agente:**

```powershell
python -m agente "¿Cuántos días puedo tener un libro prestado?" --simulado
python -m agente "¿Hay parqueadero para bicicletas?" --simulado
python -m agente "Busca Cien años de soledad, resérvalo para U001 y dime cuánto es la multa por retraso" --simulado
```

En la tercera, el grafo se pausa antes de reservar: responda `s` o `n`.

**7. (Opcional) Con modelo real:** copie `.env.ejemplo` a `.env`, ponga su llave gratuita y repita el paso 6 **sin** `--simulado`. El modelo redacta la respuesta y cita la fuente.

**Si algo falla:**

| Problema | Solución |
|---|---|
| `No module named agente` | Le faltó el paso 3 en esa terminal |
| `No module named chromadb` | Repita el paso 1 con el entorno virtual activado |
| No descarga el modelo (sin internet) | `$env:RAG_EMBEDDINGS="sencillo"` y repita |

## Los embeddings

| `RAG_EMBEDDINGS` | Qué usa | Cuándo |
|---|---|---|
| `local` (por defecto) | `all-MiniLM-L6-v2` de Chroma, corre en su computador. **Se descarga la primera vez (unos 80 MB).** | La demo |
| `multilingue` | `paraphrase-multilingual-MiniLM-L12-v2` (open source, entiende español) con `sentence-transformers`. Se descarga una vez (~470 MB). Requiere `pip install sentence-transformers`. | El modelo de la sesión 7 |
| `sencillo` | Un vector de palabras hecho en `rag.py`, sin descargas. No entiende sinónimos. | Pruebas o sin internet |

Si cambia de embeddings, revise `DISTANCIA_MAXIMA` en `rag.py` con `python -m agente.rag "pregunta"`: por encima de esa distancia el agente responde que no está en los documentos.

**¿Y FAISS?** FAISS es solo el índice de vectores: usted guarda aparte los textos y las fuentes, y calcula los embeddings. Chroma guarda todo junto (texto, fuente y vector) y calcula los embeddings por usted. Para unos pocos documentos, Chroma es más simple; FAISS conviene con millones de vectores.

## Llevarlo a su trabajo final (puntos extra)

1. Copie `src/agente/rag.py` y cree `documentos/` con los documentos **inventados** de su caso (políticas, manuales, preguntas frecuentes).
2. Agregue una herramienta de lectura como `buscar_en_reglamento` y un agente (o désela a `consultas`).
3. Agregue `chromadb` a `requirements.txt`, las pruebas de `tests/test_rag.py` adaptadas y el fixture `embeddings_sin_red` de `tests/conftest.py`.
