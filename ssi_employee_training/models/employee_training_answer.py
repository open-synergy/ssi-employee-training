# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import UserError, ValidationError


class EmployeeTrainingAnswer(models.Model):
    """Answer of a participant to one question of a test.

    There is one answer per participant, question and test type. It
    can only be created or changed while the test is open and the
    participant has not submitted it.
    """

    _name = "employee_training_answer"
    _description = "Employee Training Answer"

    participant_id = fields.Many2one(
        comodel_name="employee_training_participant",
        string="Participant",
        required=True,
        ondelete="cascade",
        help="Participant that gave the answer.",
    )
    user_id = fields.Many2one(
        comodel_name="res.users",
        string="User",
        related="participant_id.user_id",
        store=True,
        help="User of the participant. It is the key of the access rule.",
    )
    question_id = fields.Many2one(
        comodel_name="employee_training_question",
        string="Question",
        required=True,
        ondelete="cascade",
        help="Question that was answered.",
    )
    test_type = fields.Selection(
        string="Test Type",
        selection=[
            ("pre", "Pre-Test"),
            ("post", "Post-Test"),
        ],
        required=True,
        help="Test that the answer belongs to.",
    )
    answer = fields.Selection(
        string="Answer",
        selection=[
            ("a", "A"),
            ("b", "B"),
            ("c", "C"),
            ("d", "D"),
            ("e", "E"),
        ],
        required=True,
        help="Option chosen by the participant.",
    )
    is_correct = fields.Boolean(
        string="Is Correct",
        compute="_compute_is_correct",
        store=True,
        groups="ssi_employee_training.employee_training_viewer_group",
        help="Checked when the answer equals the correct answer of the "
        "question. Only users in the training viewer group can read it.",
    )

    @api.depends("answer", "question_id.correct_answer")
    def _compute_is_correct(self):
        """Compare the answer with the correct answer of the question."""
        for record in self:
            record.is_correct = record.answer == record.question_id.correct_answer

    @api.constrains("participant_id", "question_id", "test_type")
    def _check_unique_answer(self):
        """Reject a second answer for the same participant and question.

        :raises ValidationError: If another answer has the same
            participant, question and test type.
        """
        for record in self:
            if not record._unique_answer_condition():
                error_message = (
                    _(
                        """
Context: Save employee training answer
Database ID: %s
Problem: Question is already answered for this test
Solution: Change the existing answer instead of adding another one
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    def _unique_answer_condition(self):
        """Tell whether the answer is unique for its test.

        :return: ``True`` if no other answer has the same participant,
            question and test type.
        :rtype: bool
        """
        self.ensure_one()
        criteria = [
            ("participant_id", "=", self.participant_id.id),
            ("question_id", "=", self.question_id.id),
            ("test_type", "=", self.test_type),
            ("id", "!=", self.id),
        ]
        return not self.sudo().search_count(criteria)

    @api.model
    def _check_test_editable(self, participant, test_type):
        """Check that the test of the participant still accepts answers.

        :param participant: ``employee_training_participant`` record.
        :param test_type: ``pre`` or ``post``.
        :raises UserError: If the test is closed or already submitted.
        """
        participant = participant.sudo()
        training = participant.training_id
        closed = not training["%s_test_open" % test_type]
        submitted = participant["%s_test_submitted" % test_type]
        if closed or submitted:
            error_message = (
                _(
                    """
Context: Save employee training answer
Database ID: %s
Problem: Test is closed or already submitted
Solution: Answers can only change while the test is open and not submitted
"""
                )
                % (participant.id,)
            )
            raise UserError(error_message)

    @api.model_create_multi
    def create(self, vals_list):
        """Create answers, refusing it when the test no longer accepts them."""
        obj_participant = self.env["employee_training_participant"]
        for vals in vals_list:
            participant = obj_participant.browse(vals.get("participant_id"))
            self._check_test_editable(participant, vals.get("test_type"))
        return super().create(vals_list)

    def write(self, vals):
        """Update answers, refusing it when the test no longer accepts them."""
        if {"participant_id", "question_id", "test_type", "answer"} & set(vals):
            for record in self:
                self._check_test_editable(record.participant_id, record.test_type)
        return super().write(vals)
