// Copyright 2026 OpenSynergy Indonesia
// Copyright 2026 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define("ssi_employee_training.employee_training_participant_tour", function (
    require
) {
    "use strict";

    var tour = require("web_tour.tour");

    // Builds the steps of one test-taking tour. Pre-Test and Post-Test IK have
    // the same Flow; only the button, the title suffix and the row marker (the
    // employee name of the participant row, unique per tour) differ.
    function takeTestSteps(employeeName, buttonName, buttonLabel, titleSuffix) {
        var steps = [
            // ── Flow 1 — Open the Human Resource > Career Management >
            // Training > My Tests menu. "Career Management" is an action-less
            // grouping menuitem rendered as the clickable dropdown toggle in the
            // navbar; "Training" is ALSO action-less, so "My Tests" is flattened
            // into the SAME dropdown -- there is no separate "Training" step.
            tour.stepUtils.showAppsMenuItem(),
            {
                content: "Open the Human Resource app",
                trigger: '.o_app[data-menu-xmlid="ssi_hr.menu_root_human_resource"]',
            },
            {
                content: "Open the Career Management menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_hr.hr_career_management_menu"]',
            },
            {
                content: "Open the My Tests menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_employee_training.employee_training_participant_menu"]',
            },
            {
                // Gate: wait for the TARGET action, not just "a list is shown".
                content: "My Tests list is displayed",
                trigger: ".o_control_panel .breadcrumb-item.active:contains(My Tests)",
                extra_trigger: ".o_list_view",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },

            // ── Flow 2 — Click the row of the training to take the test for.
            {
                content: "Open the participant row",
                trigger:
                    ".o_data_row:contains(" + employeeName + ") .o_data_cell:first",
                extra_trigger: ".o_list_view",
            },
            {
                content: "Participant form is open",
                trigger: ".o_form_view",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },

            // ── Flow 3 — Click the Take Pre-Test / Take Post-Test button in the
            // header. The test page opens, titled with the training name and
            // the test type.
            {
                content: "Click the " + buttonLabel + " button",
                trigger: ".o_statusbar_buttons button[name='" + buttonName + "']",
                extra_trigger: ".o_form_view",
            },
            {
                content: "Test page is displayed with the " + titleSuffix + " title",
                trigger: ".o_employee_training_title:contains(" + titleSuffix + ")",
                extra_trigger: ".o_employee_training_test_page",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },
        ];

        // ── Flow 4 — Choose one option for each question (all questions are on
        // one page). Each choice is saved automatically.
        for (var n = 1; n <= 4; n++) {
            steps.push({
                content: "Choose option A for question " + n,
                trigger:
                    ".o_employee_training_question:nth-child(" +
                    n +
                    ") .o_employee_training_option[value='a']",
                extra_trigger: ".o_employee_training_test_page",
            });
        }
        steps.push(
            {
                // The counter reaches 0 only after every choice is saved.
                content: "No question is left unanswered",
                trigger: ".o_employee_training_unanswered:contains(0)",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },

            // ── Flow 5 — Click the Submit button.
            {
                content: "Click Submit",
                trigger: ".o_employee_training_submit",
                extra_trigger: ".o_employee_training_unanswered:contains(0)",
            },

            // ── Flow 6 — In the confirmation dialog, click OK.
            {
                content: "Confirm the dialog",
                trigger: ".modal-footer .btn-primary",
                in_modal: true,
            },

            // ── Post-Condition — the page shows the result block in read-only
            // mode: options disabled and the Submit button gone. The score value
            // and the participant fields are unit test territory.
            {
                content: "Result block is displayed",
                trigger:
                    ".o_employee_training_test_page .o_employee_training_result .o_employee_training_score",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },
            {
                content: "Page is read-only and Submit is gone",
                trigger:
                    ".o_employee_training_test_page:not(:has(.o_employee_training_submit)):not(:has(.o_employee_training_option:not(:disabled)))",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            }
        );
        return steps;
    }

    // IK: docs/employee_training_participant/01-take-pre-test.md
    tour.register(
        "ssi_employee_training_employee_training_participant_take_pre_test",
        {
            test: true,
            url: "/web",
        },
        takeTestSteps(
            "TOUR ETP Pre Employee",
            "action_start_pre_test",
            "Take Pre-Test",
            "Pre-Test"
        )
    );

    // IK: docs/employee_training_participant/02-take-post-test.md
    tour.register(
        "ssi_employee_training_employee_training_participant_take_post_test",
        {
            test: true,
            url: "/web",
        },
        takeTestSteps(
            "TOUR ETP Post Employee",
            "action_start_post_test",
            "Take Post-Test",
            "Post-Test"
        )
    );
});
