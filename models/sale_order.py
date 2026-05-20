# -*- coding: utf-8 -*-
from datetime import timedelta

from odoo import fields, models,api


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    def action_confirm(self):
        if self.partner_id.country_id:
            check =self.env['country.pricelist'].search([('country_id','=',self.partner_id.country_id)])
            self.write({'pricelist_id':check.pricelist_id,})

        return super().action_confirm()