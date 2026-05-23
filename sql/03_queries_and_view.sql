-- 1. Total sales by month and category
SELECT
    DATE_FORMAT(v.fecha_venta, '%Y-%m') AS mes,
    p.categoria,
    SUM(v.cantidad * p.precio) AS total_ventas
FROM ventas v
INNER JOIN productos p
    ON v.id_producto = p.id_producto
GROUP BY
    DATE_FORMAT(v.fecha_venta, '%Y-%m'),
    p.categoria
ORDER BY
    mes,
    p.categoria;

-- 2. Top 5 customers by purchase amount in the available data period (2023)
SELECT
    c.id_cliente,
    c.nombre,
    SUM(v.cantidad * p.precio) AS total_comprado
FROM ventas v
INNER JOIN clientes c
    ON v.id_cliente = c.id_cliente
INNER JOIN productos p
    ON v.id_producto = p.id_producto
WHERE v.fecha_venta >= '2023-01-01'
  AND v.fecha_venta < '2024-01-01'
GROUP BY
    c.id_cliente,
    c.nombre
ORDER BY
    total_comprado DESC
LIMIT 5;

-- 3. Customer summary view
CREATE VIEW customer_summary_view AS
SELECT
    c.nombre AS cliente,
    c.ciudad,
    SUM(v.cantidad * p.precio) AS total_compras,
    MAX(v.fecha_venta) AS ultima_fecha_compra
FROM clientes c
INNER JOIN ventas v
    ON c.id_cliente = v.id_cliente
INNER JOIN productos p
    ON v.id_producto = p.id_producto
GROUP BY
    c.id_cliente,
    c.nombre,
    c.ciudad;

-- Suggested query to validate the view
SELECT *
FROM customer_summary_view;
