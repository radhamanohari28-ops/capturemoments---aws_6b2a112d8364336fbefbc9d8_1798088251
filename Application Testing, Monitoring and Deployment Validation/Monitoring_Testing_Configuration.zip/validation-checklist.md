# Deployment validation checklist

Record only results you personally verified. Do not mark an item complete based only on these templates.

- [ ] Flask application starts successfully.
- [ ] Health endpoint returns the expected response (record date/time and actual output).
- [ ] DynamoDB table names and primary keys match the application code.
- [ ] Application can perform the required DynamoDB operations using its EC2 role.
- [ ] SNS topic exists and intended email subscription is confirmed.
- [ ] Test booking generates the expected notification (attach genuine evidence).
- [ ] EC2 security group exposes only the required ports.
- [ ] Gunicorn service is active after reboot.
- [ ] Nginx reverse proxy works, if Nginx is installed and configured.
- [ ] CloudWatch log group receives application/system logs, if configured.

Evidence to attach: genuine AWS console screenshots, actual terminal output, and test timestamps. Hide account-sensitive information and never include credentials.
