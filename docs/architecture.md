# CloudOps Enterprise Platform

## 1. Project Overview
An integrated cloud infrastructure and DevOps platform for provisioning,
deploying, automating, securing, and monitoring cloud applications.

## 2. Cloud Platform
Amazon Web Services (AWS)

## 3. AWS Region
Asia Pacific (Mumbai) - ap-south-1

## 4. Core Architecture Components
- Cloud Infrastructure and Virtualization
- Cloud Networking, Storage and Data
- Serverless Architecture and Microservices
- Cloud Security, IAM and Monitoring
- Infrastructure as Code and Automation
- CI/CD Pipeline Engineering
- Big Data, AI and Stream Processing
- No-Code Cloud Application Deployment

## 5. Development Environment
- Ubuntu on WSL2
- Docker
- Docker Compose
- Terraform
- AWS Management Console

## 6. Deployment Strategy
Develop and test components locally using Docker.
Provision selected AWS resources using Terraform.
Deploy and monitor cloud components while controlling costs.

## 7. Security
- IAM least privilege
- MFA
- Security groups
- Encryption
- Monitoring and cost alerts

## EC2 Web Server Deployment

- Cloud provider: AWS
- Region: Asia Pacific (Mumbai), ap-south-1
- Instance type: t3.micro
- Operating system: Amazon Linux 2023
- Web server: Apache HTTP Server (httpd)
- Network: Default VPC with Internet Gateway
- Security: Dedicated security group with HTTP access and SSH restricted to the administrator's IP
- Deployment method: EC2 user-data startup script
- Verification: Public webpage accessed successfully; SSH remote login verified; Apache service confirmed active.

## Virtualization vs Containerization

### Virtual Machine (AWS EC2)
- Provides a virtualized server with its own guest operating system.
- Deployed using AWS EC2.
- Used Amazon Linux 2023.
- Accessed remotely using SSH.
- Apache HTTP Server hosted the project webpage.

### Docker Container
- Runs an application in an isolated container.
- Uses the host system's kernel rather than a separate guest OS.
- Deployed locally using Docker.
- Nginx container exposed on port 8080.
- Verified through the local browser.

### Comparison
A virtual machine virtualizes hardware and runs a guest OS, while a container packages an application and its dependencies and shares the host kernel.

## S3 Object Storage Test

- Created a private Amazon S3 bucket in ap-south-1.
- Uploaded a sample file using AWS CLI.
- Listed the stored object.
- Downloaded the object back to the local machine.
- Verified the original and downloaded files matched.

## Serverless Computing (AWS Lambda)

- Function: CloudOpsHello
- Runtime: Python 3.12
- Region: ap-south-1 (Mumbai)
- Execution role: CloudOpsLambdaRole
- Deployment: ZIP package uploaded using AWS CLI
- Verification: Function invoked successfully and returned HTTP-style status code 200.

## Docker Microservices

- Product Service: Python HTTP service on port 5001.
- API Gateway: Python HTTP service on port 5000.
- Containerization: Docker.
- Orchestration: Docker Compose.
- Networking: Private Compose network.
- API endpoint: /products.
- Verification: API Gateway successfully forwarded requests to Product Service and returned JSON product data.

## Kubernetes Container Orchestration

- Product Service: Kubernetes Deployment with one replica.
- API Gateway: Kubernetes Deployment with one replica.
- Product Service exposure: ClusterIP, internal to the cluster.
- API Gateway exposure: NodePort 30080.
- Container images: Docker images built from the microservices source.
- Kubernetes manifests: kubernetes/product.yaml and kubernetes/gateway.yaml.

## Kubernetes Deployment Validation

- Kubernetes cluster: Docker Desktop (kind).
- Product Service: Deployment and ClusterIP Service.
- API Gateway: Deployment and NodePort Service.
- Both pods reached Running and Ready status.
- API Gateway successfully accessed through Kubernetes port-forwarding.
- Product Service response verified through the API Gateway.
## PostgreSQL Database Integration

