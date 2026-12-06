# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

{
    "name": "Employee Training",
    "version": "14.0.1.0.0",
    "category": "Human Resource",
    "summary": "Record employee trainings with pre-test and post-test",
    "author": "OpenSynergy Indonesia, PT. Simetri Sinergi Indonesia",
    "website": "https://simetri-sinergi.id",
    "license": "AGPL-3",
    "depends": [
        "ssi_hr",
        "ssi_master_data_mixin",
        "ssi_transaction_confirm_mixin",
        "ssi_transaction_open_mixin",
        "ssi_transaction_done_mixin",
        "ssi_transaction_cancel_mixin",
        "ssi_transaction_terminate_mixin",
        "ssi_transaction_date_duration_mixin",
        "web_tour",
    ],
    "data": [
        "security/ir_module_category/employee_training_module_category.xml",
        "security/res_groups/employee_training_type.xml",
        "security/res_groups/employee_training.xml",
        "security/ir_model_access/employee_training_type.xml",
        "security/ir_model_access/employee_training.xml",
        "security/ir_rule/employee_training.xml",
        "ir_sequence/employee_training.xml",
        "sequence_template/employee_training.xml",
        "approval_template/employee_training.xml",
        "policy_template/employee_training.xml",
        "data/employee_training_type_data.xml",
        "menu.xml",
        "views/employee_training_type_views.xml",
        "views/employee_training_views.xml",
        "views/employee_training_participant_views.xml",
        "views/assets.xml",
    ],
    "qweb": [
        "static/src/xml/test_page.xml",
    ],
    "demo": [],
    "application": False,
    "installable": True,
    "auto_install": False,
}
