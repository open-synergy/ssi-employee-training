# Cancel Employee Training

> **Module:** `ssi_employee_training`\
> **Model:** `employee_training`\
> **Menu:** Human Resource > Career Management > Training > Trainings\
> **Actor:** user in group `Employee Training / Validator`\
> **State:** `draft`/`open`/`done`/`terminate` → `cancel`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**, **On Progress**, **Done**, or **Terminated**.
- **Data:** At least one cancellation reason is allowed for the Employee Training model.
- **Config:** An active `policy.template` for `employee_training` (**Standard**) grants
  `cancel_ok` for that state to the actor's group.
- **Access:** User is in group _Employee Training / Validator_.

## Flow

1. Open the **Human Resource > Career Management > Training > Trainings** menu.
2. Open the record to cancel.
3. Click the **Cancel** button.
4. In the wizard that appears, select the **Reason**.
5. Click **Confirm**.
6. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **Cancelled**.
- The cancellation reason is shown on the record.
- **Pre-Test Open** and **Post-Test Open** are unchecked automatically.
