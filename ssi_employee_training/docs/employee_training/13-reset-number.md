# Reset Document Number — Employee Training

> **Module:** `ssi_employee_training`\
> **Model:** `employee_training`\
> **Menu:** Human Resource > Career Management > Training > Trainings\
> **Actor:** user in group `Employee Training / Validator`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**.
- **Config:** An active `policy.template` for `employee_training` (**Standard**) grants
  `manual_number_ok` for state `draft` to the actor's group.
- **Config:** An active `sequence.template` for `employee_training` (**Standard**)
  exists.
- **Access:** User is in group _Employee Training / Validator_.

## Flow

1. Open the **Human Resource > Career Management > Training > Trainings** menu.
2. Open the record whose document number will be reset.
3. Click the **Reset Document Number** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Document number returns to **/**.
- The record will receive an automatic number (prefix `ETR/`) when it becomes **On
  Progress**, according to the sequence template configuration.
