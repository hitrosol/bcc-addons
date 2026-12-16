from odoo import _, api, fields, models


class CrmProductGroup(models.Model):
    _name = "crm.product.group"

    name = fields.Char("Proudct Group")
    short_code = fields.Char(string="Short Code", translate=True)
    company_id = fields.Many2one(
        'res.company', 'Company',
        default=lambda self: self.env.company, index=True,
        help='Let this field empty if this product group is shared between companies')


    _sql_constraints = [
        ('name_uniq', 'unique (name)', "Group name already exists!"),
    ]


class CrmFundingSource(models.Model):
    _name = "crm.funding.source"
    name = fields.Char("Funding Source")
    short_name = fields.Char(string="Short Name", translate=True)
    company_id = fields.Many2one(
        'res.company', 'Company',
        default=lambda self: self.env.company, index=True,
        help='Let this field empty if this funding source is shared between companies')

    _sql_constraints = [
        ('name_uniq', 'unique (name)', "Funding name already exists!"),
    ]


class CrmLead(models.Model):

    _inherit = "crm.lead"

    product_group_id = fields.Many2one(comodel_name="crm.product.group", string="Product Group")
    funding_source_id = fields.Many2one(comodel_name="crm.funding.source", string="Funding Source")
