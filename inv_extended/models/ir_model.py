from odoo import api, models


class IrModel(models.Model):
    _inherit = 'ir.model'

    @api.model
    def _is_valid_for_model_selector(self, model):
        return model not in {
            'bank.rec.widget',
            'bank.rec.widget.line',
        } and super()._is_valid_for_model_selector(model)
