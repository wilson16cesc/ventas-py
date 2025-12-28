-- Ventas Totales por Mes y Categoria.
SELECT 
    MONTH(v.fecha_venta) AS mes,
    p.categoria,
    SUM(v.cantidad * p.precio) AS total_ventas
FROM Ventas v
JOIN Productos p ON v.id_producto = p.id_producto
GROUP BY mes, p.categoria
ORDER BY mes;


-- Top 5 Clientes con mayores Compras 
SELECT 
    c.nombre,
    SUM(v.cantidad * p.precio) AS total_compras
FROM Ventas v
JOIN Clientes c ON v.id_cliente = c.id_cliente
JOIN Productos p ON v.id_producto = p.id_producto
GROUP BY c.nombre
ORDER BY total_compras DESC
LIMIT 5;

--Vista Cliente Ciudad total de compras ultima fecha Compra

CREATE VIEW resumen_clientes AS
SELECT 
    c.nombre,
    c.ciudad,
    SUM(v.cantidad * p.precio) AS total_compras,
    MAX(v.fecha_venta) AS ultima_compra
FROM clientes c
LEFT JOIN ventas v ON c.id_cliente = v.id_cliente
LEFT JOIN productos p ON v.id_producto = p.id_producto
GROUP BY c.id_cliente;


