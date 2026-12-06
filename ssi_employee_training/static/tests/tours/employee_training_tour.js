// Copyright 2026 OpenSynergy Indonesia
// Copyright 2026 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define("ssi_employee_training.employee_training_tour", function (require) {
    "use strict";

    var tour = require("web_tour.tour");

    // Shared navigation block reused by every tour below -- corresponds to
    // Flow 1 of every employee_training IK: "Open the Human Resource >
    // Career Management > Training > Trainings menu." "Career Management"
    // (ssi_hr/menu.xml hr_career_management_menu) and "Training" (this
    // module's menu_employee_training_root) are both action-less grouping
    // menuitems, so "Trainings" is flattened into the "Career Management"
    // dropdown of the app navbar; there is no separate "click Training"
    // step.
    function openTrainingList() {
        return [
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
                content: "Open the Trainings menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_employee_training.employee_training_menu"]',
            },
            {
                content: "Employee Trainings list is displayed",
                trigger:
                    ".o_control_panel .breadcrumb-item.active:contains(Employee Trainings)",
                extra_trigger: ".o_list_view",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },
        ];
    }

    // Selects an option from an open many2one autocomplete dropdown.
    function pickMany2one(fieldName, label) {
        return [
            {
                content: "Select the " + fieldName + " field value",
                trigger: ".o_field_many2one[name='" + fieldName + "'] input",
                run: "text " + label,
            },
            {
                content: "Pick " + label + " from the dropdown",
                trigger: ".ui-autocomplete .ui-menu-item a:contains(" + label + ")",
                in_modal: false,
            },
        ];
    }

    // Opens the record identified by the unique organizer name shown on the
    // list row (used as Pre-Condition test data marker).
    function openRecordByOrganizer(organizerName) {
        return [
            {
                content: "Open the record",
                trigger:
                    ".o_data_row:contains(" + organizerName + ") .o_data_cell:first",
                extra_trigger: ".o_list_view",
            },
            {
                content: "Form is open",
                trigger: ".o_form_view",
                run: function () {
                    // Assertion only.
                },
            },
        ];
    }

    // Assertion that the statusbar highlights the given state.
    function assertState(state, label) {
        return {
            content: "Status is " + label,
            trigger:
                ".o_statusbar_status .o_arrow_button[data-value='" +
                state +
                "'].btn-primary",
            run: function () {
                // Assertion only.
            },
        };
    }

    // Click OK on the confirmation dialog.
    function confirmDialog() {
        return {
            content: "Confirm the dialog",
            trigger: ".modal-footer button.btn-primary",
            in_modal: true,
        };
    }

    // IK: docs/employee_training/01-create.md
    tour.register(
        "ssi_employee_training_employee_training_create",
        {
            test: true,
            url: "/web",
        },
        [].concat(
            // Flow 1 -- Open the Trainings menu.
            openTrainingList(),
            [
                // Flow 2 -- Click the New button.
                {
                    content: "Click New",
                    trigger: ".o_list_button_add",
                    extra_trigger: ".o_list_view",
                },
                {
                    content: "Form is open in edit mode",
                    trigger: ".o_form_view.o_form_editable",
                    run: function () {
                        // Assertion only.
                    },
                },
            ],
            // Flow 3 -- Fill in the required fields: Type, Organizer,
            // Date Start, Date End. Responsible is filled automatically.
            pickMany2one("type_id", "TOUR ETR Type"),
            pickMany2one("organizer_id", "TOUR ETR Create Organizer"),
            [
                {
                    content: "Fill in the Date Start",
                    trigger: ".o_field_widget[name='date_start'] input",
                    extra_trigger: ".o_form_view.o_form_editable",
                    run: "text 01/15/2026",
                },
                {
                    content: "Fill in the Date End",
                    trigger: ".o_field_widget[name='date_end'] input",
                    run: "text 01/31/2026",
                },

                // Flow 4-8 -- optional fields, Participants, Questions,
                // Material and Note tabs are left empty (every one of them
                // is optional in the IK).

                // Flow 9 -- Click Save.
                {
                    content: "Save the record",
                    trigger: ".o_form_button_save",
                },

                // Post-Condition -- a new record is created in Draft
                // status.
                {
                    content: "Record is saved",
                    trigger: ".o_form_view.o_form_readonly",
                    run: function () {
                        // Assertion only.
                    },
                },
                assertState("draft", "Draft"),
            ]
        )
    );

    // IK: docs/employee_training/04-confirm.md
    tour.register(
        "ssi_employee_training_employee_training_confirm",
        {
            test: true,
            url: "/web",
        },
        [].concat(
            // Flow 1 -- Open the Trainings menu.
            openTrainingList(),
            // Flow 2 -- Open the record to confirm.
            openRecordByOrganizer("TOUR ETR Confirm Organizer"),
            [
                // Flow 3 -- Click the Confirm button.
                {
                    content: "Click the Confirm button",
                    trigger: ".o_statusbar_buttons button[name='action_confirm']",
                    extra_trigger: ".o_form_view",
                },

                // Flow 4 -- Click OK on the confirmation dialog.
                confirmDialog(),

                // Post-Condition -- status changes to Waiting for Approval.
                assertState("confirm", "Waiting for Approval"),
            ]
        )
    );

    // IK: docs/employee_training/05-approve.md
    tour.register(
        "ssi_employee_training_employee_training_approve",
        {
            test: true,
            url: "/web",
        },
        [].concat(
            // Flow 1 -- Open the Trainings menu.
            openTrainingList(),
            // Flow 2 -- Open the record to approve.
            openRecordByOrganizer("TOUR ETR Approve Organizer"),
            [
                // Flow 3 -- Click the Approve button.
                {
                    content: "Click the Approve button",
                    trigger:
                        ".o_statusbar_buttons button[name='action_approve_approval']",
                    extra_trigger: ".o_form_view",
                },

                // Flow 4 -- Click OK on the confirmation dialog.
                confirmDialog(),

                // Post-Condition -- the approval is fulfilled and status
                // automatically changes to On Progress.
                assertState("open", "On Progress"),
            ]
        )
    );

    // IK: docs/employee_training/09-finish.md
    tour.register(
        "ssi_employee_training_employee_training_finish",
        {
            test: true,
            url: "/web",
        },
        [].concat(
            // Flow 1 -- Open the Trainings menu.
            openTrainingList(),
            // Flow 2 -- Open the record to finish.
            openRecordByOrganizer("TOUR ETR Finish Organizer"),
            [
                // Flow 3 -- Click the Done button.
                {
                    content: "Click the Done button",
                    trigger: ".o_statusbar_buttons button[name='action_done']",
                    extra_trigger: ".o_form_view",
                },

                // Flow 4 -- Click OK on the confirmation dialog.
                confirmDialog(),

                // Post-Condition -- status changes to Done.
                assertState("done", "Done"),
            ]
        )
    );

    // IK: docs/employee_training/10-cancel.md
    tour.register(
        "ssi_employee_training_employee_training_cancel",
        {
            test: true,
            url: "/web",
        },
        [].concat(
            // Flow 1 -- Open the Trainings menu.
            openTrainingList(),
            // Flow 2 -- Open the record to cancel.
            openRecordByOrganizer("TOUR ETR Cancel Organizer"),
            [
                // Flow 3 -- Click the Cancel button (opens the reason
                // wizard; the rendered button name is a numeric action id,
                // so match by label instead of button[name=...]).
                {
                    content: "Click the Cancel button",
                    trigger: ".o_statusbar_buttons button:enabled:contains('Cancel')",
                    extra_trigger: ".o_form_view",
                },
                {
                    // 14.0: no `.modal` prefix -- the trigger is searched
                    // inside the modal already.
                    content: "Wizard is open",
                    trigger: ".o_form_view",
                    run: function () {
                        // Assertion only.
                    },
                },

                // Flow 4 -- In the wizard, select the Reason (radio widget).
                {
                    content: "Select the cancellation reason",
                    trigger:
                        ".o_field_widget[name='cancel_reason_id'] " +
                        ".o_radio_item:contains(TOUR ETR Cancel Reason) input",
                    run: "click",
                },

                // Flow 5 -- Click Confirm.
                {
                    content: "Confirm the wizard",
                    trigger: ".modal-footer button[name='action_confirm']",
                },

                // Flow 6 -- Click OK on the "Are you sure?" dialog stacked
                // on top of the wizard.
                confirmDialog(),

                // Post-Condition -- status changes to Cancelled.
                assertState("cancel", "Cancelled"),
            ]
        )
    );
});
