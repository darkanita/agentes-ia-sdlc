# Caso · Inventario de una tienda

**Quién lo usa:** La persona encargada de compras de una tienda ficticia de papelería.
**Qué hace el agente:** Consulta existencias y registra pedidos a proveedores (con aprobación).

## Los datos
Están en `datos/inventario.json`. Son **inventados**: puede cambiarlos o agregar registros.

`productos` (sku, nombre, categoría, stock, stock_minimo, precio en pesos, proveedor) y `proveedores` (id, nombre). Datos inventados.

**Casos borde que ya traen** (úselos en sus pruebas): P003 tiene stock 0; P004 está justo en su mínimo (¿está bajo el mínimo?); P005 está apenas por debajo.

## Herramientas sugeridas
Necesita **dos** (tres en pareja), al menos **una de escritura**. Puede cambiarlas.

| Herramienta | Tipo | Qué hace | Errores que debe manejar (`ValueError`) |
|---|---|---|---|
| `consultar_stock(texto)` | lectura | Productos cuyo nombre o sku contiene el texto, con su stock | Ningún producto coincide |
| `productos_bajo_minimo()` | lectura | Productos con stock por debajo de su mínimo | — |
| `registrar_pedido(sku, cantidad)` | escritura | Registra un pedido al proveedor del producto | Sku que no existe; cantidad menor o igual a cero |

## Agentes sugeridos
- `consultas`: las herramientas de lectura.
- `acciones`: la de escritura (pide aprobación) y, si la necesita, alguna de lectura.

## Peticiones para probar su agente
1. ¿Cuántos lápices HB quedan?
2. ¿Qué productos están por debajo del mínimo?
3. ¿Cuántas tijeras hay?
4. Pide 100 borradores
5. Pide más (debe preguntar: ¿qué producto? ¿cuántos?)

Úselas en el ejemplo de ejecución del README y como los cinco casos de su `HARNESS.md`.

## Una historia para empezar (`specs/0001-.../HISTORIA.md`)
**Como** encargada de compras, **quiero** ver qué productos están por debajo de su stock mínimo, **para** pedirlos antes de que se agoten.
