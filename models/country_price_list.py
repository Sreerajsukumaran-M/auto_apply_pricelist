# -*- coding: utf-8 -*-
from datetime import timedelta

from odoo import fields, models


class Country_pricelist(models.Model):
    _name = 'country.pricelist'

    pricelist_id = fields.Many2one('product.pricelist')
    country_id = fields.Many2one('res.country')