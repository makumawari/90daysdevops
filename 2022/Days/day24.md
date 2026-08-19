---
title: '#90DaysOfDevOps - Network Automation hiện đại - Ngày 24'
published: false
description: 90DaysOfDevOps - Network Automation
tags: 'devops, 90daysofdevops, learning'
cover_image: null
canonical_url: null
id: 1048805
---

# Network Automation hiện đại

Network automation hướng tới thay đổi nhanh hơn nhưng có kiểm soát, giảm configuration drift, tăng khả năng audit và rút ngắn recovery. “Số command tự động chạy” không phải outcome; một automation sai có blast radius lớn hơn thao tác thủ công.

## Chọn việc để tự động hóa

1. Thu thập change request/incident và baseline thời gian, lỗi, toil.
2. Chọn task lặp lại, có input/output và tiêu chí thành công rõ ràng.
3. Vẽ dependency: routing, firewall, load balancer, DNS/DHCP/IPAM, application và identity.
4. Chuẩn hóa service/policy trước khi code; tự động hóa quy trình hỗn loạn chỉ làm hỗn loạn nhanh hơn.
5. Bắt đầu read-only inventory/compliance/backup, sau đó mới đến write path.
6. Đo success/failure, user impact, rollback time và drift sau triển khai.

## Pipeline thay đổi network

```text
Intent/issue
  → source of truth + version control
  → schema/lint/policy validation
  → render candidate configuration
  → lab/digital-twin test
  → human approval theo risk
  → canary/staged deployment
  → post-check + telemetry
  → promote hoặc rollback
```

Yêu cầu tối thiểu:

- Change có owner, ticket/commit và diff dễ review.
- Backup/running state được thu thập trước thay đổi nhưng không chứa secret trong Git.
- Pre/post-check xác minh **intent** (reachability, route, policy), không chỉ command trả về exit code 0.
- Concurrency/rate limit để tránh đánh sập toàn fleet.
- Idempotence khi API/device hỗ trợ; retry có giới hạn và chỉ với lỗi tạm thời.
- Out-of-band access hoặc recovery plan cho thay đổi management plane.

## Giao diện automation

Ưu tiên structured/model-driven interface khi thiết bị hỗ trợ:

- NETCONF/YANG, RESTCONF.
- gNMI/gRPC và OpenConfig models.
- Vendor/controller REST API.
- Cloud provider API/IaC.
- SSH CLI/Netmiko cho thiết bị legacy, với parser và validation rõ ràng.

Screen scraping CLI dễ vỡ khi firmware đổi output. Structured data không loại bỏ nhu cầu test schema/version và error semantics.

## Tooling

### Source of truth và inventory

NetBox/Nautobot hoặc hệ thống tương đương có thể quản lý device, interface, prefix, VLAN và circuit. Source of truth không nên chỉ là một spreadsheet không có schema/review.

### Configuration/orchestration

- **Ansible:** agentless, nhiều network collections; tài liệu `ansible-core`/collection hiện hành thay cho link module Ansible 2.9 cũ.
- **Nornir:** Python automation framework cho inventory/task/concurrency.
- **Terraform/OpenTofu:** phù hợp resource/API có declarative lifecycle; không phải mọi CLI configuration.
- **Vendor controller/NSO:** transaction/service model tùy hạ tầng.

### CI/CD

GitHub Actions, GitLab CI, Jenkins hoặc hệ thống doanh nghiệp đều có thể orchestrate pipeline. Chọn theo security boundary, runner connectivity và audit requirement; Jenkins không mặc định là lựa chọn “phổ biến nhất”. Production credential nên dùng workload identity/short-lived token thay vì secret dài hạn.

### API testing

Postman hữu ích để khám phá API; `curl`, Bruno hoặc automated tests phù hợp workflow khác. HTTP method semantics phổ biến:

- `GET`: đọc representation, phải là safe.
- `POST`: tạo subordinate resource hoặc thực hiện action; không mặc định idempotent.
- `PUT`: tạo/thay thế representation tại URI đã biết; thường idempotent.
- `PATCH`: cập nhật một phần theo patch format.
- `DELETE`: yêu cầu xóa resource; semantics/idempotency thực tế theo API contract.

Luôn kiểm tra authentication, timeout, pagination, rate limit, status code, error body và API version.

## Testing và observability

- Static: YAML/JSON schema, type/lint, secret scan, policy-as-code.
- Unit: template/function/parser với fixture đã sanitize.
- Integration: lab device/controller version tương ứng.
- Behavioral: reachability, route, ACL, DNS, latency/loss.
- Production: canary, maintenance window, streaming telemetry, config drift và rollback rehearsal.

## Tài nguyên

- [Ansible Network Automation](https://docs.ansible.com/ansible/latest/network/index.html)
- [Nornir documentation](https://nornir.readthedocs.io/en/latest/)
- [OpenConfig](https://www.openconfig.net/)
- [gNMI specification](https://github.com/openconfig/reference/tree/master/rpc/gnmi)
- [NetBox documentation](https://netboxlabs.com/docs/netbox/)

Tiếp theo: [Ngày 25 — Python cho Network Automation](day25.md).
