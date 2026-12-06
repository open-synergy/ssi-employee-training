# Take Post-Test

> **Module:** `ssi_employee_training`\
> **Model:** `employee_training_participant`\
> **Menu:** Human Resource > Career Management > Training > My Tests\
> **Actor:** Internal user (group _Internal User_) who is the employee of the participant
> record

## Pre-Condition

- **Record:** The training of the participant is in **Open** status and has at least one
  question.
- **Record:** The **Post-Test Open** checkbox of the training is checked, so the
  administrator has opened the post-test.
- **Record:** The **Post-Test Submitted** checkbox of the participant is not checked.
- **Data:** The participant row exists for the actor's employee, and the employee is
  linked to the actor's user.
- **Access:** User is an internal user (`base.group_user`) and does not need any
  training group. User is the user of the employee on the participant row.

## Flow

1. Open the **Human Resource > Career Management > Training > My Tests** menu.
2. Click the row of the training to take the test for. Only the rows of the current user
   are listed.
3. Click the **Take Post-Test** button in the header. The test page opens, titled with
   the training name and "- Post-Test".
4. On the test page, choose one option (**A** to **E**) for each question. All questions
   are shown on one page. Option **E** only appears when the question has it. Each
   choice is saved automatically, and a choice can be changed until the test is
   submitted. The counter **Questions left unanswered** goes down as questions are
   answered.
5. Click the **Submit** button.
6. In the confirmation dialog, click **OK**.

## Post-Condition

- The page shows **Test submitted. Your score is N.** in read-only mode; the options can
  no longer be changed and the **Submit** button is gone.
- The **Post-Test Submitted** checkbox of the participant is checked and the **Post-Test
  Score** is filled in. The score is 5 divided by the number of questions for every
  correct answer, with a minimum of 1. Unanswered questions count as wrong.
- The start time and end time of the test are stored on the **Time** tab of the
  participant.
- The **Take Post-Test** button no longer appears on the participant, so the test cannot
  be taken again.
