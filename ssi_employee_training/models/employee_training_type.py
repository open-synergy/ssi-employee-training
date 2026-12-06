# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import models


class EmployeeTrainingType(models.Model):
    """Master data of employee training types.

    Classifies an employee training, for example development or
    coaching. It adds no field of its own to the standard master
    data.
    """

    _name = "employee_training_type"
    _description = "Employee Training Type"
    _inherit = [
        "mixin.master_data",
    ]
