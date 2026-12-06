# Reject Employee Training

> **Module:** `ssi_employee_training`\
> **Model:** `employee_training`\
> **Menu:** Human Resource > Career Management > Training > Trainings\
> **Actor:** user registered as an approver on the active `approval.template` (group `Employee Training / Validator`)\
> **State:** `confirm` → `reject`\
> **Requires:** `04-confirm`

## Pre-Condition

- **Record:** Status is **Waiting for Approval**.
- **Config:** An active `policy.template` for `employee_training` (**Standard**) grants
  `reject_ok` for state `confirm` to the actor, who must be an active approver.
- **Access:** User is in group _Employee Training / Validator_ and is registered as an
  approver on the approval level that is currently pending.

## Flow

1. Open the **Human Resource > Career Management > Training > Trainings** menu.
2. Open the record to reject.
3. Click the **Reject** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **Rejected**.
- No document number is generated.
