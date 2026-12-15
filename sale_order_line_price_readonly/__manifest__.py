# -*- coding: utf-8 -*-
{
    'name': "Sale Order Line Price Readonly",

    'summary': """
        Make sale order line unit price as read only
        """,

    'description': """
        This module simply make sale order line unit price as read only
        the unit price will be taken from product sale price and user  
        should not edit, it is preferred for some use cases   
    """,

    'author': "Bisnis Cycle Consulting",
    'website': "https://manggala-jaya.co.id",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/master/odoo/addons/base/module/module_data.xml
    # for the full list
    'category': 'Sale',
    'version': '14.0.1.0.1',

    # any module necessary for this one to work correctly
    'depends': ['sale',],

    # always loaded
    'data': [
        # 'security/ir.model.access.csv',        
        'views/sale_order_view.xml',
    ],
    # only loaded in demonstration mode
    'demo': [],
}