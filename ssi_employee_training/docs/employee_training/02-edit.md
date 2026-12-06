# Edit Employee Training

> **Module:** `ssi_employee_training`\
> **Model:** `employee_training`\
> **Menu:** Human Resource > Career Management > Training > Trainings\
> **Actor:** user in group `Employee Training / User`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**. In **On Progress** status only the **Participants**,
  **Questions** and **Material** tabs can still be edited.
- **Record:** To change the **Questions** tab, no participant has answered yet. Once any
  answer exists, questions cannot be added, changed or removed.
- **Access:** User is in group _Employee Training / User_ or the higher _Validator_
  group, which includes it.

## Flow

1. Open the **Human Resource > Career Management > Training > Trainings** menu.
2. Find and open the record to edit.
3. Click the **Edit** button.
4. Change the **Date End** field.
5. Click **Save**.

## Post-Condition

- The record is updated with the new values.
- Saving is refused when **Valid Until** is earlier than **Date End**, when the same
  employee is listed twice, or when a question has **E** as correct answer without an
  **Option E** text.
