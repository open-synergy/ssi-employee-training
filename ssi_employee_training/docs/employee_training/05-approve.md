# Approve Employee Training

> **Module:** `ssi_employee_training`\
> **Model:** `employee_training`\
> **Menu:** Human Resource > Career Management > Training > Trainings\
> **Actor:** user registered as an approver on the active `approval.template` (group `Employee Training / Validator`)\
> **State:** `confirm` → `open`\
> **Requires:** `04-confirm`

## Pre-Condition

- **Record:** Status is **Waiting for Approval**.
- **Config:** An active `policy.template` for `employee_training` (**Standard**) grants
  `approve_ok` for state `confirm` to the actor, who must be an active approver.
- **Config:** The matching `approval.template` (**Standard**) lists group _Employee
  Training / Validator_ as approver.
- **Config:** An active `sequence.template` for `employee_training` (**Standard**)
  exists, since the document number is generated at the next state.
- **Access:** User is in group _Employee Training / Validator_ and is registered as an
  approver on the approval level that is currently pending.

## Flow

1. Open the **Human Resource > Career Management > Training > Trainings** menu.
2. Open the record to approve.
3. Click the **Approve** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- When all approval levels are fulfilled, status automatically changes to **On
  Progress** (the `confirm` → `open` transition happens automatically once the training
  is approved; there is no **Open** button).
- The document number (**# Document**) is generated with the `ETR/` prefix.
- If approval levels are still pending, status remains **Waiting for Approval**.
