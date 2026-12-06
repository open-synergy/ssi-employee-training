# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

# HttpSavepointCase -- NOT HttpCase. In 14.0, HttpCase does not set up
# cls.env in setUpClass, so fixtures written there would fail with
# AttributeError before the browser even starts.
from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiEmployeeTrainingParticipant(HttpSavepointCase):
    """Tour tests for the ``employee_training_participant`` instructions."""

    @classmethod
    def _create_open_training(cls, label):
        """Create an open training with four questions and a participant.

        The tour user is a plain internal user (``base.group_user``) whose
        password equals the login, and the participant row belongs to
        the employee of that user.

        :param label: Unique marker of the tour (``Pre`` or ``Post``).
        :return: The open training and the user of the participant.
        """
        admin = cls.env.ref("base.user_admin")
        login = "tour_etp_%s" % label.lower()
        user = (
            cls.env["res.users"]
            .with_context(no_reset_password=True)
            .create(
                {
                    "name": "TOUR ETP %s User" % label,
                    "login": login,
                    "password": login,
                    "groups_id": [(6, 0, [cls.env.ref("base.group_user").id])],
                }
            )
        )
        employee = cls.env["hr.employee"].create(
            {
                "name": "TOUR ETP %s Employee" % label,
                "user_id": user.id,
            }
        )
        training = (
            cls.env["employee_training"]
            .with_user(admin)
            .create(
                {
                    "type_id": cls.training_type.id,
                    "organizer_id": cls.organizer.id,
                    "date_start": "2026-01-01",
                    "date_end": "2026-01-31",
                }
            )
        )
        for sequence in (10, 20, 30, 40):
            cls.env["employee_training_question"].create(
                {
                    "training_id": training.id,
                    "sequence": sequence,
                    "question": "TOUR ETP %s Question %s" % (label, sequence),
                    "option_a": "Option A",
                    "option_b": "Option B",
                    "option_c": "Option C",
                    "option_d": "Option D",
                    "correct_answer": "a",
                }
            )
        cls.env["employee_training_participant"].create(
            {
                "training_id": training.id,
                "employee_id": employee.id,
            }
        )
        # The superuser is not a registered approver on the approval request,
        # so bypass_policy_check is needed to reach Open as setup data.
        training.with_user(admin).action_confirm()
        training.invalidate_cache()
        training.with_user(admin).with_context(
            bypass_policy_check=True
        ).action_approve_approval()
        training.invalidate_cache()
        return training

    @classmethod
    def setUpClass(cls):
        """Create the open trainings and participants for both tours.

        IK: docs/employee_training_participant/01-take-pre-test.md and
        docs/employee_training_participant/02-take-post-test.md
        """
        super().setUpClass()
        cls.training_type = cls.env["employee_training_type"].create(
            {
                "name": "TOUR ETP Type",
                "code": "TOUR-ETP",
            }
        )
        cls.organizer = cls.env["res.partner"].create({"name": "TOUR ETP Organizer"})
        admin = cls.env.ref("base.user_admin")

        # Pre-Condition of 01-take-pre-test.md: open training, pre-test open.
        cls.training_pre = cls._create_open_training("Pre")
        cls.training_pre.with_user(admin).action_open_pre_test()

        # Pre-Condition of 02-take-post-test.md: open training, post-test open.
        cls.training_post = cls._create_open_training("Post")
        cls.training_post.with_user(admin).action_open_post_test()

    def test_take_pre_test(self):
        """Run the take pre-test tour as the participant user.

        IK: docs/employee_training_participant/01-take-pre-test.md
        """
        self.start_tour(
            "/web",
            "ssi_employee_training_employee_training_participant_take_pre_test",
            login="tour_etp_pre",
        )

    def test_take_post_test(self):
        """Run the take post-test tour as the participant user.

        IK: docs/employee_training_participant/02-take-post-test.md
        """
        self.start_tour(
            "/web",
            "ssi_employee_training_employee_training_participant_take_post_test",
            login="tour_etp_post",
        )
