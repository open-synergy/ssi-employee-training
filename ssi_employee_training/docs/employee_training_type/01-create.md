# Create Employee Training Type

> **Module:** `ssi_employee_training`\
> **Model:** `employee_training_type`\
> **Menu:** Human Resource > Configuration > Career > Training > Training Types\
> **Actor:** user in group _Employee Training Type_\
> **Active:** `—` → `true`\
> **Inline Actions:** `action_generate_code` (Generate Code)

## Pre-Condition

- **Access:** User is in group _Employee Training Type_.
- **Config:** An active `sequence.template` for `employee_training_type` exists if the
  code is to be assigned automatically by **Generate Code**. Without it the code has to
  be typed by hand.

## Flow

1. Open the **Human Resource > Configuration > Career > Training > Training Types**
   menu.
2. Click the **Create** button. **(16.0 and later: "New")**
3. Fill in the required fields:
   - **Name** _(required)_: Enter the training type name, for example **Development** or
     **Coaching**.
   - **Code** _(required)_: Enter a unique code for this training type, or enter **/**
     to leave it eligible for automatic assignment via **Generate Code**.
   - **Active**: Leave enabled so the type can be selected on new trainings.
4. Open the **Note** tab and fill in **Note** with a short description of the type.
   Optional.
5. In the header, click **Generate Code** to assign a code from the sequence configured
   by an active `sequence.template` for this model. Only applies while **Code** is still
   **/**; otherwise the code stays exactly as typed.
6. Click **Save**.

## Post-Condition

- A new training type record is created and active.
- The training type appears in the **Training Types** list.
- The training type becomes selectable as **Type** on employee trainings.
