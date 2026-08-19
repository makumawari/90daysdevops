---
title: '#90DaysOfDevOps - Xây dựng Network Lab - Ngày 26'
published: false
description: 90DaysOfDevOps - Xây dựng Network Lab
tags: 'devops, 90daysofdevops, learning'
cover_image: null
canonical_url: null
id: 1048762
---

# Xây dựng Network Lab

Hôm nay ta tạo topology có một router và bốn switch trong EVE-NG. Bạn có thể dùng platform khác; mục tiêu là hiểu topology, management access và automation workflow.

## Client integration

EVE-NG có client integration cho console và Wireshark. Chỉ cài package từ nguồn chính thức, kiểm tra OS/version compatibility và hiểu protocol handler mà installer đăng ký. HTML5 console thường giảm số thành phần client phải cài.

![](Images/Day26_Networking1.png)

Packet capture có thể chứa credential, session cookie và dữ liệu người dùng. Chỉ capture trong lab, giới hạn interface/filter và xóa file khi không cần.

## Network OS image và licensing

Bản 2022 liên kết blog bên thứ ba để tìm Cisco vIOS image. Không sử dụng image tải từ nguồn không được vendor cho phép.

- Lấy image từ vendor portal/subscription/lab product có license hợp lệ.
- Xác minh checksum và release note.
- Không commit hoặc phát hành `qcow2`, license file hay firmware trong repository.
- Chọn image tương thích hypervisor/CPU architecture và version mà automation support.
- Có thể dùng legal/free lab image hoặc containerized NOS khi mục tiêu bài học cho phép.

## Topology

Address plan lịch sử:

| Node | Management IP |
| --- | --- |
| Router | `10.10.88.110` |
| Switch 1 | `10.10.88.111` |
| Switch 2 | `10.10.88.112` |
| Switch 3 | `10.10.88.113` |
| Switch 4 | `10.10.88.114` |

Đây là private IPv4 lab range, không phải địa chỉ copy vào production. Ghi rõ prefix, gateway, VLAN/VRF và tránh collision với host/VPN network. Có thể thêm IPv6 documentation prefix `2001:db8::/32` cho lab.

## Tạo lab và node

Trong EVE-NG UI, tạo lab mới, thêm một router và bốn switch rồi nối interface theo sơ đồ.

![](Images/Day26_Networking2.png)
![](Images/Day26_Networking3.png)
![](Images/Day26_Networking4.png)
![](Images/Day26_Networking5.png)
![](Images/Day26_Networking6.png)
![](Images/Day26_Networking7.png)
![](Images/Day26_Networking8.png)

Configuration năm 2022 được giữ để tham khảo syntax Cisco IOS:

| Node | Configuration |
| --- | --- |
| Router | [R1](Networking/R1) |
| Switch 1 | [SW1](Networking/SW1) |
| Switch 2 | [SW2](Networking/SW2) |
| Switch 3 | [SW3](Networking/SW3) |
| Switch 4 | [SW4](Networking/SW4) |

Các file tiếng Việt đã bỏ password mẫu, SNMP `public RW`, Telnet và session không timeout. Configuration nguyên bản năm 2022 vẫn nằm trong [English source](../EN/days/Networking/) để đối chiếu, tuyệt đối không dùng credential trong đó.

Trước khi paste configuration:

1. Đọc toàn bộ file và thay hostname, address, interface theo topology thật.
2. Không tái sử dụng username/password/enable secret ví dụ.
3. Dùng SSHv2; không bật Telnet.
4. Giới hạn management access bằng ACL/VRF/firewall.
5. Save config theo semantics của platform và export sanitized backup.

## Baseline và acceptance test

```text
[ ] Mỗi node boot đúng version và không có license error
[ ] Interface/link state đúng topology
[ ] Management address không trùng
[ ] SSH host key/fingerprint được ghi nhận
[ ] Workstation chỉ reach management interface dự kiến
[ ] Route/VLAN/trunk đúng intent
[ ] Không có default credential hoặc plaintext secret trong Git
[ ] Snapshot lab tạo thành công
```

Đừng nối trực tiếp mọi device management interface vào home LAN như một shortcut. Ưu tiên management subnet riêng, jump host hoặc NAT/port forwarding để giảm blast radius.

## Tài nguyên

- [EVE-NG documentation](https://www.eve-ng.net/index.php/documentation/)
- [Cisco Modeling Labs](https://developer.cisco.com/modeling-labs/)
- [containerlab](https://containerlab.dev/)
- [Wireshark User's Guide](https://www.wireshark.org/docs/wsug_html_chunked/)

Tiếp theo: [Ngày 27 — Python và Network Automation](day27.md).
