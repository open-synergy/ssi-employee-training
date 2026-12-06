# Activate Employee Training Type

> **Module:** `ssi_employee_training`\
> **Model:** `employee_training_type`\
> **Menu:** Human Resource > Configuration > Career > Training > Training Types\
> **Actor:** user in group _Employee Training Type_\
> **Active:** `false` → `true`\
> **Requires:** `04-deactivate`

## Pre-Condition

- **Record:** The training type is currently archived.
- **Access:** User is in group _Employee Training Type_.

## Flow

1. Open the **Human Resource > Configuration > Career > Training > Training Types**
   menu.
2. Enable the **Archived** filter in the search bar.
3. Select one or more training types to reactivate (check the checkbox).
4. Click **Action** > **Unarchive**.

## Post-Condition

- The training types are restored and appear again in the default list view.
- The training types can be selected as **Type** on new employee trainings.
