# -*- coding: utf-8 -*-
from odoo import models, fields


class ProductTemplate(models.Model):
    """Extensión de la plantilla de producto para delegar especificaciones a la variante principal."""
    _inherit = 'product.template'
    
    # ===== MAQUEO DE DIMENSIONES (DELEGADAS A VARIANT_ID) =====
    packaging_length = fields.Float(
        string='Largo de Empaque',
        related='product_variant_id.packaging_length',
        readonly=False,
        store=True,
        help='Largo del producto con empaque en centímetros (cm)'
    )
    
    packaging_width = fields.Float(
        string='Ancho de Empaque',
        related='product_variant_id.packaging_width',
        readonly=False,
        store=True,
        help='Ancho del producto con empaque en centímetros (cm)'
    )
    
    packaging_height = fields.Float(
        string='Alto de Empaque',
        related='product_variant_id.packaging_height',
        readonly=False,
        store=True,
        help='Alto del producto con empaque en centímetros (cm)'
    )
    
    packaging_weight = fields.Float(
        string='Peso Bruto (Empaque)',
        related='product_variant_id.packaging_weight',
        readonly=False,
        store=True,
        help='Peso total del producto con empaque en kilogramos (kg)'
    )
    
    packaging_volume = fields.Float(
        string='Volumen de Empaque',
        related='product_variant_id.packaging_volume',
        readonly=True,
        store=True,
        help='Volumen total calculado: Largo × Ancho × Alto (cm³)'
    )
    
    weight_difference = fields.Float(
        string='Diferencia de Peso',
        related='product_variant_id.weight_difference',
        readonly=True,
        store=True,
        help='Diferencia entre peso bruto y neto (kg)'
    )
    
    packaging_complete = fields.Boolean(
        string='Empaque Completo',
        related='product_variant_id.packaging_complete',
        readonly=True,
        store=True,
        help='Indica si las dimensiones de empaque de la variante principal están completas.'
    )
    
    packaging_notes = fields.Text(
        string='Notas de Empaque',
        related='product_variant_id.packaging_notes',
        readonly=False,
        store=True,
        help='Notas o instrucciones especiales asociadas al embalaje del producto.'
    )
