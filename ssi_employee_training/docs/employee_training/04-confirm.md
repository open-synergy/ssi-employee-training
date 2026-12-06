# Confirm Employee Training

> **Module:** `ssi_employee_training`\
> **Model:** `employee_training`\
> **Menu:** Human Resource > Career Management > Training > Trainings\
> **Actor:** user in group `Employee Training / User`\
> **State:** `draft` → `confirm`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**.
- **Config:** An active `policy.template` for `employee_training` (**Standard**) grants
  `confirm_ok` for state `draft` to the actor's group.
- **Config:** An active `approval.template` for `employee_training` (**Standard**)
  matches this record and has at least one approver level (group _Employee Training /
  Validator_).
- **Config:** An active `sequence.template` for `employee_training` (**Standard**)
  exists.
- **Access:** User is in group _Employee Training / User_ or the higher _Validator_
  group, which includes it.

## Flow

1. Open the **Human Resource > Career Management > Training > Trainings** menu.
2. Open the record to confirm.
3. Click the **Confirm** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **Waiting for Approval**.
- Approval records are created for each approver level of the matching approval
  template.
- The record is locked against edits while it is under approval.
