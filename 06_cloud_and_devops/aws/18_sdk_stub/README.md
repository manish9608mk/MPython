# AWS SDK reference without a live AWS account

Boto3 is a Python SDK for AWS. Clients expose service operations; responses are dictionaries whose shape depends on the service. Workloads normally use the credential provider chain and temporary roles, not embedded access keys. Specify intended region, bounded retries and timeouts; handle service errors and pagination. Use least privilege.

The adjacent script uses botocore Stubber with synthetic credentials and expected API parameters. It never contacts AWS and does not establish real IAM authorization, pagination behavior on AWS, billing or service availability. Install boto3 in a separate environment only if you want to execute this optional lab.

    python3.12 -m venv .venv
    ./.venv/bin/python -m pip install -r requirements.txt
    ./.venv/bin/python 01_s3_stub.py

The offline SDK stub checks passed locally.

Reference: https://botocore.amazonaws.com/v1/documentation/api/latest/reference/stubber.html
