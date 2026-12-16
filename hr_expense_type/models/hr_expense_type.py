# Copyright 2017-2018 Business Cycle Consulting
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import fields, models


class HrExpenseType(models.Model):

    _name = "hr.expense.type"
    _description = "Expense Type"

    name = fields.Char(string="Expense Type", required=True, translate=True)
    ref = fields.Char(string="Short Name", translate=True)
    company_id = fields.Many2one(
        'res.company', 'Company',
        default=lambda self: self.env.company, index=True,
        help='Let this field empty if this expense type is shared between companies')


    _sql_constraints = [
        ("name_uniq", "unique (name)", "Expense Type already exists!")
    ]
