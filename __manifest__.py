# -*- coding: utf-8 -*-
{
    'name': 'Dimensiones de Empaque de Productos (Odoo 17)',
    'version': '17.0.1.0.0',
    'category': 'Inventory/Warehouse',
    'summary': 'Gestión genérica y profesional de dimensiones, volumen y peso de empaque para productos y variantes en Odoo 17',
    'description': """
Módulo Genérico de Gestión de Empaques (Odoo 17)
================================================
Este módulo añade herramientas profesionales para gestionar los datos de empaque directamente en los productos y variantes de Odoo 17:
- Campos físicos: Largo (cm), Ancho (cm), Alto (cm) y Peso Bruto (kg).
- Cálculos automáticos: Volumen de empaque (cm³), diferencia de peso (peso bruto vs neto).
- Control de completitud: Indicador visual de datos de empaque completos.
- Integración en eCommerce: Vista limpia de especificaciones físicas en la ficha del producto.
- Reportes técnicos: Descarga de documentos PDF con el resumen de dimensiones de productos seleccionados.
    """,
    'author': 'Carlos Pernalete / Odoo Developer',
    'depends': ['product', 'stock', 'website_sale', 'sale'],
    'data': [
        'views/product_product_views.xml',
        'views/product_template_views.xml',
        'views/website_product_views.xml',
        'reports/product_packaging_report.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
