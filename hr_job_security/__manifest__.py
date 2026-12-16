# Copyright 2022 Business Cycle Consulting (https://manggala-jaya.co.id)
# @author Bun Hin
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

{
    'name': "Hr Job Viewer Security",

    'summary': """
        Add base user to access hr job as viewer only""",

    'description': """
        This module simply add base group user to acces hr job model
        for read only
    """,

    'author': "Bisnis Cycle Cosulting",
    'website': "http://www.manggala-jaya.co.id",

    'category': 'Hr',
    'license': 'AGPL-3',
    'depends': ['base', 'hr'],
    'data': [
        'security/ir.model.access.csv',
    ],
    'installable': True,
}
