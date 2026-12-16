# Copyright (c) 2022 Business Cycle Consulting
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from odoo import _, api, models
from odoo.exceptions import UserError


class SaleOrderReport(models.AbstractModel):
    _name = "report.sale.report_saleorder"
    _description = "Sale Order Report"

    @api.model
    def _get_report_values(self, docids, data=None):
        docs = self.env["sale.order"].browse(docids)
        for rec in docs:
            if (not rec.is_quotation
                and rec.state not in ("sent", "approved", "done")
               ):
#                   rec._request_approval()
                   raise UserError(
                    _(
                        "Your quotation needs for validation. You may need "
                        "to request validation or wait until or reviewers "
                        "validate the quotation"
                    )
                )
        return {"doc_model": "sale.order", "docs": docs}
