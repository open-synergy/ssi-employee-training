# Create Employee Training

> **Module:** `ssi_employee_training`\
> **Model:** `employee_training`\
> **Menu:** Human Resource > Career Management > Training > Trainings\
> **Actor:** user in group `Employee Training / User`\
> **State:** `—` → `draft`

## Pre-Condition

- **Data:** At least one **Type** (`employee_training_type`) exists.
- **Data:** The organizing partner exists as a partner record.
- **Data:** Each employee that will be added as a participant exists as an employee.
- **Access:** User is in group _Employee Training / User_ or the higher _Validator_
  group, which includes it.

## Flow

1. Open the **Human Resource > Career Management > Training > Trainings** menu.
2. Click the **New** button. **(14.0: "Create")**
3. Fill in the required fields:
   - **Type** _(required)_: Select the training type, for example development or
     coaching.
   - **Organizer** _(required)_: Select the partner that organizes the training.
   - **Date Start** _(required)_: Enter the first day of the training.
   - **Date End** _(required)_: Enter the last day of the training.
   - **Responsible**: Automatically filled with the current user. Change if needed.
4. Optionally fill in the other fields:
   - **Valid Until**: Enter the last date the training result stays valid. Leave empty
     when the result never expires. It cannot be earlier than **Date End**.
5. On the **Participants** tab, add the employees that attend. Repeat the following
   steps as many times as needed:
   - Click **Add a line**.
   - Fill in the line with:
     - **Employee**: Select the employee that attends the training. The same employee
       cannot be added twice. The user of the employee takes the tests, so the employee
       needs a linked user.
6. On the **Questions** tab, add the multiple choice questions shared by the pre-test
   and the post-test. Repeat the following steps as many times as needed:
   - Click **Add a line**.
   - Fill in the line with:
     - **Question**: Enter the text of the question.
     - **Option A**: Enter the text of option A.
     - **Option B**: Enter the text of option B.
     - **Option C**: Enter the text of option C.
     - **Option D**: Enter the text of option D.
     - **Option E**: Optional. Enter the text of option E when the question has five
       options.
     - **Correct Answer**: Select the key of the correct option. **E** can only be
       chosen when **Option E** has a text.
7. On the **Material** tab, optionally share the training material:
   - **Material**: Upload the material file.
   - **Material URL**: Enter the web address when the material is hosted somewhere else.
8. On the **Note** tab, optionally enter a note.
9. Click **Save**.

## Post-Condition

- A new Employee Training record is created in **Draft** status.
- The document number (**# Document**) still shows **/** — it is only assigned when the
  training becomes **On Progress** (see `05-approve`).
- **Pre-Test Open** and **Post-Test Open** are unchecked.
