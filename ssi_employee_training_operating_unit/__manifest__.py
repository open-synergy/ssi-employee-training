# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
# pylint: disable=locally-disabled, manifest-required-author
{
    "name": "Employee Training + Operating Unit",
    "version": "14.0.1.0.3",
    "category": "Human Resource",
    "summary": "Record employee trainings per operating unit",
    "website": "https://simetri-sinergi.id",
    "author": "OpenSynergy Indonesia, PT. Simetri Sinergi Indonesia",
    "license": "AGPL-3",
    "installable": True,
    "depends": [
        "ssi_employee_training",
        "ssi_operating_unit_mixin",
        "web_tour",
    ],
    "data": [
        "security/res_group/employee_training.xml",
        "security/ir_rule/employee_training.xml",
        "views/employee_training_views.xml",
        "views/assets.xml",
    ],
}
