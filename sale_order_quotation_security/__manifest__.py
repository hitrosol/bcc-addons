# -*- coding: utf-8 -*-
{
    'name': "Sale Order Quotation Security",

    'summary': """
        Control who can Print and Sending Sale Order Quotation 
        """,

    'description': """
        This module simply add a security group therefore user as member
        of this group can send and print sale order or quotation 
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
        'security/send_quotation_security.xml',        
        'views/sale_order_view.xml',
        'views/sale_report.xml',
    ],
    # only loaded in demonstration mode
    'demo': [],
}