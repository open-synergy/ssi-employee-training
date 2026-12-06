# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiEmployeeTraining(HttpSavepointCase):
    """UI tours for the ``employee_training`` transaction."""

    @classmethod
    def setUpClass(cls):
        """Create the Pre-Condition data of every employee_training IK.

        Each training is brought to the state required by its IK through
        action methods, never through UI clicks. Every tour finds its
        record by a unique organizer name.
        """
        super().setUpClass()
        admin = cls.env.ref("base.user_admin")
        cls.training_type = cls.env["employee_training_type"].create(
            {
                "name": "TOUR ETR Type",
                "code": "TOUR-ETR",
            }
        )
        cls.cancel_reason = cls.env["base.cancel_reason"].create(
            {
                "name": "TOUR ETR Cancel Reason",
                "code": "TOUR-ETR-CANCEL",
                "global_use": True,
            }
        )

        def _create_training(organizer_name):
            """Create a draft training for the given organizer name.

            :param str organizer_name: Name of the organizer partner.
            :return: The new training record.
            :rtype: recordset
            """
            organizer = cls.env["res.partner"].create({"name": organizer_name})
            return (
                cls.env["employee_training"]
                .with_user(admin)
                .create(
                    {
                        "type_id": cls.training_type.id,
                        "organizer_id": organizer.id,
                        "date_start": "2026-01-01",
                        "date_end": "2026-01-31",
                    }
                )
            )

        def _approve(training):
            """Confirm and approve the training until it is open.

            :param training: Draft training to move forward.
            :return: None
            """
            training.action_confirm()
            training.invalidate_cache()
            training.with_context(bypass_policy_check=True).action_approve_approval()
            training.invalidate_cache()

        # 01-create.md -- no pre-existing record; the organizer partner
        # must exist to be picked.
        cls.env["res.partner"].create({"name": "TOUR ETR Create Organizer"})

        # 04-confirm.md -- Draft record to confirm.
        cls.training_confirm = _create_training("TOUR ETR Confirm Organizer")

        # 05-approve.md -- Waiting for Approval record to approve.
        cls.training_approve = _create_training("TOUR ETR Approve Organizer")
        cls.training_approve.action_confirm()
        cls.training_approve.invalidate_cache()

        # 09-finish.md -- On Progress record to finish.
        cls.training_finish = _create_training("TOUR ETR Finish Organizer")
        _approve(cls.training_finish)

        # 10-cancel.md -- On Progress record to cancel.
        cls.training_cancel = _create_training("TOUR ETR Cancel Organizer")
        _approve(cls.training_cancel)

    def test_create(self):
        """Run the create tour.

        IK: docs/employee_training/01-create.md
        """
        self.start_tour(
            "/web",
            "ssi_employee_training_employee_training_create",
            login="admin",
        )

    def test_confirm(self):
        """Run the confirm tour.

        IK: docs/employee_training/04-confirm.md
        """
        self.start_tour(
            "/web",
            "ssi_employee_training_employee_training_confirm",
            login="admin",
        )

    def test_approve(self):
        """Run the approve tour.

        IK: docs/employee_training/05-approve.md
        """
        self.start_tour(
            "/web",
            "ssi_employee_training_employee_training_approve",
            login="admin",
        )

    def test_finish(self):
        """Run the finish tour.

        IK: docs/employee_training/09-finish.md
        """
        self.start_tour(
            "/web",
            "ssi_employee_training_employee_training_finish",
            login="admin",
        )

    def test_cancel(self):
        """Run the cancel tour.

        IK: docs/employee_training/10-cancel.md
        """
        self.start_tour(
            "/web",
            "ssi_employee_training_employee_training_cancel",
            login="admin",
        )
