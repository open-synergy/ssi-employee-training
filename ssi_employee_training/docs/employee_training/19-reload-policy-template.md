# Reload Template Policy — Employee Training

> **Module:** `ssi_employee_training`\
> **Model:** `employee_training`\
> **Menu:** Human Resource > Career Management > Training > Trainings\
> **Actor:** administrator in group _Settings / Technical Settings_\
> **Requires:** `01-create`

## Pre-Condition

- **Config:** At least one active `policy.template` exists for `employee_training`
  (**Standard**), so a matching template can be found.
- **Access:** User is in group _Settings / Technical Settings_ (`base.group_system`).
  The block that contains this button on the **Policies** tab is only visible to this
  group.

## Flow

1. Open the **Human Resource > Career Management > Training > Trainings** menu.
2. Open the training whose assigned policy template should be evaluated again.
3. On the **Policies** tab, click **Reload Template Policy**.

## Post-Condition

- **Policy Template** is assigned again to the highest-sequence `policy.template` that
  currently matches the training. This may change which action buttons are shown,
  without changing the status.
