# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'CRM Opportunity Funding Source',
    'version': '14.0.1.0.1',
    'category': 'CRM',
    'summary': 'Adding Product Group and Funding Source',
    'sequence': '50',
    'author': 'Jumeldi Panca Putra - Bun Hin Ciong',
    'license': 'LGPL-3',
    'support': 'info@manggala-jaya.co.id',
    'website': 'https://manggala-jaya.co.id',
    'depends': ['base','crm','sales_team_security_sale',],
    'demo': [],
    'data': [
        'views/crm_view.xml',
        'data/data.xml',
        'security/ir.model.access.csv'
    ],
    'installable': True,
    'application': False,
    'auto_install': False,

}
