# GitHub Actions: dev-to-prod promotion

This demo tests a simple Python file, saves it as a workflow artifact, then uses
that same artifact for simulated dev and prod deployments. Each deployment runs
the file and prints an example calculation. No cloud resources are created or
changed.

```text
pull request:      test
push to main:      test -> deploy dev -> approval -> deploy prod
manual run on main: test -> deploy dev -> approval -> deploy prod
```

The approval only occurs after you configure the `prod` environment as described
below. Without a protection rule, GitHub runs the prod job automatically.

## Run the tests locally

Install Python 3.12 or later, then run:

```powershell
python -m unittest discover -s test -v
python src\calculator.py
```

## Set up the demo on GitHub

1. Create a GitHub repository, put these files on its `main` branch, and push it.
2. In the repository, open **Settings > Environments**. Create environments
   named `dev` and `prod`.
3. Open `prod`, enable **Required reviewers**, select an eligible reviewer, and
   save the protection rule. Optionally prevent self-review and administrator
   bypass if those options are available and appropriate for your repository.
4. Open **Actions > Test and promote**. Push a change to `main`, or select
   **Run workflow** and choose `main`. A pull request runs tests only; a manual
   run on another branch also runs tests only.
5. After tests and the simulated dev deployment succeed, the prod job waits.
   An eligible reviewer selects **Review deployments** on the workflow run and
   approves `prod`. Open the job logs to see the simulated deployment messages.
   Rejecting the deployment prevents the prod job from running.

Required reviewers and other environment protection features depend on the
repository's visibility and GitHub plan. If the required-reviewer option is not
available, this demo cannot enforce manual approval in that repository. See
[GitHub's environment documentation](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments)
and [reviewing deployments](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/review-deployments).
