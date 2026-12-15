# -*- coding: utf-8 -*-
{
    'name': "Indonesia Topsindo Financial Report",

    'summary': """
        Indonesia Financial Report BS PnL and Cash Flow Statement""",

    'description': """
        This addon will generate financial report template for balance sheet
        profit and lost, pnl per branch, and cash flow statement on mis builder  

    """,

    'author': "Bisnis Cycle Cosulting",
    'website': "http://www.manggala-jaya.co.id",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/master/odoo/addons/base/module/module_data.xml
    # for the full list
    'category': 'Account',
    'version': '14.0.1.0.1',
    'license': 'AGPL-3',

    # any module necessary for this one to work correctly
    'depends': ['account', 'mis_builder',],

    # always loaded
    'data': [        
        # 'security/ir.model.access.csv',        
        'data/mis_finance_report_style.xml',
        'data/mis_balance_sheet_report.xml',
        'data/mis_profit_and_lost_report.xml',
        #'data/mis_cashflow_report.xml',
    ],
    # only loaded in demonstration mode
    'demo': [],
}
