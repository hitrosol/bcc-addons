# Copyright 2022 Business Cycle Consulting
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from psycopg2 import IntegrityError

from odoo import tools
from odoo.tests import SavepointCase


class TestHrExpenseType(SavepointCase):
    @classmethod
    def setUpClass(cls):
        super(TestHrExpenseType, cls).setUpClass()
        cls.expense_type = cls.env.ref(
            "hr_expense_type.hr_expense_type_sa"
        )

    def test_00_duplicate(self):
        # Test Duplicate Expense type

        with self.assertRaises(IntegrityError), tools.mute_logger("odoo.sql_db"):
            self.expense_type.create(dict(name=self.expense_type.name))
