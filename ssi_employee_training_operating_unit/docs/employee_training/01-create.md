# Create Employee Training

> **Module:** `ssi_employee_training_operating_unit`\
> **Extends:** `ssi_employee_training` — model `employee_training`, aksi `01-create`

## Additional Fields

When this module is installed, the create form gains one optional field, visible only
for users in the `operating_unit.group_multi_operating_unit` group:

- **Operating Unit**: The operating unit that owns this training. Optional — not
  required to Save. Users in the group _Employee Training / Operating Unit_ only see the
  trainings of their own operating units, together with the participants, questions and
  answers of those trainings.
