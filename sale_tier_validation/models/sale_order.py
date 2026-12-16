# Copyright 2019 Open Source Integrators
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError, UserError


class SaleOrder(models.Model):
    _name = "sale.order"
    _inherit = ["sale.order", "tier.validation"]
    _state_from = ["draft", "sent", "to approve"]
    _state_to = ["sale", "approved"]
    _tier_validation_manual_config = False



    is_quotation = fields.Boolean(compute="_compute_is_quotation_authorized", string="Is Quotation Authorized")

    def _compute_is_quotation_authorized(self):
        for order in self:
            quote_reviewers = order.review_ids.filtered(lambda r: "Quotation" in r.name)
            order.is_quotation = (order.state in ("sent","sale","done")
                                  or (order.state == "draft" and order.validated)
                                  #or (order.state == "draft" and not order.need_validation and not quote_reviewers)
                                  or (order.state == "draft" and not order.need_validation and not any(quote_reviewers.filtered(lambda l: l.status in ("pending", "rejected"))))
                                  #and all(quote_reviewers.filtered(lambda l: l.status == "approved"))
            )


    def action_quotation_send(self):
        for order in self:
            if not order.is_quotation:
                raise ValidationError(_("The Quotation is need enough validation before you can send or print"))
        return super().action_quotation_send()

    def _get_forbidden_state_confirm(self):
        return {'draft', 'done', 'cancel'}

    def action_quotation_sent(self):
        if self.filtered(lambda so: not so.is_quotation):
            raise UserError(_('Only quotation reviewed as valid can be marked as sent directly'))
        return super().action_quotation_sent()

    @api.model
    def _get_under_validation_exceptions(self):
        """Extend for more field exceptions."""
#        if any(self.filtered(lambda so: so.is_quotation = False)):
#            return ["message_follower_ids", "access_token"]
        return ["message_follower_ids", "access_token", "state"]

    def _check_allow_write_under_validation(self, vals):
        """Allow to add exceptions for fields that are allowed to be written
        even when the record is under validation."""
        exceptions = self._get_under_validation_exceptions()
        if any(val not in exceptions for val in vals):
            return False
        return True

    def write(self, vals):
        for order in self:
            if (order.state == "draft"
                and order.is_quotation
            ):
                return super().write(vals)

            elif (
                order.state == "draft"
                and order.review_ids
                and not order.validated
                and not order.rejected
                and not order._check_allow_write_under_validation(vals)
            ):
                raise ValidationError(_("The Quptation is under validation."))
            else:
                return super().write(vals)

    def _get_requested_notification_subtype(self):
        return "sale_tier_validation.sale_order_tier_validation_requested"

    def _get_accepted_notification_subtype(self):
        return "sale_tier_validation.sale_order_tier_validation_accepted"

    def _get_rejected_notification_subtype(self):
        return "sale_tier_validation.sale_order_tier_validation_rejected"

