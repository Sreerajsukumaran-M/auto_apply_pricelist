# -*- coding: utf-8 -*-
{
    'name': 'auto_apply_pricelist',
    'version': '1.0',
    'summary': 'Auto apply pricelist',
    'category': 'Real Estate',
    'depends': ['product','sale','contacts'],
    'data': [
        'security/ir.model.access.csv',
        'views/country_price_list_view.xml',
        'views/country_pricelist_menu.xml',


    ],
    'installable': True,
    'application': True,
}