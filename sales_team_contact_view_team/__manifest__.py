# Copyright 2023 Bun Hin Ciong (https://manggala-jaya.co.id)
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

{
    "name": "Sale Team Contact View Team",
    "summary": "Make sales team field shown without need developer mode ",
    "description": """This module is simply make the sales team field in contact form
                   as shown without activating developer mode""",   
    
    "version": "14.0.1.0.1",
    "category": "Sales",
    "website": "https://manggala-jaya.co.id",
    "author": "Business Cycle Consulting, Bun Hin Ciong",
    "license": "AGPL-3",
    "maintainers": ["Bunhin Ciong"],
    "depends": ["sales_team"],
    "data": ["views/res_partner_view_team.xml"],
    "instalable": True,
    "auto_install": False,
}
