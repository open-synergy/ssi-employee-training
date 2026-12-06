# Edit Employee Training Type

> **Module:** `ssi_employee_training`\
> **Model:** `employee_training_type`\
> **Menu:** Human Resource > Configuration > Career > Training > Training Types\
> **Actor:** user in group _Employee Training Type_\
> **Requires:** `01-create`\
> **Inline Actions:** `action_generate_code` (Generate Code)

## Pre-Condition

- **Record:** The training type to edit already exists and is active.
- **Access:** User is in group _Employee Training Type_.
- **Config:** An active `sequence.template` for `employee_training_type` exists if
  **Generate Code** is to assign a code. Without it the code has to be typed by hand.

## Flow

1. Open the **Human Resource > Configuration > Career > Training > Training Types**
   menu.
2. Find and open the training type to edit.
3. Change **Name**, **Code**, or **Note** as needed.
4. In the header, click **Generate Code** to assign a code from the sequence configured
   by an active `sequence.template` for this model, for example after setting **Code**
   back to **/**. Only applies while **Code** is **/**.
5. Click **Save**.

## Post-Condition

- The training type is updated with the new values.
- Employee trainings that already use this type show its updated name.
