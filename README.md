# CloudCart

End-to-end AWS DevOps project for a production-style e-commerce microservices platform.

## Planned flow

GitHub → Jenkins → Tests/SonarQube/Trivy → Docker → Amazon ECR → Amazon EKS → ALB → Microservices → RDS

## Structure

- services/ — microservices
- docker/ — local containers
- kubernetes/ — Kubernetes manifests
- terraform/ — AWS infrastructure
- jenkins/ — CI/CD
- monitoring/ — Prometheus/Grafana
- docs/ — project documentation

## Current status

User Service is implemented with FastAPI.
