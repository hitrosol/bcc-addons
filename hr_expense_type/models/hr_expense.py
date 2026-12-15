# Copyright 2022 Business Cycle Consulting
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import fields, models


class HrExpense(models.Model):
    _inherit = "hr.expense"

    expense_type_id = fields.Many2one(
        comodel_name="hr.expense.type", string="Traveling Type"
    )
