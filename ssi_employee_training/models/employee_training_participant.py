# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import AccessError, UserError, ValidationError

TEST_TYPES = ("pre", "post")
ANSWER_KEYS = ("a", "b", "c", "d", "e")


class EmployeeTrainingParticipant(models.Model):
    """Employee that attends an employee training.

    Holds the pre-test and post-test result of the employee and the
    certificate. The employee takes the tests through the methods of
    this model, which check that the current user is the employee.
    """

    _name = "employee_training_participant"
    _description = "Employee Training Participant"

    training_id = fields.Many2one(
        comodel_name="employee_training",
        string="Training",
        required=True,
        ondelete="cascade",
        help="Training that the employee attends.",
    )
    employee_id = fields.Many2one(
        comodel_name="hr.employee",
        string="Employee",
        required=True,
        ondelete="restrict",
        help="Employee that attends the training.",
    )
    user_id = fields.Many2one(
        comodel_name="res.users",
        string="User",
        related="employee_id.user_id",
        store=True,
        help="User of the employee. It decides who can take the tests.",
    )
    pre_test_open = fields.Boolean(
        string="Pre-Test Open",
        related="training_id.pre_test_open",
        store=False,
        help="Checked while the training pre-test accepts answers.",
    )
    post_test_open = fields.Boolean(
        string="Post-Test Open",
        related="training_id.post_test_open",
        store=False,
        help="Checked while the training post-test accepts answers.",
    )
    pre_test_score = fields.Float(
        string="Pre-Test Score",
        digits=(16, 2),
        default=0.0,
        readonly=True,
        copy=False,
        help="Score of the pre-test, from 0 to 5. It stays 0 until the "
        "pre-test is submitted.",
    )
    post_test_score = fields.Float(
        string="Post-Test Score",
        digits=(16, 2),
        default=0.0,
        readonly=True,
        copy=False,
        help="Score of the post-test, from 0 to 5. It stays 0 until the "
        "post-test is submitted.",
    )
    pre_test_start_time = fields.Datetime(
        string="Pre-Test Start Time",
        readonly=True,
        copy=False,
        help="Time the participant first opened the pre-test.",
    )
    post_test_start_time = fields.Datetime(
        string="Post-Test Start Time",
        readonly=True,
        copy=False,
        help="Time the participant first opened the post-test.",
    )
    pre_test_end_time = fields.Datetime(
        string="Pre-Test End Time",
        readonly=True,
        copy=False,
        help="Time the participant submitted the pre-test.",
    )
    post_test_end_time = fields.Datetime(
        string="Post-Test End Time",
        readonly=True,
        copy=False,
        help="Time the participant submitted the post-test.",
    )
    pre_test_submitted = fields.Boolean(
        string="Pre-Test Submitted",
        default=False,
        readonly=True,
        copy=False,
        help="Checked once the participant submitted the pre-test.",
    )
    post_test_submitted = fields.Boolean(
        string="Post-Test Submitted",
        default=False,
        readonly=True,
        copy=False,
        help="Checked once the participant submitted the post-test.",
    )
    certificate = fields.Binary(
        string="Certificate",
        attachment=True,
        copy=False,
        help="Certificate file given to the participant.",
    )
    certificate_name = fields.Char(
        string="Certificate File Name",
        copy=False,
        help="File name of the certificate.",
    )
    answer_ids = fields.One2many(
        comodel_name="employee_training_answer",
        inverse_name="participant_id",
        string="Answers",
        readonly=True,
        help="Answers of the participant to the pre-test and post-test.",
    )

    @api.constrains("training_id", "employee_id")
    def _check_duplicate_employee(self):
        """Reject an employee that attends the same training twice.

        :raises ValidationError: If another participant of the same
            training has the same employee.
        """
        for record in self:
            if not record._duplicate_employee_condition():
                error_message = (
                    _(
                        """
Context: Save employee training participant
Database ID: %s
Problem: Employee already attends this training
Solution: Remove the duplicate participant
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    def _duplicate_employee_condition(self):
        """Tell whether the employee is unique within the training.

        :return: ``True`` if no other participant of the training has
            the same employee.
        :rtype: bool
        """
        self.ensure_one()
        criteria = [
            ("training_id", "=", self.training_id.id),
            ("employee_id", "=", self.employee_id.id),
            ("id", "!=", self.id),
        ]
        return not self.sudo().search_count(criteria)

    def _check_test_type(self, test_type):
        """Check that the test type is ``pre`` or ``post``.

        :param test_type: Value to check.
        :raises UserError: If the value is neither ``pre`` nor ``post``.
        """
        self.ensure_one()
        if test_type not in TEST_TYPES:
            error_message = (
                _(
                    """
Context: Take employee training test
Database ID: %s
Problem: Test type is unknown
Solution: Use pre or post as the test type
"""
                )
                % (self.id,)
            )
            raise UserError(error_message)

    def _check_owner(self):
        """Check that the current user is the user of the participant.

        :raises AccessError: If the current user is not the participant.
        """
        self.ensure_one()
        if not self.user_id or self.user_id != self.env.user:
            error_message = (
                _(
                    """
Context: Take employee training test
Database ID: %s
Problem: Only the participant can take the test
Solution: Log in as the user of the participant employee
"""
                )
                % (self.id,)
            )
            raise AccessError(error_message)

    def _check_test_open(self, test_type):
        """Check that the test is open and not submitted yet.

        :param test_type: ``pre`` or ``post``.
        :raises UserError: If the test is closed or already submitted.
        """
        self.ensure_one()
        training = self.sudo().training_id
        if not training["%s_test_open" % test_type]:
            error_message = (
                _(
                    """
Context: Take employee training test
Database ID: %s
Problem: Test is closed
Solution: Ask the training administrator to open the test
"""
                )
                % (self.id,)
            )
            raise UserError(error_message)
        if self.sudo()["%s_test_submitted" % test_type]:
            error_message = (
                _(
                    """
Context: Take employee training test
Database ID: %s
Problem: Test is already submitted
Solution: A test can only be submitted once
"""
                )
                % (self.id,)
            )
            raise UserError(error_message)

    def _check_test_ready(self, test_type):
        """Run all checks before the participant works on a test.

        :param test_type: ``pre`` or ``post``.
        """
        self.ensure_one()
        self._check_test_type(test_type)
        self._check_owner()
        self._check_test_open(test_type)

    def _prepare_start_test_action(self, test_type):
        """Build the client action that shows the test page.

        :param test_type: ``pre`` or ``post``.
        :return: ``ir.actions.client`` values with the test page tag.
        :rtype: dict
        """
        self.ensure_one()
        return {
            "type": "ir.actions.client",
            "tag": "ssi_employee_training.test_page",
            "name": _("Pre-Test") if test_type == "pre" else _("Post-Test"),
            "params": {
                "participant_id": self.id,
                "test_type": test_type,
            },
        }

    def action_start_pre_test(self):
        """Open the test page of the pre-test.

        :return: Client action that shows the test page.
        :rtype: dict
        :raises AccessError: If the current user is not the participant.
        :raises UserError: If the test is closed or already submitted.
        """
        self.ensure_one()
        self._check_test_ready("pre")
        return self._prepare_start_test_action("pre")

    def action_start_post_test(self):
        """Open the test page of the post-test.

        :return: Client action that shows the test page.
        :rtype: dict
        :raises AccessError: If the current user is not the participant.
        :raises UserError: If the test is closed or already submitted.
        """
        self.ensure_one()
        self._check_test_ready("post")
        return self._prepare_start_test_action("post")

    def _prepare_test_question(self, question):
        """Build the data of one question for the test page.

        The correct answer is never part of the data.

        :param question: ``employee_training_question`` record.
        :return: Question id, text and the available options.
        :rtype: dict
        """
        self.ensure_one()
        options = [
            {"key": key, "text": question["option_%s" % key]}
            for key in ANSWER_KEYS
            if question["option_%s" % key]
        ]
        return {
            "id": question.id,
            "sequence": question.sequence,
            "question": question.question,
            "options": options,
        }

    def get_test_data(self, test_type):
        """Return the questions and saved answers of a test.

        Called by the test page. The first call on an open test stores
        the start time. Once the test is submitted the data is returned
        read only and the start time is left alone. The correct answers
        are never returned.

        :param test_type: ``pre`` or ``post``.
        :return: Dict with ``participant_id``, ``training``,
            ``test_type``, ``submitted``, ``score``, ``questions``
            ordered by sequence and ``answers`` mapping question id to
            the saved answer.
        :rtype: dict
        :raises AccessError: If the current user is not the participant.
        :raises UserError: If the test is closed and not submitted.
        """
        self.ensure_one()
        self._check_test_type(test_type)
        self._check_owner()
        record = self.sudo()
        submitted = record["%s_test_submitted" % test_type]
        if not submitted:
            self._check_test_open(test_type)
            start_field = "%s_test_start_time" % test_type
            if not record[start_field]:
                record.write({start_field: fields.Datetime.now()})
        answers = {
            answer.question_id.id: answer.answer
            for answer in record.answer_ids
            if answer.test_type == test_type
        }
        questions = [
            record._prepare_test_question(question)
            for question in record.training_id.question_ids
        ]
        return {
            "participant_id": record.id,
            "training": record.training_id.display_name,
            "test_type": test_type,
            "submitted": submitted,
            "score": record["%s_test_score" % test_type] if submitted else 0.0,
            "questions": questions,
            "answers": answers,
        }

    def save_answer(self, test_type, question_id, answer):
        """Save the answer of one question, replacing the previous one.

        :param test_type: ``pre`` or ``post``.
        :param question_id: Id of the question of the same training.
        :param answer: Chosen option key, from ``a`` to ``e``.
        :return: ``True``.
        :raises AccessError: If the current user is not the participant.
        :raises UserError: If the test is closed or submitted, the
            question belongs to another training or the option does
            not exist.
        """
        self.ensure_one()
        self._check_test_ready(test_type)
        question = self.env["employee_training_question"].sudo().browse(question_id)
        record = self.sudo()
        if (
            not question.exists()
            or question.training_id != record.training_id
            or answer not in ANSWER_KEYS
            or not question["option_%s" % answer]
        ):
            error_message = (
                _(
                    """
Context: Save employee training answer
Database ID: %s
Problem: Question or option is not valid for this training
Solution: Choose one of the options shown on the test page
"""
                )
                % (self.id,)
            )
            raise UserError(error_message)
        criteria = [
            ("participant_id", "=", record.id),
            ("question_id", "=", question.id),
            ("test_type", "=", test_type),
        ]
        obj_answer = self.env["employee_training_answer"].sudo()
        saved = obj_answer.search(criteria, limit=1)
        if saved:
            saved.write({"answer": answer})
        else:
            obj_answer.create(
                {
                    "participant_id": record.id,
                    "question_id": question.id,
                    "test_type": test_type,
                    "answer": answer,
                }
            )
        return True

    def _compute_test_score(self, test_type):
        """Compute the score of a test from the saved answers.

        Each question is worth ``5.0 / n`` points, where ``n`` is the
        number of questions of the training. A question without an
        answer is wrong. A score that is not above zero becomes 1.

        :param test_type: ``pre`` or ``post``.
        :return: The score, before the rounding done by the field.
        :rtype: float
        """
        self.ensure_one()
        total = len(self.training_id.question_ids)
        if not total:
            return 0.0
        correct = len(
            self.answer_ids.filtered(
                lambda r: r.test_type == test_type and r.is_correct
            )
        )
        score = correct * (5.0 / total)
        if score <= 0.0:
            score = 1.0
        return score

    def submit_test(self, test_type):
        """Submit a test, once, and store its score and end time.

        :param test_type: ``pre`` or ``post``.
        :return: ``True``.
        :raises AccessError: If the current user is not the participant.
        :raises UserError: If the test is closed or already submitted.
        """
        self.ensure_one()
        self._check_test_ready(test_type)
        record = self.sudo()
        record.write(
            {
                "%s_test_score" % test_type: record._compute_test_score(test_type),
                "%s_test_end_time" % test_type: fields.Datetime.now(),
                "%s_test_submitted" % test_type: True,
            }
        )
        return True
