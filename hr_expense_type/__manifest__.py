# Copyright 2022 Business Cycle Consulting
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

{
    "name": "Hr Expense Type",
    "summary": "Adds an expense type to hr-expense",
    "version": "14.0.1.0.1",
    "license": "AGPL-3",
    "author": "Business Cycle Consulting, Odoo Community Association (OCA)",
    "website": "https://github.com/OCA/hr-expense",
    "depends": ["base", "hr_expense"],
    "data": [
        "security/hr_expense_type.xml",
        "views/hr_expense_type.xml",
        "views/hr_expense.xml",
    ],
    "demo": ["demo/hr_expense_type.xml"],
    "installable": True,
}
