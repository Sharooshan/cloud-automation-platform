# AWS Architecture Notes

## 1. What is a VPC?

A Virtual Private Cloud (VPC) is a private network created inside AWS. It provides an isolated environment where cloud resources such as EC2 instances, databases, and load balancers can be deployed securely.

Example:

```text
VPC: 10.0.0.0/16
```

The VPC acts as the foundation of the entire cloud infrastructure.

---

## 2. What is a Subnet?

A subnet is a smaller network created within a VPC. It helps organize resources and control network traffic.

Example:

```text
VPC: 10.0.0.0/16

Subnet:
10.0.1.0/24
```

Resources such as EC2 instances are deployed inside subnets.

There are two common types:

- Public Subnet
- Private Subnet

For this project, we will use a Public Subnet.

---

## 3. What is an Internet Gateway?

An Internet Gateway (IGW) allows communication between resources inside a VPC and the public internet.

Without an Internet Gateway:

```text
Internet ❌ EC2
```

With an Internet Gateway:

```text
Internet ✅ EC2
```

The Internet Gateway is attached to a VPC and enables external connectivity.

---

## 4. What is a Route Table?

A Route Table controls where network traffic is sent.

Example:

```text
Destination:
0.0.0.0/0

Target:
Internet Gateway
```

This route means that any traffic destined for the internet should be sent through the Internet Gateway.

A subnet must be associated with a Route Table to communicate correctly.

---

## 5. What is a Security Group?

A Security Group is a virtual firewall for AWS resources.

It controls:

- Inbound Traffic
- Outbound Traffic

Example Rules:

```text
SSH    Port 22
HTTP   Port 80
HTTPS  Port 443
```

Only allowed traffic can enter the EC2 instance.

Security Groups improve security by blocking unauthorized access.

---

## 6. What is an EC2 Instance?

Amazon EC2 (Elastic Compute Cloud) provides virtual servers in AWS.

An EC2 instance can be used to:

- Host applications
- Run web servers
- Execute automation tools
- Host databases
- Run development environments

For this project we will use:

```text
Ubuntu Linux
t2.micro instance
```

The EC2 instance will host our application and will later be managed using Terraform and Ansible.

---

## Project Network Flow

```text
User
  |
Internet
  |
Internet Gateway
  |
VPC (10.0.0.0/16)
  |
Public Subnet (10.0.1.0/24)
  |
Security Group
  |
EC2 Ubuntu Server
  |
Nginx
  |
Python Application
```

This architecture provides a simple, secure, and scalable foundation for learning AWS, Terraform, and Ansible.