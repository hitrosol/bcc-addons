# -*- coding: utf-8 -*-
{
    'name': "product seller info group",

    'summary': """
        Show supplierinfo on product form for purchase user""",

    'description': """
        This addon simply hide seller info in product form view 
        for user not in purchase user or manager group

    """,

    'author': "Bisnis Cycle Cosulting",
    'website': "http://www.manggala-jaya.co.id",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/master/odoo/addons/base/module/module_data.xml
    # for the full list
    'category': 'Purchase',
    'version': '14.0.1.0.1',

    # any module necessary for this one to work correctly
    'depends': ['purchase',],

    # always loaded
    'data': [        
        # 'security/ir.model.access.csv',        
        'views/product_view.xml',
    ],
    # only loaded in demonstration mode
    'demo': [],
}