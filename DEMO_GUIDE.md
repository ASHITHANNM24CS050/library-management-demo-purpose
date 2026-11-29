# Triage demo guide

## Expected CI outcome

The test suite is deliberately designed to produce **3 failures and 2 passes**.

### Intentional defects
1. **Inventory decrement:** borrowing one copy subtracts two from available inventory.
2. **Duplicate member registration:** an existing member ID is silently overwritten instead of rejected.
3. **Late fine calculation:** the implementation subtracts one late day before calculating the fine.

### Suggested walkthrough
1. Push this repository to GitHub.
2. Open the repository's **Actions** tab and wait for `Library Demo CI` to fail.
3. In Triage, choose **Add Repository** and authorize/select this repository.
4. Open the failed workflow run and select **Investigate**.
5. Check whether Triage identifies the failing tests and explains the relevant code paths.

Only describe findings that Triage actually produces. This repo supplies real failing pytest output;
it does not guarantee any particular AI diagnosis or feature support.
