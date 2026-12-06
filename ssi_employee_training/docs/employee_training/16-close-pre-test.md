# Close Pre-Test of Employee Training

> **Module:** `ssi_employee_training`\
> **Model:** `employee_training`\
> **Menu:** Human Resource > Career Management > Training > Trainings\
> **Actor:** user in group `Employee Training / User`\
> **Requires:** `05-approve`

## Pre-Condition

- **Record:** **Pre-Test Open** is checked (otherwise the **Close Pre-Test** button is
  hidden).
- **Access:** User is in group _Employee Training / User_ or the higher _Validator_
  group, which includes it.

## Flow

1. Open the **Human Resource > Career Management > Training > Trainings** menu.
2. Open the record.
3. Click the **Close Pre-Test** button.

## Post-Condition

- **Pre-Test Open** is unchecked.
- Participants can no longer answer the pre-test.
- The status does not change.
