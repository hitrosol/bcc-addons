# -*- coding: utf-8 -*-
{
    'name': "Sale Tier Validation Extend",

    'summary': """
        Control Quotation Befeore Send to Customer  
        """,

    'description': """
        This module put additional control when draft of sales order
        or quotation is sent before requesting the validation
    """,

    'author': "Bisnis Cycle Consulting",
    'website': "https://manggala-jaya.co.id",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/master/odoo/addons/base/module/module_data.xml
    # for the full list
    'category': 'Sale',
    'version': '14.0.1.0.1',

    # any module necessary for this one to work correctly
    'depends': ['sale', 'sale_tier_validation',],

    # always loaded
    'data': [
        #'security/send_quotation_security.xml',        
        'views/sale_order_view.xml',
        #'views/sale_report.xml',
    ],
    # only loaded in demonstration mode
    'demo': [],
}
