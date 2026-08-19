---
title: '#90DaysOfDevOps - Microsoft Entra ID, Azure RBAC và Security Governance - Ngày 30'
published: false
description: 90DaysOfDevOps - Identity, RBAC và Security Governance trên Azure
tags: 'devops, 90daysofdevops, learning'
cover_image: null
canonical_url: null
id: 1049039
---

# Microsoft Entra ID, Azure RBAC và Security Governance

Azure Active Directory đã được đổi tên thành **Microsoft Entra ID**. Entra ID là cloud identity and access management service; nó không phải Windows Server Active Directory chạy trên cloud và không cung cấp cùng protocol/domain semantics.

> Ảnh portal dùng tên Azure AD và UI năm 2022 được giữ để tham khảo lịch sử. Dùng [Microsoft Entra admin center](https://entra.microsoft.com/) và documentation hiện hành cho thao tác thực tế.

## Identity và authentication

Entra ID quản lý user, group, service principal, managed identity và device identity. Nó hỗ trợ OAuth 2.0, OpenID Connect, SAML và các federation scenario; Microsoft Graph là API chính cho directory/resource dữ liệu Microsoft 365/Entra theo permission model.

Subscription Azure trust một Entra tenant để xác thực principal. Điều này không có nghĩa “Azure luôn có một Azure AD duy nhất” theo cách bản 2022 mô tả: tổ chức có thể có nhiều tenant, subscription có directory association và cross-tenant/B2B scenario.

![](Images/Day30_Cloud1.png)
![](Images/Day30_Cloud2.png)

### Hybrid identity

Microsoft Entra Connect Sync là một lựa chọn đồng bộ identity từ Windows Server AD; cloud sync và federation/pass-through/password-hash sync phù hợp tình huống khác nhau. Không mặc định triển khai federation phức tạp khi password hash sync đáp ứng requirement và resiliency tốt hơn. Protect sync server/account như Tier-0 identity infrastructure.

### Workload identity

Application/automation nên dùng managed identity hoặc workload identity federation, tránh username/password và client secret dài hạn. Secret/certificate vẫn cần rotation, monitoring và least privilege nếu bắt buộc dùng.

## Enterprise application và federation

Enterprise applications biểu diễn service principal/integration trong tenant, hỗ trợ SSO và provisioning cho gallery/non-gallery app.

![](Images/Day30_Cloud3.png)
![](Images/Day30_Cloud4.png)

Chỉ cấp consent cho permission cần thiết; review publisher, redirect URI, credential và admin consent. Offboarding app cũng quan trọng như onboarding.

## Azure RBAC

Role assignment gồm ba phần:

```text
security principal + role definition + scope
```

Scope từ rộng đến hẹp: management group → subscription → resource group → resource. Quyền được kế thừa xuống dưới; ưu tiên scope nhỏ nhất.

Built-in role cơ bản:

- **Reader:** đọc control-plane resource.
- **Contributor:** quản lý resource nhưng không cấp Azure RBAC role.
- **Owner:** toàn quyền resource và có thể cấp role; cực kỳ đặc quyền.
- **User Access Administrator / Role Based Access Control Administrator:** quản lý access theo semantics cụ thể; cần bảo vệ như privileged role.

Data-plane role có thể tách khỏi control-plane role, ví dụ quyền đọc blob không tự có chỉ vì nhìn thấy Storage Account. Gán role cho group/managed identity thay vì từng user khi phù hợp; dùng Privileged Identity Management cho eligible/time-bound access và access review.

![](Images/Day30_Cloud5.png)
![](Images/Day30_Cloud6.png)
![](Images/Day30_Cloud7.png)

## Microsoft Defender for Cloud

Defender for Cloud hiện là CNAPP kết hợp Cloud Security Posture Management, workload protection và DevSecOps capability cho Azure/multicloud/hybrid tùy plan.

![](Images/Day30_Cloud8.png)

Recommendation/secure score không thay thế risk assessment. Kiểm tra coverage, pricing, data collection, false positive, exemption và response ownership trước khi enable rộng.

## Azure Policy

Azure Policy đánh giá/enforce organizational standards ở scale. Policy definition có effect như `Audit`, `Deny`, `Modify`, `DeployIfNotExists`; initiative gom nhiều policy. Assignment có scope và inheritance; remediation có thể cần managed identity/quyền riêng.

Policy không thay RBAC:

- RBAC quyết định **ai** được làm **gì** ở **scope nào**.
- Policy quyết định resource/action có tuân thủ rule tổ chức hay không.

Test policy ở scope lab với `Audit` trước `Deny/Modify`, kiểm tra exemption có owner/expiry và tránh phá deployment đang chạy.

## Đánh giá lab năm 2022

Bản gốc thêm custom domain, tạo dynamic group theo suffix email rồi gán **Owner** cho cả group. Đây không phải pattern an toàn:

- Domain verification chứng minh quyền kiểm soát DNS domain, không chứng minh mọi user có domain đó cần quyền Azure.
- Dynamic membership có thể thay đổi tự động và cần licensing/monitoring phù hợp.
- Gán Owner ở resource group cho group rộng vi phạm least privilege và làm tăng privilege-escalation risk.
- Deny assignment thường do Azure/managed application tạo và có semantics khác role assignment; không coi đây là nút “deny user” thông thường.

![](Images/Day30_Cloud9.png)
![](Images/Day30_Cloud10.png)
![](Images/Day30_Cloud11.png)
![](Images/Day30_Cloud12.png)
![](Images/Day30_Cloud13.png)
![](Images/Day30_Cloud14.png)
![](Images/Day30_Cloud15.png)
![](Images/Day30_Cloud16.png)
![](Images/Day30_Cloud17.png)

Lab an toàn hơn:

1. Dùng tenant/subscription lab riêng khi có thể.
2. Tạo group explicit cho một job function.
3. Gán `Reader` hoặc role chuyên biệt ở resource scope nhỏ nhất.
4. Dùng test user không có dữ liệu thật, bật MFA/Conditional Access phù hợp.
5. Kiểm tra effective access, sign-in/audit log và remove assignment sau lab.
6. Không tạo custom domain/user thật chỉ để hoàn thành tutorial.

## Security baseline

- MFA chống phishing (passkey/FIDO2) cho admin; emergency access account được kiểm soát/test.
- Không dùng Global Administrator/Owner cho công việc thường ngày.
- PIM, just-in-time, approval và access review cho privileged access.
- Managed identity/workload federation cho automation.
- Diagnostic/audit log tập trung, alert cho role/credential/policy change.
- Policy/Defender/landing zone guardrail được quản lý bằng IaC và review.
- Break-glass, backup và incident-response runbook được diễn tập.

## Tài nguyên

- [Microsoft Entra ID rename](https://learn.microsoft.com/en-us/entra/fundamentals/new-name)
- [Azure RBAC overview](https://learn.microsoft.com/en-us/azure/role-based-access-control/overview)
- [Azure RBAC scope](https://learn.microsoft.com/en-us/azure/role-based-access-control/scope-overview)
- [Microsoft Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/defender-for-cloud-introduction)
- [Azure Policy overview](https://learn.microsoft.com/en-us/azure/governance/policy/overview)
- [Azure Zero Trust](https://learn.microsoft.com/en-us/azure/security/fundamentals/zero-trust)

Ngày 31 sẽ tiếp tục với Azure networking và compute trong đợt nội dung tiếp theo.
