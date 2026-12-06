# Terminate Employee Training

> **Module:** `ssi_employee_training`\
> **Model:** `employee_training`\
> **Menu:** Human Resource > Career Management > Training > Trainings\
> **Actor:** user in group `Employee Training / User`\
> **State:** `open` → `terminate`\
> **Requires:** `05-approve`

## Pre-Condition

- **Record:** Status is **On Progress**.
- **Data:** At least one termination reason is allowed for the Employee Training model.
- **Config:** An active `policy.template` for `employee_training` (**Standard**) grants
  `terminate_ok` for state `open` to the actor's group.
- **Access:** User is in group _Employee Training / User_ or the higher _Validator_
  group, which includes it.

## Flow

1. Open the **Human Resource > Career Management > Training > Trainings** menu.
2. Open the record to terminate.
3. Click the **Terminate** button.
4. In the wizard that appears, select the **Reason**.
5. Click **Confirm**.
6. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **Terminated**.
- The termination reason is shown on the record.
- **Pre-Test Open** and **Post-Test Open** are unchecked automatically.
