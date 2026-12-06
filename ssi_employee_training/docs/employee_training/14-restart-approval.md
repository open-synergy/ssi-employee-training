# Restart Approval Process — Employee Training

> **Module:** `ssi_employee_training`\
> **Model:** `employee_training`\
> **Menu:** Human Resource > Career Management > Training > Trainings\
> **Actor:** user in group `Employee Training / Validator`\
> **Requires:** `04-confirm`

## Pre-Condition

- **Record:** Status is **On Progress**.
- **Record:** No `approval.template` is currently assigned to the training
  (`approval_template_id` is empty).
- **Config:** An active `policy.template` for `employee_training` (**Standard**) grants
  `restart_approval_ok` for state `open` to the actor's group, under the condition
  above.
- **Config:** An active `approval.template` for `employee_training` exists to be
  matched.
- **Access:** User is in group _Employee Training / Validator_.

## Flow

1. Open the **Human Resource > Career Management > Training > Trainings** menu.
2. Open the record whose approval process needs to be prepared again.
3. Click the **Restart Approval Process** button in the header.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Any existing approval records of the training are removed.
- A matching `approval.template` is assigned again and new approval records are created
  for each approver level of that template, without changing the status.
