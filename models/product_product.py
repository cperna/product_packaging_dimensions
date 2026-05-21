# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from odoo.exceptions import ValidationError


class ProductProduct(models.Model):
    """Extensión de variantes de producto para agregar especificaciones de empaque."""
    _inherit = 'product.product'
    
    # ===== DIMENSIONES DE EMPAQUE =====
    packaging_length = fields.Float(
        string='Largo de Empaque',
        help='Largo del producto con empaque en centímetros (cm)',
        digits=(10, 2),
        tracking=True
    )
    
    packaging_width = fields.Float(
        string='Ancho de Empaque',
        help='Ancho del producto con empaque en centímetros (cm)',
        digits=(10, 2),
        tracking=True
    )
    
    packaging_height = fields.Float(
        string='Alto de Empaque',
        help='Alto del producto con empaque en centímetros (cm)',
        digits=(10, 2),
        tracking=True
    )
    
    packaging_weight = fields.Float(
        string='Peso Bruto (Empaque)',
        help='Peso total del producto con empaque en kilogramos (kg)',
        digits=(10, 3),
        tracking=True
    )
    
    # ===== CÁLCULOS AUTOMÁTICOS =====
    packaging_volume = fields.Float(
        string='Volumen de Empaque',
        help='Volumen calculado: Largo × Ancho × Alto (cm³)',
        compute='_compute_packaging_volume',
        store=True,
        readonly=True
    )
    
    weight_difference = fields.Float(
        string='Diferencia de Peso',
        help='Diferencia entre el peso bruto (con empaque) y peso neto del producto (kg)',
        compute='_compute_weight_difference',
        store=True,
        readonly=True
    )
    
    # ===== CAMPOS DE CONTROL =====
    packaging_complete = fields.Boolean(
        string='Empaque Completo',
        compute='_compute_packaging_complete',
        store=True,
        help='Indica si todos los datos de dimensiones y peso de empaque están cargados y son mayores que cero.'
    )
    
    packaging_notes = fields.Text(
        string='Notas de Empaque',
        help='Notas adicionales o especificaciones especiales sobre el embalaje de este producto'
    )
    
    # ===== VALIDACIONES DE ENTRADA =====
    @api.constrains('packaging_length', 'packaging_width', 'packaging_height', 'packaging_weight')
    def _check_packaging_values(self):
        """Valida que los valores físicos no sean negativos."""
        for record in self:
            if record.packaging_length < 0:
                raise ValidationError(_('El largo de empaque no puede ser negativo.'))
            if record.packaging_width < 0:
                raise ValidationError(_('El ancho de empaque no puede ser negativo.'))
            if record.packaging_height < 0:
                raise ValidationError(_('El alto de empaque no puede ser negativo.'))
            if record.packaging_weight < 0:
                raise ValidationError(_('El peso bruto de empaque no puede ser negativo.'))
    
    # ===== CÁLCULOS COMPUTADOS =====
    @api.depends('packaging_length', 'packaging_width', 'packaging_height')
    def _compute_packaging_volume(self):
        """Calcula el volumen físico del empaque en centímetros cúbicos (cm³)."""
        for record in self:
            if record.packaging_length and record.packaging_width and record.packaging_height:
                record.packaging_volume = (
                    record.packaging_length * 
                    record.packaging_width * 
                    record.packaging_height
                )
            else:
                record.packaging_volume = 0.0
    
    @api.depends('packaging_weight', 'weight')
    def _compute_weight_difference(self):
        """Calcula la diferencia (tara) entre peso bruto de empaque y peso neto del producto."""
        for record in self:
            if record.packaging_weight:
                # Odoo tiene el campo nativo 'weight' para el peso neto del producto
                record.weight_difference = record.packaging_weight - record.weight
            else:
                record.weight_difference = 0.0
    
    @api.depends('packaging_length', 'packaging_width', 'packaging_height', 'packaging_weight')
    def _compute_packaging_complete(self):
        """Evalúa si el empaque está completo (todas las variables físicas son mayores que cero)."""
        for record in self:
            record.packaging_complete = bool(
                record.packaging_length > 0.0 and 
                record.packaging_width > 0.0 and 
                record.packaging_height > 0.0 and 
                record.packaging_weight > 0.0
            )
    
    # ===== MÉTODOS DE UTILIDAD PÚBLICA =====
    def get_packaging_dimensions_dict(self):
        """Retorna un diccionario estructurado con las dimensiones físicas."""
        self.ensure_one()
        return {
            'length': self.packaging_length,
            'width': self.packaging_width,
            'height': self.packaging_height,
            'volume': self.packaging_volume,
            'weight': self.packaging_weight,
            'weight_difference': self.weight_difference,
        }
    
    def get_packaging_info_text(self):
        """Retorna un bloque de texto preformateado e internacionalizado con los detalles de envío."""
        self.ensure_one()
        return _(
            "Dimensiones: %(length)s cm × %(width)s cm × %(height)s cm\n"
            "Volumen: %(volume)s cm³\n"
            "Peso Bruto: %(weight)s kg\n"
            "Peso Neto: %(net_weight)s kg\n"
            "Diferencia: %(diff)s kg"
        ) % {
            'length': self.packaging_length,
            'width': self.packaging_width,
            'height': self.packaging_height,
            'volume': self.packaging_volume,
            'weight': self.packaging_weight,
            'net_weight': self.weight,
            'diff': self.weight_difference,
        }
