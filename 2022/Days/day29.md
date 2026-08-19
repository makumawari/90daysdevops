---
title: '#90DaysOfDevOps - Microsoft Azure Fundamentals - Ngày 29'
published: false
description: 90DaysOfDevOps - Microsoft Azure Fundamentals
tags: 'devops, 90daysofdevops, learning'
cover_image: null
canonical_url: null
id: 1048705
---

# Microsoft Azure Fundamentals

Azure thắng poll năm 2022 nên khóa học chọn Azure làm ví dụ. Ảnh portal được giữ theo bối cảnh đó; UI, free offer, price và service availability có thể thay đổi, luôn kiểm tra tài liệu/trang giá hiện tại.

![](Images/Day29_Cloud1.png)

## Management hierarchy

```text
Microsoft Entra tenant
└── Management group
    └── Subscription
        └── Resource group
            └── Resource
```

- **Tenant:** identity/security boundary của Microsoft Entra ID.
- **Management group:** tổ chức nhiều subscription và kế thừa governance/RBAC.
- **Subscription:** management/billing/quota boundary; không phải security isolation tuyệt đối.
- **Resource group:** lifecycle/management container cho related resources.
- **Resource:** instance của Azure service được quản lý qua Azure Resource Manager.

Policy và RBAC assignment ở scope cao thường được kế thừa xuống scope thấp. Thiết kế hierarchy theo platform/governance model, không copy sơ đồ tổ chức một cách máy móc.

## Region và Availability Zone

Azure có hơn 70 region vào thời điểm audit, nhưng số lượng và availability thay đổi. Region gồm một hoặc nhiều physical facility/datacenter trong một geography. Nhiều region hỗ trợ Availability Zone với power, cooling và network độc lập.

![](Images/Day29_Cloud2.png)
![](Images/Day29_Cloud3.png)

Chọn region theo:

- Service/SKU và zone availability.
- Latency tới user/dependency.
- Data residency, compliance và sovereign-cloud requirement.
- Capacity/quota, cost và carbon objective.
- Zone/region failure model, backup và disaster recovery.

Một region hoặc “zone-redundant” không tự tạo workload reliability; application/data path phải được thiết kế và kiểm thử failure.

## Subscription và cost control

Free account, student/Visual Studio credit và pay-as-you-go terms thay đổi theo thời gian/quốc gia. Trước khi tạo resource:

- Chọn đúng tenant/subscription.
- Bật MFA và tránh dùng Global Administrator/Owner hằng ngày.
- Tạo budget/anomaly alert; budget không phải hard spending cap.
- Gắn tag cho owner, environment, cost center, data classification và expiry.
- Kiểm tra quota/price bằng calculator và pricing page hiện hành.

## Azure Resource Manager và Resource Group

Azure Resource Manager (ARM) là management/control plane. Declarative IaC phổ biến:

- **Bicep:** ngôn ngữ Azure-native dễ đọc hơn ARM JSON và được Microsoft khuyến nghị khi chọn giữa hai loại.
- **ARM template JSON:** vẫn được support.
- **Terraform/AzAPI:** lựa chọn khác cho multi-platform/team workflow.

Resource group có `location` cho metadata/deployment record nhưng có thể chứa resource ở region khác. Resource group không phải network boundary: resource ở các group khác nhau vẫn có thể giao tiếp nếu network/policy cho phép. Không phải mọi tenant/subscription-level object đều nằm trong resource group, nên câu “mọi Azure resource đều thuộc đúng một resource group” cần hiểu trong phạm vi ARM resource type yêu cầu group.

## Lab bằng Azure CLI

Portal screenshots lịch sử:

![](Images/Day29_Cloud4.png)
![](Images/Day29_Cloud5.png)
![](Images/Day29_Cloud6.png)
![](Images/Day29_Cloud7.png)
![](Images/Day29_Cloud8.png)
![](Images/Day29_Cloud9.png)
![](Images/Day29_Cloud10.png)
![](Images/Day29_Cloud11.png)

CLI workflow có thể review và lặp lại tốt hơn thao tác portal:

```bash
az login --use-device-code
az account list --output table
az account set --subscription '<subscription-id>'
az account show --output table

az group create \
  --name 90DaysOfDevOps \
  --location japaneast \
  --tags owner='<your-name>' environment='lab' expiry='2026-08-20'
```

Không lưu output `az account get-access-token`, credential hoặc subscription data nhạy cảm vào repository/log công khai. Với CI, dùng workload identity federation/managed identity thay client secret dài hạn.

Sau lab, kiểm tra resource rồi xóa đúng group:

```bash
az resource list --resource-group 90DaysOfDevOps --output table
az group delete --name 90DaysOfDevOps --yes --no-wait
```

Xóa resource group là destructive và có thể xóa toàn bộ resource/data trong group. Chỉ chạy khi đã xác minh subscription, group và backup/retention requirement.

## Tài nguyên

- [Azure regions overview](https://learn.microsoft.com/en-us/azure/reliability/regions-overview)
- [Azure Resource Manager overview](https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/overview)
- [Bicep documentation](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure pricing calculator](https://azure.microsoft.com/pricing/calculator/)

Tiếp theo: [Ngày 30 — Identity, RBAC và Security Governance](day30.md).
