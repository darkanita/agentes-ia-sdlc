# Sesión 7 · Paso a paso

## Parte 1 · RAG por dentro (35 min)

1. Abra el notebook **al empezar** (la descarga del modelo tarda):
   - **Colab:** [abrir `rag_por_dentro.ipynb`](https://colab.research.google.com/github/darkanita/agentes-ia-sdlc/blob/main/sesion-07/rag_por_dentro.ipynb). Para el Paso 8, su `GROQ_API_KEY` en **Secrets** (🔑).
   - **Su computador:** `python -m pip install sentence-transformers chromadb pandas matplotlib groq` y abra `sesion-07/rag_por_dentro.ipynb` en VS Code con el `.venv` del curso.
2. Ejecute los pasos en orden, al ritmo de la clase. En cada uno, lea la **salida esperada**.
3. **Ejercicio (Paso 10)**, si le alcanza el tiempo o en casa: cambie el troceo y el umbral, y compare en la evaluación.
4. (Opcional) El mismo modelo en el agente de la sesión 6:

   ```powershell
   cd sesion-06\multiagente-rag
   python -m pip install sentence-transformers
   $env:RAG_EMBEDDINGS="multilingue"; $env:PYTHONPATH="src"
   python -m agente "¿Cuánto me cobran si devuelvo tarde un libro?" --simulado
   ```

## Parte 2 · Taller del trabajo final (55 min)

En su repositorio del trabajo final, revise dónde está:

- [ ] **Herramientas:** dos (tres en pareja), al menos una con `@escritura`, cada una con sus pruebas
- [ ] **Especificación:** `specs/` con historia, SPEC aprobada y PLAN; un commit por tarea
- [ ] **Equipo:** `AGENTES`, `instrucciones/` y `HERRAMIENTAS_POR_AGENTE` de su caso
- [ ] **Demo sin llave:** `GUION_SIMULADO` y `PALABRAS_DE_ACCION` con su caso (una consulta, un error y una acción con pausa)
- [ ] **Documentos:** `README.md`, `ADR.md`, `USO_DE_IA.md` (con hoja de ruta) y `HARNESS.md`
- [ ] **Pruebas en verde:** `python -m pytest -q`
- [ ] (Extra) RAG con documentos inventados de su caso

Al final de la clase: `python -m pytest -q`, commit y `git push`.

**Entrega: jueves 17, 11:59 p. m.** Las instrucciones y la lista "Antes de entregar" están en [`TRABAJO_FINAL.md`](../TRABAJO_FINAL.md).
