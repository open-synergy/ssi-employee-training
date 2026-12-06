# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestEmployeeTraining(YamlTransactionCase):
    """Scenario tests for ``employee_training`` and its test API."""

    def setUp(self):
        """Create an open training with one participant and three questions.

        The training is confirmed and approved by the admin user, so it
        is in open state and the pre-test is open. The participant is a
        plain internal user.
        """
        super().setUp()
        admin = self.env.ref("base.user_admin")
        self.trainee = self.env["res.users"].create(
            {
                "name": "Python Trainee",
                "login": "ett_python_trainee@example.com",
                "groups_id": [(6, 0, [self.env.ref("base.group_user").id])],
            }
        )
        employee = self.env["hr.employee"].create(
            {"name": "Python Trainee", "user_id": self.trainee.id}
        )
        training = (
            self.env["employee_training"]
            .with_user(admin)
            .create(
                {
                    "type_id": self.env["employee_training_type"]
                    .create({"name": "Python Type", "code": "TTT-PY"})
                    .id,
                    "organizer_id": self.env["res.partner"]
                    .create({"name": "Python Organizer"})
                    .id,
                    "date_start": "2026-01-01",
                    "date_end": "2026-01-31",
                }
            )
        )
        # Sequences 30, 10 and 20 are created out of order on purpose.
        self.questions = self.env["employee_training_question"]
        for sequence in (30, 10, 20):
            self.questions |= self.env["employee_training_question"].create(
                {
                    "training_id": training.id,
                    "sequence": sequence,
                    "question": "Question %s" % sequence,
                    "option_a": "Option A",
                    "option_b": "Option B",
                    "option_c": "Option C",
                    "option_d": "Option D",
                    "correct_answer": "a",
                }
            )
        self.participant = self.env["employee_training_participant"].create(
            {"training_id": training.id, "employee_id": employee.id}
        )
        training.with_user(admin).action_confirm()
        training.invalidate_cache()
        training.with_user(admin).action_approve_approval()
        training.invalidate_cache()
        training.with_user(admin).action_open_pre_test()
        self.training = training

    def test_employee_training(self):
        """Run the workflow, score, access and lock scenarios."""
        self.run_yaml_scenario("test_data_employee_training.yaml")

    def test_get_test_data(self):
        """Assert the dict returned by ``get_test_data``.

        Pure Python — trigger P1 (L-01: the ``call`` action discards the
        return value of the method). The test checks that the questions
        come ordered by sequence, that no correct answer is exposed and
        that only the first call stores the start time.
        """
        participant = self.participant.with_user(self.trainee)
        self.assertFalse(participant.sudo().pre_test_start_time)
        data = participant.get_test_data("pre")
        first_start = participant.sudo().pre_test_start_time
        self.assertTrue(first_start)
        ordered = self.questions.sorted("sequence")
        self.assertEqual([q["id"] for q in data["questions"]], ordered.ids)
        for question in data["questions"]:
            self.assertEqual(
                [option["key"] for option in question["options"]],
                ["a", "b", "c", "d"],
            )
            self.assertNotIn("correct_answer", question)
        self.assertFalse(data["submitted"])
        self.assertEqual(data["answers"], {})
        participant.save_answer("pre", ordered[0].id, "b")
        data = participant.get_test_data("pre")
        self.assertEqual(data["answers"], {ordered[0].id: "b"})
        self.assertEqual(participant.sudo().pre_test_start_time, first_start)

    def test_get_test_data_submitted_is_read_only(self):
        """Assert the read only data returned after the test is submitted.

        Pure Python — trigger P1 (L-01: the ``call`` action discards the
        return value of the method).
        """
        participant = self.participant.with_user(self.trainee)
        participant.get_test_data("pre")
        for question in self.questions:
            participant.save_answer("pre", question.id, "a")
        participant.submit_test("pre")
        data = participant.get_test_data("pre")
        self.assertTrue(data["submitted"])
        self.assertEqual(data["score"], 5.0)
