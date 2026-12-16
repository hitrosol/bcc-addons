# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from odoo import api, fields, models


class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    @api.model
    def _get_default_manager(self):
        user_manager_id = False
        employee_id = self.env['hr.employee'].\
            search([('user_id','=', self.env.user.id)], limit=1)
        if employee_id:
            user_manager_id = employee_id.parent_id.user_id or False
        return user_manager_id

    user_manager_id = fields.Many2one("res.users",
                                      string="Manager",
                                      default=_get_default_manager)
