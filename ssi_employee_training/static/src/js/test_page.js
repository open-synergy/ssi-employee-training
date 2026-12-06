// Copyright 2026 OpenSynergy Indonesia
// Copyright 2026 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define("ssi_employee_training.TestPage", function (require) {
    "use strict";

    const AbstractAction = require("web.AbstractAction");
    const core = require("web.core");
    const Dialog = require("web.Dialog");

    const _t = core._t;

    /**
     * Client action that shows all the questions of a pre-test or a
     * post-test on one page.
     *
     * The answer is saved on the server every time an option changes.
     * The test is submitted once, after a confirmation. A submitted test
     * is shown read only together with its score.
     */
    const TestPage = AbstractAction.extend({
        template: "ssi_employee_training.TestPage",
        events: {
            "change .o_employee_training_option": "_onChangeOption",
            "click .o_employee_training_submit": "_onClickSubmit",
        },

        /**
         * Read the participant and the test type from the action params.
         *
         * @override {web.AbstractAction}
         * @param {Widget} parent
         * @param {Object} action
         */
        init: function (parent, action) {
            this._super.apply(this, arguments);
            const params = (action && action.params) || {};
            this.participantId = params.participant_id;
            this.testType = params.test_type;
            this.data = {questions: [], answers: {}, submitted: false, score: 0};
        },

        /**
         * Load the test before the page is rendered.
         *
         * @override {web.AbstractAction}
         * @returns {Promise}
         */
        willStart: function () {
            return Promise.all([this._super.apply(this, arguments), this._loadData()]);
        },

        /**
         * Title shown on top of the page.
         *
         * @returns {String}
         */
        getTitle: function () {
            const label = this.testType === "post" ? _t("Post-Test") : _t("Pre-Test");
            return this.data.training + " - " + label;
        },

        /**
         * Number of questions that have no saved answer yet.
         *
         * @returns {Number}
         */
        getUnansweredCount: function () {
            return this.data.questions.filter(
                (question) => !this.data.answers[question.id]
            ).length;
        },

        /**
         * Fetch the questions and the saved answers from the server.
         *
         * @private
         * @returns {Promise}
         */
        _loadData: function () {
            return this._rpc({
                model: "employee_training_participant",
                method: "get_test_data",
                args: [[this.participantId], this.testType],
            }).then((data) => {
                this.data = data;
            });
        },

        /**
         * Save the option the participant just chose.
         *
         * @private
         * @param {Event} ev
         * @returns {Promise}
         */
        _onChangeOption: function (ev) {
            const input = ev.currentTarget;
            const questionId = parseInt(input.dataset.questionId, 10);
            return this._rpc({
                model: "employee_training_participant",
                method: "save_answer",
                args: [[this.participantId], this.testType, questionId, input.value],
            }).then(() => {
                this.data.answers[questionId] = input.value;
                this._refreshUnanswered();
            });
        },

        /**
         * Update the counter of unanswered questions.
         *
         * @private
         */
        _refreshUnanswered: function () {
            this.$(".o_employee_training_unanswered").text(this.getUnansweredCount());
        },

        /**
         * Ask for a confirmation, then submit the test.
         *
         * @private
         */
        _onClickSubmit: function () {
            const message = _t(
                "Submit the test? You can not change your answers after " +
                    "submitting. Unanswered questions count as wrong."
            );
            Dialog.confirm(this, message, {
                confirm_callback: () => this._submitTest(),
            });
        },

        /**
         * Submit the test, then show it read only with its score.
         *
         * @private
         * @returns {Promise}
         */
        _submitTest: function () {
            return this._rpc({
                model: "employee_training_participant",
                method: "submit_test",
                args: [[this.participantId], this.testType],
            })
                .then(() => this._loadData())
                .then(() => this.renderElement());
        },
    });

    core.action_registry.add("ssi_employee_training.test_page", TestPage);

    return TestPage;
});
