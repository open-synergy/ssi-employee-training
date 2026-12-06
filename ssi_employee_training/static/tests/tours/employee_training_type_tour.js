// Copyright 2026 OpenSynergy Indonesia
// Copyright 2026 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define("ssi_employee_training.employee_training_type_tour", function (require) {
    "use strict";

    var tour = require("web_tour.tour");

    // IK: docs/employee_training_type/01-create.md
    tour.register(
        "ssi_employee_training_employee_training_type_create",
        {
            test: true,
            url: "/web",
        },
        [
            // ── Flow 1 — Open the Human Resource > Configuration > Career >
            // Training > Training Types menu. "Configuration" is a level-2
            // section menu (with children), so 14.0 renders it as a clickable
            // dropdown toggle with data-menu-xmlid. "Career" and "Training" are
            // action-less grouping menuitems, so their children are flattened
            // into the SAME "Configuration" dropdown: there is no separate step
            // for them.
            tour.stepUtils.showAppsMenuItem(),
            {
                content: "Open the Human Resource app",
                trigger: '.o_app[data-menu-xmlid="ssi_hr.menu_root_human_resource"]',
            },
            {
                content: "Open the Configuration menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_hr.menu_human_resource_configuration"]',
            },
            {
                content: "Open the Training Types menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_employee_training.employee_training_type_menu"]',
            },
            {
                // Gate: wait for the TARGET action, not just "a list is shown".
                content: "Employee Training Types list is displayed",
                trigger:
                    ".o_control_panel .breadcrumb-item.active:contains(Employee Training Types)",
                extra_trigger: ".o_list_view",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },

            // ── Flow 2 — Click the Create button.
            {
                content: "Click Create",
                trigger: ".o_list_button_add",
                extra_trigger: ".o_list_view",
            },
            {
                content: "Form is open in edit mode",
                trigger: ".o_form_view.o_form_editable",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },

            // ── Flow 3 — Fill in the required fields: Name, Code. Code is left
            // as "/" so Flow 5 (Generate Code) has an effect. Active stays
            // enabled (default).
            {
                content: "Fill in the Name",
                trigger: ".o_field_widget[name='name']",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text TOUR Training Type Create",
            },
            {
                content: "Fill in the Code",
                trigger: ".o_field_widget[name='code']",
                run: "text /",
            },

            // ── Flow 4 — Open the Note tab and fill in Note (optional).
            {
                content: "Open the Note tab",
                trigger: ".o_notebook .nav-link:contains(Note)",
            },
            {
                content: "Fill in the Note",
                trigger: ".o_field_widget[name='note']",
                extra_trigger: ".o_notebook .nav-link.active:contains(Note)",
                run: "text Tour training type note",
            },

            // ── Flow 5 — Click Generate Code in the header to assign a code
            // from the active sequence.template (Code is still "/").
            {
                content: "Click Generate Code",
                trigger: ".o_statusbar_buttons button[name='action_generate_code']",
                extra_trigger: ".o_form_view.o_form_editable",
            },
            {
                // Generate Code saves the record first, so the breadcrumb leaves
                // "New" only once the button action really ran.
                content: "Record is saved by Generate Code",
                trigger: ".o_control_panel .breadcrumb-item.active:not(:contains(New))",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },

            // ── Flow 6 — Click Save.
            {
                content: "Save the record",
                trigger: ".o_form_button_save",
            },

            // ── Post-Condition — a new training type record is created and
            // active (no Archived ribbon).
            {
                content: "Record is saved",
                trigger:
                    ".o_control_panel .breadcrumb-item.active:contains(TOUR Training Type Create)",
                extra_trigger: ".o_form_view.o_form_readonly",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },
            {
                content: "Record is active (no Archived ribbon)",
                trigger: ".o_form_view:not(:has(.ribbon:visible:contains(Archived)))",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },
        ]
    );
});
