# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestEmployeeTrainingOperatingUnit(YamlTransactionCase):
    """Scenario tests for the operating unit of ``employee_training``."""

    def test_employee_training_operating_unit(self):
        """Run the document OU and the visibility scenarios."""
        self.run_yaml_scenario("test_data_employee_training_operating_unit.yaml")
