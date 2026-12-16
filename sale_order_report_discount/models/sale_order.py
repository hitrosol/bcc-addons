from odoo import _, api, fields, models



class SaleOrder(models.Model):

    _inherit = "sale.order"

    print_no_disc = fields.Boolean("Print Discount in Line", default=True)