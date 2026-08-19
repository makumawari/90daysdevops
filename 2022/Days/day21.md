---
title: '#90DaysOfDevOps - Bức tranh tổng quan: DevOps và Networking - Ngày 21'
published: false
description: 90DaysOfDevOps - DevOps và Networking
tags: 'devops, 90daysofdevops, learning'
cover_image: null
canonical_url: null
id: 1048761
---

# Bức tranh tổng quan: DevOps và Networking

Phần Networking tham khảo nhiều nội dung từ khóa [Networking Fundamentals của Practical Networking](https://www.youtube.com/playlist?list=PLIFyRwBY_4bRLmKfP1KnZA6rZbRHtxmXi). Mục tiêu trong bảy ngày tới là nắm nền tảng đủ để vận hành, tự động hóa và chẩn đoán network—không biến một tuần học thành chứng chỉ Network Engineer.

DevOps áp dụng cho toàn bộ delivery system, bao gồm network. Virtual machine, container, Kubernetes và cloud đều phụ thuộc DNS, routing, load balancing, firewall, TLS và IP address management. Automation một thứ chưa hiểu thường chỉ làm lỗi xảy ra nhanh và đồng loạt hơn, nên nền tảng vẫn quan trọng.

> **Cập nhật tháng 8/2026:** Bài học bổ sung IPv6, cloud/VPC networking, zero-trust principles, API-driven automation và observability. Ảnh được giữ từ năm 2022 để đối chiếu khái niệm.

## NetDevOps / Network DevOps

NetDevOps là áp dụng các practice của software delivery vào network lifecycle:

- Lưu desired state, policy và automation code trong version control.
- Review thay đổi bằng pull request và kiểm tra policy/security trước merge.
- Validate syntax, schema và intent; test trong lab/digital twin khi có thể.
- Triển khai theo giai đoạn, có pre-check, post-check, telemetry và rollback.
- Quản lý secret bằng secret manager, không để credential trong inventory/script.
- Đo outcome như change failure rate, recovery time và user/service impact—không chỉ số lượng command tự động hóa.

Mục tiêu không phải “automate mọi thứ” hoặc tạo một silo NetDevOps mới. Hãy bắt đầu từ thao tác lặp lại, dễ sai và có tiêu chí thành công rõ ràng; giữ approval thủ công cho thay đổi rủi ro cao cho đến khi guardrail đủ tốt.

## Các thành phần network cơ bản

### Host

Host là endpoint gửi hoặc nhận traffic: laptop, server, VM, container node, điện thoại, camera hoặc network appliance.

![](Images/Day21_Networking1.png)

### IP address và network

IP address định danh một network interface trong phạm vi định tuyến. Một host có thể có nhiều interface/address, address có thể thay đổi và không nên được coi là identity lâu dài.

- IPv4 dài 32 bit, ví dụ `192.0.2.10`.
- IPv6 dài 128 bit, ví dụ `2001:db8::10`.
- Prefix/CIDR như `192.0.2.0/24` hoặc `2001:db8:1::/64` mô tả network.

![](Images/Day21_Networking2.png)
![](Images/Day21_Networking3.png)

### Switch

Layer-2 switch chuyển Ethernet frame trong một broadcast domain dựa trên MAC address table. VLAN cho phép tạo nhiều logical Layer-2 domain trên cùng hạ tầng vật lý. Không nên nói switch luôn “gửi packet trực tiếp đến host”: switch xử lý frame, còn forwarding có thể unicast, multicast hoặc flood tùy trạng thái bảng MAC.

![](Images/Day21_Networking4.png)

### Router

Router chuyển IP packet giữa các network dựa trên routing table. Default gateway của host thường là địa chỉ router/Layer-3 interface trên local subnet. Router hoặc Layer-3 switch cũng có thể áp dụng ACL, NAT, policy routing và QoS, nhưng firewall chuyên dụng thường cung cấp stateful inspection sâu hơn.

![](Images/Day21_Networking5.png)

## Switching và Routing

- **Switching:** forwarding frame trong Layer-2 domain.
- **Routing:** forwarding packet giữa IP prefix/network.

Thiết bị hiện đại thường kết hợp nhiều vai trò, nên “switch = Layer 2, router = Layer 3” chỉ là mô hình nhập môn. Các thành phần khác gồm:

- Wireless access point và controller.
- Firewall, IDS/IPS và secure web proxy.
- Load balancer / application delivery controller.
- Virtual switch/router, VPC/VNet route table và cloud security control.
- DNS/DHCP/IPAM (DDI), NAT gateway và VPN.
- Service mesh/CNI/eBPF dataplane trong môi trường cloud native.

## Góc nhìn vận hành hiện nay

Khi chẩn đoán, đi theo đường đi thực tế của request:

```text
Name resolution → route → policy/firewall → transport → TLS → application
```

Kiểm tra cả IPv4 và IPv6, control plane lẫn data plane, và quan sát latency/loss/retransmission thay vì chỉ dùng `ping`. ICMP bị chặn không đồng nghĩa service chết; ngược lại ping thành công không chứng minh TCP/TLS/application hoạt động.

## Tài nguyên

- [Practical Networking Fundamentals](https://www.practicalnetworking.net/)
- [IPv6 Addressing Architecture — RFC 4291](https://www.rfc-editor.org/info/rfc4291/)
- [Cloudflare Learning Center — Networking](https://www.cloudflare.com/learning/network-layer/what-is-a-computer-network/)

Tiếp theo: [Ngày 22 — OSI Model](day22.md).
