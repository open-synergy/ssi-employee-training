# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

# HttpSavepointCase -- NOT HttpCase. In 14.0, HttpCase does not set up
# cls.env in setUpClass, so fixtures written there would fail with
# AttributeError before the browser even starts.
from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiEmployeeTrainingType(HttpSavepointCase):
    """Tour tests for the ``employee_training_type`` work instructions."""

    @classmethod
    def setUpClass(cls):
        """Create the sequence template required by Generate Code."""
        super().setUpClass()
        # Pre-Condition for Generate Code (docs/employee_training_type/
        # 01-create.md, Flow 5): an active sequence.template for this model
        # is required, or the button raises a UserError.
        cls.code_sequence = cls.env["ir.sequence"].create(
            {
                "name": "TOUR Training Type Code Sequence",
                "code": "ssi_employee_training.tour.type",
                "prefix": "TOURETT",
                "padding": 4,
            }
        )
        cls.code_sequence_template = cls.env["sequence.template"].create(
            {
                "name": "TOUR Training Type Sequence Template",
                "model_id": cls.env["ir.model"]._get_id("employee_training_type"),
                "sequence_field_id": cls.env["ir.model.fields"]
                ._get("employee_training_type", "code")
                .id,
                "date_field_id": cls.env["ir.model.fields"]
                ._get("employee_training_type", "create_date")
                .id,
                "sequence_selection_method": "use_sequence",
                "sequence_id": cls.code_sequence.id,
            }
        )

    def test_create(self):
        """Run the create tour for ``employee_training_type``.

        IK: docs/employee_training_type/01-create.md
        """
        self.start_tour(
            "/web",
            "ssi_employee_training_employee_training_type_create",
            login="admin",
        )
