# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'Sales Order Report Optional Show Discount',
    'summary': 'Option to show or not discount on Sale Order Report',
    'description': """
                This module add boolean field on sale order
                to give user an option to show or not dsicount field
                on printed sales order document """,  
    'version': '14.0.1.1.2',
    'category': 'Sales Management',
    'sequence': '10',
    'author': 'Jumeldi Panca Putra',
    'license': 'LGPL-3',
    'company': 'PT SAI',
    'maintainer': 'PT SAI',
    'support': 'info@ptsai.co.id',
    'website': 'https://www.ptsai.co.id',
    'depends': ['sale'],
    'demo': [],
    'data': [
        'views/sale_report_template.xml',
        'views/sale_view.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,

}