### Overview
PostgreSQL 16 was integrated into the CloudOps Enterprise Platform using Docker containers and Docker Compose.

### Database Configuration
- Database: cloudops
- Database user: cloudops_user
- Database container: cloudops-postgres
- Database port: 5432
- Application database driver: psycopg

### Database Schema
The products table contains:
- id — Primary key
- name — Product name
- description — Product description
- price — Product price
- created_at — Record creation timestamp
- updated_at — Last modification timestamp

### Application Connectivity
The Product Service connects to PostgreSQL through the Docker network `database_default`, using the container hostname `cloudops-postgres`.

Database credentials are supplied through environment variables and stored in a protected `.env` file.

### REST API Operations
The API Gateway forwards requests to the Product Service.

| HTTP Method | Endpoint | Operation |
|---|---|---|
| GET | /products | Retrieve all products |
| GET | /products/{id} | Retrieve one product |
| POST | /products | Create a product |
| PUT | /products/{id} | Update a product |
| DELETE | /products/{id} | Delete a product |

### Testing Results
All CRUD operations were successfully tested through the API Gateway.

- Product creation: Successful
- Product retrieval: Successful
- Product update: Successful
- Product deletion: Successful
- Database persistence: Verified

### Security Measures
- Database port bound to localhost.
- Database credentials stored in an environment file.
- Environment file permissions restricted.
- SQL queries use parameterized statements.
- Database is accessed through an internal Docker network.
## Module 2: Cloud Networking, Storage and Data Layer

### AWS VPC Configuration

- Region: ap-south-1 (Mumbai)
- VPC ID: vpc-06268b24a66d8083f
- VPC CIDR: 172.31.0.0/16
- Internet Gateway: igw-07975f38c350f1b2d
- Internet Gateway status: Attached and available

### Existing Subnets

| Availability Zone | CIDR |
|---|---|
| ap-south-1b | 172.31.0.0/20 |
| ap-south-1a | 172.31.32.0/20 |
| ap-south-1c | 172.31.16.0/20 |

### Security Group

- Name: cloudops-web-sg
- HTTP: TCP 80 from 0.0.0.0/0
- SSH: TCP 22 restricted to 49.42.167.1/32
- Outbound: All traffic allowed

### S3 Object Storage

- Bucket: cloudops-enterprise-022499026683-ap-south-1
- Region: ap-south-1
- Server-side encryption: AES-256
- Versioning: Enabled
- Lifecycle archival: Glacier after 30 days
- Noncurrent version expiration: 90 days
- Upload and download: Successfully tested

### Private Network Architecture

Private subnet architecture is planned for implementation through Terraform in Module 5. NAT Gateway deployment is avoided to control project costs.

### Database Integration

PostgreSQL is running locally through Docker Compose. The Product Service connects to PostgreSQL through a private Docker network. AWS-managed database deployment remains pending.
### Private Subnet Implementation

- Private subnet ID: subnet-0807f852db16e0e7b
- CIDR: 172.31.48.0/20
- Availability Zone: ap-south-1a
- Auto-assign public IP: Disabled
- Private route table: rtb-0b9dfc5230537fb4d
- Route table association: rtbassoc-0fb8975d2e5a316d0
- Local VPC route: 172.31.0.0/16
- Direct Internet Gateway route: Not configured

### NAT Gateway Design

A NAT Gateway would allow resources in private subnets to initiate outbound internet connections without accepting unsolicited inbound internet connections.

For this project, NAT Gateway deployment is intentionally deferred to avoid recurring AWS charges.

### Cloud Database Architecture

The application currently uses PostgreSQL through Docker Compose. The Product Service connects to the database over a private Docker network.

AWS RDS deployment is deferred to avoid unnecessary running costs. The existing PostgreSQL integration demonstrates relational database connectivity locally.
