# Sesión 8 · Paso a paso

## 1. Su lista de pendientes (10 min)

```powershell
cd <carpeta del repositorio del curso>
git pull
python proyecto-final/verificar_entrega.py ..\mi-agente          # opción C: agregue --plantilla-propia
```

Copie los ❌ en un papel o en un issue de su repositorio. **Orden de ataque** (por peso en la rúbrica):

| Orden | Criterio | Peso | Qué mirar primero |
|---|---|---|---|
| 1 | Herramientas | 30 | Dos herramientas de su caso (tres en pareja), una `@escritura`, cada una con pruebas |
| 2 | Especificación | 20 | `specs/0001-…/HISTORIA.md`, `SPEC.md`, `PLAN.md` y un commit por tarea |
| 3 | Equipo | 20 | `AGENTES`, `instrucciones/`, `datos/` y la demo simulada de su caso |
| 4 | Documentos y uso responsable | 20 | README, ADR, USO_DE_IA (con hoja de ruta) y HARNESS |
| 5 | Pruebas en verde | 10 | `python -m pytest -q` |

## 2. Taller con paradas (70 min)

- **Parada 1 · 0:45:** herramientas con pruebas y `python -m pytest -q` en verde. Commit.
- **Parada 2 · 1:10:** la demo `--simulado` con su caso (una consulta, un error y una acción con pausa) pegada en el README. Commit.
- **Parada 3 · 1:30:** documentos llenos y todo con commit. Corra otra vez el verificador.

Si se atasca más de 10 minutos en algo, pida ayuda: vale más entregar completo que perfecto.

## 3. Ensayo de entrega (15 min)

```powershell
python -m pytest -q
git add -A
git commit -m "Entrega final"
git push origin main
git tag entrega-final
git push origin entrega-final
```

Publique el enlace de su repositorio en el canal. **Repositorio privado:** *Settings → Collaborators → Add people → darkanita*.

¿Siguió trabajando después de etiquetar? Mueva la etiqueta al último commit (hasta las 11:59 p. m.):

```powershell
git tag -f entrega-final
git push -f origin entrega-final
```

## Problemas comunes

| Síntoma | Causa probable | Solución |
|---|---|---|
| `No module named agente` | Falta `PYTHONPATH` en esa terminal | `$env:PYTHONPATH="src"` (macOS/Linux: `export PYTHONPATH=src`) |
| La demo `--simulado` responde con libros | `GUION_SIMULADO` sigue con la biblioteca | Cambie las entradas de `src/agente/modelo.py` por peticiones y herramientas de su caso |
| La acción no pide aprobación en la demo | La palabra de su petición no está en `PALABRAS_DE_ACCION`, o la herramienta no tiene `@escritura` | Agregue la raíz de la palabra (sin tildes, en minúscula) y revise el decorador |
| `KeyError` con el nombre de un agente | `AGENTES` y `HERRAMIENTAS_POR_AGENTE` no tienen los mismos nombres | Use exactamente los mismos nombres en los dos, y un archivo en `instrucciones/` por agente |
| Una prueba pasa aunque borre el código | La prueba no comprueba el resultado | Verifique lo que quedó escrito o lo que devuelve, no solo que "no falla" |
| Error 429 con Groq u OpenRouter | Límite del plan gratuito | Espere un minuto o use `--simulado`; las pruebas no necesitan llave |
| OpenCode sin cuota (Zen) | Límite del modelo gratuito | `/models` y elija otro modelo gratuito |
| `git push` rechazado | Hay commits en GitHub que no tiene | `git pull --rebase` y otra vez `git push` |
| `tag 'entrega-final' already exists` | Ya etiquetó antes | `git tag -f entrega-final` y `git push -f origin entrega-final` |
| `.env` aparece en `git status` | Falta en `.gitignore` | Agréguelo a `.gitignore`; si ya lo subió: `git rm --cached .env` y cambie su llave |
