# Deactivate Employee Training Type

> **Module:** `ssi_employee_training`\
> **Model:** `employee_training_type`\
> **Menu:** Human Resource > Configuration > Career > Training > Training Types\
> **Actor:** user in group _Employee Training Type_\
> **Active:** `true` → `false`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** The training type is currently active.
- **Access:** User is in group _Employee Training Type_.

## Flow

1. Open the **Human Resource > Configuration > Career > Training > Training Types**
   menu.
2. Select one or more training types to deactivate (check the checkbox).
3. Click **Action** > **Archive**.
4. Click **OK** to confirm.

## Post-Condition

- The training types are archived and no longer appear in the default list view.
- Archived training types cannot be selected as **Type** on new employee trainings.
- Employee trainings that already use the type can still be viewed.
