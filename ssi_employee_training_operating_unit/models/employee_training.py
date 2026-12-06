# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import models


# Adds the single operating unit field to the training document. The
# participants, questions and answers are detail records that follow
# the operating unit of their training, so nothing is propagated.
class EmployeeTraining(models.Model):  # pylint: disable=too-few-public-methods
    _name = "employee_training"
    _inherit = [
        "employee_training",
        "mixin.single_operating_unit",
    ]
