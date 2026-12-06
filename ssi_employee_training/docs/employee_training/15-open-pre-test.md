# Open Pre-Test of Employee Training

> **Module:** `ssi_employee_training`\
> **Model:** `employee_training`\
> **Menu:** Human Resource > Career Management > Training > Trainings\
> **Actor:** user in group `Employee Training / User`\
> **Requires:** `05-approve`

## Pre-Condition

- **Record:** Status is **On Progress**.
- **Record:** At least one question exists on the **Questions** tab.
- **Record:** **Pre-Test Open** is unchecked (otherwise the **Open Pre-Test** button is
  hidden).
- **Access:** User is in group _Employee Training / User_ or the higher _Validator_
  group, which includes it.

## Flow

1. Open the **Human Resource > Career Management > Training > Trainings** menu.
2. Open the record.
3. Click the **Open Pre-Test** button.

## Post-Condition

- **Pre-Test Open** is checked.
- Participants can take the pre-test on the test page.
- The status does not change.
