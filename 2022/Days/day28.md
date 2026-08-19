---
title: '#90DaysOfDevOps - Bức tranh tổng quan: DevOps và Cloud - Ngày 28'
published: false
description: 90DaysOfDevOps - DevOps và Cloud
tags: 'devops, 90daysofdevops, learning'
cover_image: null
canonical_url: null
id: 1048737
---

# Bức tranh tổng quan: DevOps và Cloud

Cloud cung cấp on-demand infrastructure và managed services; DevOps cải thiện cách team thiết kế, phân phối và vận hành chúng. Dùng cloud không tự tạo DevOps, và cloud không mặc định rẻ, an toàn hay reliable.

![](Images/Day28_Cloud1.png)
![](Images/Day28_Cloud2.png)

## Shared responsibility

Cloud provider vận hành phần hạ tầng mà service contract giao cho họ; khách hàng vẫn chịu trách nhiệm về data, identity, configuration, access, application và nhiều control khác tùy service model. “Someone else's computer” là câu dễ nhớ nhưng bỏ qua API, managed control plane, global network và shared-responsibility contract.

### IaaS

Provider quản lý datacenter, physical host, network và hypervisor. Khách hàng thường quản lý guest OS, patching, application, data, identity và network configuration.

### PaaS

Provider quản lý OS/runtime/platform nhiều hơn; team tập trung vào code, data và configuration. Bạn vẫn phải cấu hình identity, network exposure, encryption, backup/retention, scaling và observability đúng.

### SaaS

Người dùng tiêu thụ application hoàn chỉnh như Microsoft 365 hoặc Salesforce. SaaS không loại bỏ trách nhiệm quản lý account, MFA, authorization, data classification/retention, endpoint security, audit và backup/restore requirement theo contract.

![](Images/Day28_Cloud3.png)
![](Images/Day28_Cloud6.png)

Các nhãn CaaS, FaaS, DBaaS... hữu ích để mô tả abstraction nhưng không thay thế việc đọc service-specific responsibility, SLA, limits, data residency và exit strategy.

## Deployment models

### Public cloud

Service được cung cấp trên shared provider platform qua public/private connectivity. AWS, Microsoft Azure và Google Cloud là hyperscaler; MSP có thể quản lý workload trên hoặc ngoài các platform này, nhưng không phải mọi MSP đều là public cloud provider theo cùng nghĩa.

![](Images/Day28_Cloud4.png)
![](Images/Day28_Cloud5.png)

### Private cloud

Cloud capability dành riêng cho một tổ chức, có thể on-premises hoặc hosted. Một virtualized datacenter chỉ trở thành “cloud-like” khi có self-service/API, automation, resource pooling, measured usage và operational model tương ứng.

![](Images/Day28_Cloud7.png)

### Hybrid và multicloud

- **Hybrid:** kết nối/điều phối workload giữa on-premises/private environment và public cloud.
- **Multicloud:** sử dụng service từ nhiều cloud provider; không nhất thiết mọi workload đều portable giữa họ.

![](Images/Day28_Cloud8.png)
![](Images/Day28_Cloud9.png)

Thêm provider làm tăng identity, networking, observability, skill và governance complexity. Chỉ chọn hybrid/multicloud khi business, resiliency, regulatory hoặc product requirement biện minh cho chi phí đó.

## Cloud engineering hiện nay

- **Infrastructure as Code:** Bicep/ARM, Terraform/OpenTofu, CloudFormation/CDK hoặc provider-native tool.
- **Platform Engineering:** paved road/self-service với guardrail, không che mất ownership.
- **Policy as Code:** location, encryption, public exposure, tagging và compliance.
- **FinOps:** allocation/tagging, budget/anomaly alert, unit economics, commitment và rightsizing.
- **Reliability:** SLO, availability zone/region strategy, backup và restore test; SLA của service không phải SLA của workload.
- **Security:** least privilege, workload identity, short-lived credential, private connectivity khi phù hợp, logging và threat detection.
- **Sustainability/data sovereignty:** chọn region/service dựa trên carbon, latency, residency và legal requirement.

## Poll năm 2022

Poll Twitter cũ chọn Azure cho phần tiếp theo. Đây là quyết định lịch sử của khóa học, không phải xếp hạng cloud provider năm 2026.

![](Images/Day28_Cloud10.png)

Các khái niệm compute, network, identity, storage, database, observability và IaC có thể chuyển giao giữa provider, nhưng tên service và semantics không hoàn toàn tương đương.

## Tài nguyên

- [Azure shared responsibility](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility)
- [AWS shared responsibility](https://aws.amazon.com/compliance/shared-responsibility-model/)
- [Google Cloud shared responsibility](https://cloud.google.com/architecture/framework/security/shared-responsibility-shared-fate)
- [FinOps Framework](https://www.finops.org/framework/)

Tiếp theo: [Ngày 29 — Microsoft Azure Fundamentals](day29.md).
