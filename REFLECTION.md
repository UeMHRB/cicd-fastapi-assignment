# CI/CD Pipeline Reflection

### 1. What does each stage protect against?
- **Lint Stage:** Protects against messy, unreadable, or inconsistently formatted code. It prevents syntax errors and bad coding patterns from entering the codebase.
- **Test Stage:** Protects against functional regressions and logical bugs. It ensures that any changes don't break existing API endpoints or expected features.
- **Deploy Stage:** Protects against manual deployment mistakes (human error) by automating the release process cleanly and consistently every time.

### 2. Why does the order matter — what could go wrong if deploy ran before test?
The order is critical because testing is your quality gate. If `deploy` ran before `test`, buggy, broken, or insecure code would be released directly to production users. This could cause severe service downtime or data corruption before you even realized a test had failed.

### 3. What is one thing you would add to make this closer to a real production setup?
In a real production environment, I would swap the simulated `echo` step with a real deployment command to a cloud platform like AWS, Render, or GCP. Additionally, I would store sensitive cloud access tokens securely using GitHub Actions Secrets and add a Slack or Email notification step to alert the team immediately if a production build fails.