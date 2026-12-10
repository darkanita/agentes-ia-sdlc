# Complemento · La sucursal bancaria multiagente

`sucursal_bancaria_multiagente.ipynb` profundiza en LangGraph con un caso ficticio: **el mismo cliente y las mismas herramientas en tres arquitecturas** (router, supervisor y jerárquica), con una interfaz de Gradio que muestra quién le habla a quién.

| Arquitectura | ¿Quién decide? | ¿Cuándo? | ¿Quién recibe los resultados? |
|---|---|---|---|
| Router | El router (sin LLM) | Una vez, al inicio | El área y luego la respuesta |
| Supervisor | El supervisor (LLM) | Después de cada resultado | El supervisor |
| Jerárquica | El director (áreas) y los coordinadores (especialistas), cada equipo es un **subgrafo** | En cada nivel | El coordinador y luego el director |

Ideas que se repiten del curso: los números los calcula Python (herramientas), el LLM solo decide y explica; las decisiones del LLM se validan con un contrato (Pydantic) y solo puede elegir entre opciones permitidas; hay un límite de decisiones para evitar ciclos.

## Cómo ejecutarlo

**En Colab:** suba el archivo, guarde `GROQ_API_KEY` en Secrets (🔑) y ejecute en orden.

**En su computador:** ábralo en VS Code, elija como kernel el `.venv` del curso (acepte instalar `ipykernel` si se lo pide) y ejecute en orden. La llave se lee del `.env` del curso y el Paso 0 instala lo que falte (`gradio`, `groq`). La interfaz se abre en `http://127.0.0.1:7860`.

El ejercicio está en el Paso 16. Al final, el **anexo** construye las tres arquitecturas "a mano", sin fábricas de nodos ni Gradio: léalo junto con `sesion-04/demo/05_multiagente.py`.

Solo datos ficticios.
