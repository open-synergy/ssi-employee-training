# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import UserError, ValidationError


class EmployeeTrainingQuestion(models.Model):
    """Multiple choice question of an employee training.

    The same questions are used by the pre-test and the post-test.
    Options A to D are required and option E is optional. Only users in
    the viewer group can read the correct answer. A question can not be
    added, changed or removed once the training has any answer.
    """

    _name = "employee_training_question"
    _description = "Employee Training Question"
    _order = "sequence, id"

    training_id = fields.Many2one(
        comodel_name="employee_training",
        string="Training",
        required=True,
        ondelete="cascade",
        help="Training that owns the question.",
    )
    sequence = fields.Integer(
        string="Sequence",
        default=10,
        help="Order of the question on the test page.",
    )
    question = fields.Text(
        string="Question",
        required=True,
        help="Text of the question.",
    )
    option_a = fields.Char(
        string="Option A",
        required=True,
        help="Text of option A.",
    )
    option_b = fields.Char(
        string="Option B",
        required=True,
        help="Text of option B.",
    )
    option_c = fields.Char(
        string="Option C",
        required=True,
        help="Text of option C.",
    )
    option_d = fields.Char(
        string="Option D",
        required=True,
        help="Text of option D.",
    )
    option_e = fields.Char(
        string="Option E",
        required=False,
        help="Text of option E. Leave empty when the question has only "
        "four options.",
    )
    correct_answer = fields.Selection(
        string="Correct Answer",
        selection=[
            ("a", "A"),
            ("b", "B"),
            ("c", "C"),
            ("d", "D"),
            ("e", "E"),
        ],
        required=True,
        groups="ssi_employee_training.employee_training_viewer_group",
        help="Key of the correct option. Only users in the training "
        "viewer group can read it. Option E can only be chosen when "
        "option E has a text.",
    )

    @api.constrains("correct_answer", "option_e")
    def _check_correct_answer_option(self):
        """Reject a correct answer that points to a missing option.

        :raises ValidationError: If the correct answer is ``e`` while
            option E is empty.
        """
        for record in self.sudo():
            if not record._correct_answer_option_condition():
                error_message = (
                    _(
                        """
Context: Save employee training question
Database ID: %s
Problem: Correct answer is E but option E is empty
Solution: Fill in option E or choose another correct answer
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    def _correct_answer_option_condition(self):
        """Tell whether the correct answer points to an existing option.

        :return: ``False`` only if the correct answer is ``e`` and
            option E is empty.
        :rtype: bool
        """
        self.ensure_one()
        return not (self.correct_answer == "e" and not self.option_e)

    @api.model
    def _check_no_answer(self, trainings):
        """Check that no participant of the trainings has any answer.

        :param trainings: ``employee_training`` recordset to check.
        :raises UserError: If any answer exists for one of them.
        """
        criteria = [("participant_id.training_id", "in", trainings.ids)]
        if self.env["employee_training_answer"].sudo().search_count(criteria):
            error_message = (
                _(
                    """
Context: Change employee training question
Database ID: %s
Problem: Training already has answers
Solution: Questions can not be added, changed or removed after answers exist
"""
                )
                % (trainings.ids,)
            )
            raise UserError(error_message)

    @api.model_create_multi
    def create(self, vals_list):
        """Create questions, refusing it once the training has answers.

        Adding a question after answers exist would change the number
        of questions the pre-test and post-test scores are based on.
        """
        trainings = self.env["employee_training"].browse(
            [vals["training_id"] for vals in vals_list if vals.get("training_id")]
        )
        self._check_no_answer(trainings)
        return super().create(vals_list)

    def write(self, vals):
        """Update questions, refusing it once the training has answers."""
        self._check_no_answer(self.mapped("training_id"))
        return super().write(vals)

    def unlink(self):
        """Delete questions, refusing it once the training has answers."""
        self._check_no_answer(self.mapped("training_id"))
        return super().unlink()
