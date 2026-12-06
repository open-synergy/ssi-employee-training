# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import UserError, ValidationError

from odoo.addons.ssi_decorator import ssi_decorator


class EmployeeTraining(models.Model):
    """Transaction that records a training attended by employees.

    A training has a type, an organizer, a period, participants and a
    bank of multiple choice questions. Once the training is open, the
    pre-test and the post-test can be opened and closed. Participants
    take the tests by themselves through the test page.
    """

    _name = "employee_training"
    _description = "Employee Training"
    _inherit = [
        "mixin.transaction_terminate",
        "mixin.transaction_cancel",
        "mixin.transaction_done",
        "mixin.transaction_open",
        "mixin.transaction_confirm",
        "mixin.transaction_date_duration",
    ]

    # mixin.multiple_approval attributes
    _approval_from_state = "draft"
    _approval_to_state = "open"
    _approval_state = "confirm"
    _after_approved_method = "action_open"

    # Attributes related to add element on view automatically
    _automatically_insert_view_element = True
    _automatically_insert_open_button = False
    _automatically_insert_open_policy_fields = False

    # Attributes related to add element on form view automatically
    _statusbar_visible_label = "draft,confirm,open,done"
    _policy_field_order = [
        "confirm_ok",
        "open_ok",
        "approve_ok",
        "reject_ok",
        "restart_approval_ok",
        "done_ok",
        "cancel_ok",
        "terminate_ok",
        "restart_ok",
        "manual_number_ok",
    ]
    _header_button_order = [
        "action_confirm",
        "action_approve_approval",
        "action_reject_approval",
        "action_open_pre_test",
        "action_close_pre_test",
        "action_open_post_test",
        "action_close_post_test",
        "action_done",
        "%(ssi_transaction_cancel_mixin.base_select_cancel_reason_action)d",
        "%(ssi_transaction_terminate_mixin.base_select_terminate_reason_action)d",
        "action_restart",
        "action_recompute_all_fields",
    ]

    # Attributes related to add element on search view automatically
    _state_filter_order = [
        "dom_draft",
        "dom_confirm",
        "dom_open",
        "dom_done",
        "dom_cancel",
        "dom_terminate",
        "dom_reject",
    ]

    # Sequence attribute
    _create_sequence_state = "open"

    @ssi_decorator.insert_on_form_view()
    def _insert_form_element(self, view_arch):
        if self._automatically_insert_view_element:
            view_arch = self._reconfigure_statusbar_visible(view_arch)
        return view_arch

    @api.model
    def _get_policy_field(self):
        res = super()._get_policy_field()
        policy_field = [
            "confirm_ok",
            "approve_ok",
            "reject_ok",
            "open_ok",
            "done_ok",
            "cancel_ok",
            "terminate_ok",
            "restart_ok",
            "manual_number_ok",
            "restart_approval_ok",
        ]
        res += policy_field
        return res

    type_id = fields.Many2one(
        comodel_name="employee_training_type",
        string="Type",
        required=True,
        readonly=True,
        states={"draft": [("readonly", False)]},
        ondelete="restrict",
        help="Type of the training, for example development or coaching.",
    )
    organizer_id = fields.Many2one(
        comodel_name="res.partner",
        string="Organizer",
        required=True,
        readonly=True,
        states={"draft": [("readonly", False)]},
        ondelete="restrict",
        help="Partner that organizes the training.",
    )
    date_valid_until = fields.Date(
        string="Valid Until",
        required=False,
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Last date the training result stays valid. Leave empty when "
        "the training result never expires. It can not be earlier than "
        "the end date.",
    )
    material = fields.Binary(
        string="Material",
        attachment=True,
        readonly=True,
        states={"draft": [("readonly", False)], "open": [("readonly", False)]},
        help="Training material file shared with the participants.",
    )
    material_name = fields.Char(
        string="Material File Name",
        readonly=True,
        states={"draft": [("readonly", False)], "open": [("readonly", False)]},
        help="File name of the training material.",
    )
    material_url = fields.Char(
        string="Material URL",
        readonly=True,
        states={"draft": [("readonly", False)], "open": [("readonly", False)]},
        help="Web address of the training material, when it is hosted "
        "somewhere else.",
    )
    participant_ids = fields.One2many(
        comodel_name="employee_training_participant",
        inverse_name="training_id",
        string="Participants",
        readonly=True,
        states={"draft": [("readonly", False)], "open": [("readonly", False)]},
        help="Employees that attend the training.",
    )
    question_ids = fields.One2many(
        comodel_name="employee_training_question",
        inverse_name="training_id",
        string="Questions",
        readonly=True,
        states={"draft": [("readonly", False)], "open": [("readonly", False)]},
        help="Multiple choice questions shared by the pre-test and the "
        "post-test. Questions can not be changed once any answer exists.",
    )
    pre_test_open = fields.Boolean(
        string="Pre-Test Open",
        default=False,
        readonly=True,
        copy=False,
        help="Checked while participants are allowed to take the pre-test. "
        "It can only be checked while the training is open and has "
        "questions.",
    )
    post_test_open = fields.Boolean(
        string="Post-Test Open",
        default=False,
        readonly=True,
        copy=False,
        help="Checked while participants are allowed to take the post-test. "
        "It can only be checked while the training is open and has "
        "questions.",
    )
    participant_count = fields.Integer(
        string="Participants Count",
        compute="_compute_participant_count",
        store=False,
        help="Number of participants of the training.",
    )
    question_count = fields.Integer(
        string="Questions Count",
        compute="_compute_question_count",
        store=False,
        help="Number of questions of the training.",
    )

    @api.depends("participant_ids")
    def _compute_participant_count(self):
        """Count the participants of each training."""
        for record in self:
            record.participant_count = len(record.participant_ids)

    @api.depends("question_ids")
    def _compute_question_count(self):
        """Count the questions of each training."""
        for record in self:
            record.question_count = len(record.question_ids)

    @api.constrains("date_valid_until", "date_end")
    def _check_date_valid_until(self):
        """Reject a valid until date earlier than the end date.

        :raises ValidationError: If ``date_valid_until`` is set and is
            earlier than ``date_end``.
        """
        for record in self:
            if not record._date_valid_until_condition():
                error_message = (
                    _(
                        """
Context: Save employee training
Database ID: %s
Problem: Valid until date is earlier than the end date
Solution: Set valid until date on or after the end date, or empty it
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    def _date_valid_until_condition(self):
        """Tell whether the valid until date is acceptable.

        :return: ``True`` if the valid until date is empty or is not
            earlier than the end date.
        :rtype: bool
        """
        self.ensure_one()
        if not self.date_valid_until or not self.date_end:
            return True
        return self.date_valid_until >= self.date_end

    @api.constrains("pre_test_open", "post_test_open")
    def _check_test_open(self):
        """Reject an open test on a training that can not run a test.

        :raises ValidationError: If a test is open while the training
            is not open or has no question.
        """
        for record in self:
            if not record._test_open_condition():
                error_message = (
                    _(
                        """
Context: Open employee training test
Database ID: %s
Problem: Test can only be open while training is open and has questions
Solution: Open the training and add questions before opening a test
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    def _test_open_condition(self):
        """Tell whether the open test flags are consistent.

        :return: ``True`` if no test is open, or if the training is in
            open state and has at least one question.
        :rtype: bool
        """
        self.ensure_one()
        if not (self.pre_test_open or self.post_test_open):
            return True
        return self.state == "open" and bool(self.question_ids)

    def _check_can_open_test(self):
        """Check that a test of the training may be opened.

        :raises UserError: If the training is not in open state or has
            no question.
        """
        self.ensure_one()
        if self.state != "open":
            error_message = (
                _(
                    """
Context: Open employee training test
Database ID: %s
Problem: Training is not in open state
Solution: Open the training before opening a test
"""
                )
                % (self.id,)
            )
            raise UserError(error_message)
        if not self.question_ids:
            error_message = (
                _(
                    """
Context: Open employee training test
Database ID: %s
Problem: Training has no question
Solution: Add questions to the training before opening a test
"""
                )
                % (self.id,)
            )
            raise UserError(error_message)

    def _set_test_open(self, field_name, value):
        """Open or close one test of the training.

        Opening a test is checked first. Closing a test needs no check.

        :param field_name: ``pre_test_open`` or ``post_test_open``.
        :param value: ``True`` to open the test, ``False`` to close it.
        """
        self.ensure_one()
        if value:
            self._check_can_open_test()
        self.write({field_name: value})

    def action_open_pre_test(self):
        """Open the pre-test so participants can take it.

        The method does not use ``sudo()``, so only users allowed to
        write the training can run it.

        :raises UserError: If the training is not open or has no
            question.
        """
        for record in self:
            record._set_test_open("pre_test_open", True)

    def action_close_pre_test(self):
        """Close the pre-test so participants can not answer it anymore."""
        for record in self:
            record._set_test_open("pre_test_open", False)

    def action_open_post_test(self):
        """Open the post-test so participants can take it.

        The method does not use ``sudo()``, so only users allowed to
        write the training can run it.

        :raises UserError: If the training is not open or has no
            question.
        """
        for record in self:
            record._set_test_open("post_test_open", True)

    def action_close_post_test(self):
        """Close the post-test so participants can not answer it anymore."""
        for record in self:
            record._set_test_open("post_test_open", False)

    @ssi_decorator.post_done_action()
    @ssi_decorator.post_cancel_action()
    @ssi_decorator.post_terminate_action()
    def _01_close_all_tests(self):
        """Close both tests after the training is done, cancelled or ended.

        Run by the post done, post cancel and post terminate hooks.
        """
        self.ensure_one()
        self.write({"pre_test_open": False, "post_test_open": False})
