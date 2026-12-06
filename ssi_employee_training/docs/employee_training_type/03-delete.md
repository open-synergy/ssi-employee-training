# Delete Employee Training Type

> **Module:** `ssi_employee_training`\
> **Model:** `employee_training_type`\
> **Menu:** Human Resource > Configuration > Career > Training > Training Types\
> **Actor:** user in group _Employee Training Type_\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** The training type is not used as **Type** on any employee training.
  Otherwise deletion is refused.
- **Access:** User is in group _Employee Training Type_.

## Flow

1. Open the **Human Resource > Configuration > Career > Training > Training Types**
   menu.
2. Select one or more training types to delete (check the checkbox).
3. Click **Action** > **Delete**.
4. Click **OK** to confirm.

## Post-Condition

- The selected training types are permanently removed from the system.
- To keep a type that is already used, deactivate it instead (see `04-deactivate`).
