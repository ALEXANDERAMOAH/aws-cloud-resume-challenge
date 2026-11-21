# Serverless AWS Cloud Resume & Visitor Counter

Built by **Amoah Alexander ** (BSc Cybersecurity Candidate, UMaT)

## Architecture Overview
- **Frontend & CDN:** Static HTML/CSS/JS hosted on Amazon S3 and delivered globally via Amazon CloudFront with enforced HTTPS.
- **Serverless API:** Amazon HTTP API Gateway with scoped CORS restricted strictly to the CloudFront origin.
- **Compute & Database:** Python 3.12 (Boto3) on AWS Lambda atomically incrementing an Amazon DynamoDB table.
- **Zero-Trust Security:** Least-privilege IAM execution role restricting Lambda strictly to `dynamodb:GetItem` and `dynamodb:UpdateItem`.
