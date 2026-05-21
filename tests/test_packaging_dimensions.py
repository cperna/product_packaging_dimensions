# -*- coding: utf-8 -*-
from odoo.tests.common import TransactionCase
from odoo.exceptions import ValidationError


class TestProductPackagingDimensions(TransactionCase):
    """Pruebas unitarias para validar las especificaciones y cálculos de empaque."""
    
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # Creamos un producto genérico de prueba con un peso neto de 1.200 kg
        cls.product = cls.env['product.product'].create({
            'name': 'Producto de Prueba para Empaques',
            'weight': 1.200,
        })

    def test_01_computes_and_flags(self):
        """Valida que los cálculos automáticos de volumen y diferencia de peso se ejecuten correctamente."""
        self.product.write({
            'packaging_length': 20.0,
            'packaging_width': 10.0,
            'packaging_height': 5.0,
            'packaging_weight': 1.500,  # Peso Bruto de 1.500 kg
        })
        
        # Volumen calculado: 20 * 10 * 5 = 1000 cm³
        self.assertEqual(
            self.product.packaging_volume, 1000.0, 
            "ERROR: El volumen de empaque calculado no coincide con la fórmula matemática."
        )
        
        # Diferencia tara: 1.500 bruto - 1.200 neto = 0.300 kg
        self.assertAlmostEqual(
            self.product.weight_difference, 0.300, places=3,
            msg="ERROR: La diferencia entre peso bruto y peso neto no es correcta."
        )
        
        # Verificar que el empaque se marque como completo
        self.assertTrue(
            self.product.packaging_complete, 
            "ERROR: El empaque debería estar completo al ingresar todas las dimensiones mayores a cero."
        )

    def test_02_incomplete_flag(self):
        """Valida que si falta algún campo o es cero, el empaque se marque como incompleto."""
        self.product.write({
            'packaging_length': 20.0,
            'packaging_width': 10.0,
            'packaging_height': 0.0,  # Altura ausente/cero
            'packaging_weight': 1.500,
        })
        
        self.assertFalse(
            self.product.packaging_complete, 
            "ERROR: El flag de empaque completo no debería activarse si uno de los valores es cero."
        )

    def test_03_negative_length_raises_validation_error(self):
        """Valida que no se permitan valores físicos negativos para las dimensiones."""
        with self.assertRaises(ValidationError):
            self.product.write({'packaging_length': -5.0})

    def test_04_negative_weight_raises_validation_error(self):
        """Valida que no se permitan valores de peso negativos."""
        with self.assertRaises(ValidationError):
            self.product.write({'packaging_weight': -0.1})
