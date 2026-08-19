---
title: '#90DaysOfDevOps - Thực hành Python và Network Automation - Ngày 27'
published: false
description: 90DaysOfDevOps - Thực hành Python và Network Automation
tags: 'devops, 90daysofdevops, learning'
cover_image: null
canonical_url: null
id: 1048735
---

# Thực hành Python và Network Automation

Ngày cuối phần Networking thực hành read-only collection, configuration change và backup. Chỉ chạy trong lab disposable; các script tiếng Việt đã loại hard-coded credential và có dry-run/validation tốt hơn bản 2022.

## Kết nối lab an toàn

Bản gốc nối `Management (Cloud0)` của mọi device vào home LAN và nhận DHCP:

![](Images/Day27_Networking3.png)
![](Images/Day27_Networking4.png)

Cách này tăng attack surface. Ưu tiên management subnet cô lập và một automation host/jump host trong lab. Nếu bridge ra LAN:

- Dùng firewall/ACL chỉ cho workstation quản trị truy cập.
- Không dùng DHCP address làm inventory ổn định; dùng reservation hoặc IPAM.
- Không expose lab qua router port-forwarding/internet.
- Dùng SSH key/credential riêng và xác minh host key.

Cisco IOS syntax gốc:

```text
enable
configure terminal
interface GigabitEthernet0/0
 ip address dhcp
 no shutdown
end
show ip interface brief
```

Syntax phụ thuộc platform/image; `IP add DHCP` trong bản 2022 chỉ là viết tắt CLI, không nên dùng trong automation vì khó đọc.

## Python environment

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install netmiko paramiko
export NET_USERNAME='automation'
read -r -s -p 'Network password: ' NET_PASSWORD; export NET_PASSWORD
printf '\n'
```

Trong CI/production, lấy secret từ secret manager/workload identity, không dùng interactive input hoặc environment variable dài hạn. File inventory không chứa password.

## Read-only collection

[netmiko_con_multi.py](Networking/netmiko_con_multi.py) đọc `backup.txt` làm danh sách host, chạy `show ip interface brief`, xử lý lỗi theo từng device và disconnect bằng context manager.

```bash
python Networking/netmiko_con_multi.py --inventory Networking/backup.txt
```

![](Images/Day27_Networking5.png)
![](Images/Day27_Networking6.png)

Hãy bắt đầu bằng read-only command và lưu structured result. CLI output cần parser được test với firmware version; không dùng regex tùy tiện để quyết định thay đổi production.

## Configuration change

[netmiko_sendchange.py](Networking/netmiko_sendchange.py) mặc định chỉ in candidate commands. Phải thêm `--apply`, xác nhận target và nhập enable secret mới thực hiện thay đổi:

```bash
python Networking/netmiko_sendchange.py --host 10.10.88.112
python Networking/netmiko_sendchange.py --host 10.10.88.112 --apply
```

![](Images/Day27_Networking7.png)
![](Images/Day27_Networking8.png)

Production workflow cần pre-check, diff/candidate, approval, canary, post-check và rollback. `send_config_set()` trả output không chứng minh intent đã đạt; phải chạy verification command và đánh giá kết quả.

## Backup configuration

[backup.py](Networking/backup.py) tạo một file riêng cho mỗi host trong output directory, dùng atomic write và không đóng inventory file bên trong vòng lặp như code gốc.

```bash
python Networking/backup.py \
  --inventory Networking/backup.txt \
  --output-dir .local/network-backups
```

![](Images/Day27_Networking9.png)
![](Images/Day27_Networking10.png)

Backup network config có thể chứa password hash, community string, pre-shared key, certificate hoặc topology nhạy cảm. Encrypt at rest, hạn chế quyền, đặt retention và test restore. Chỉ commit bản đã sanitize.

## Paramiko và Netmiko

**Paramiko** là SSH library tổng quát. Default missing-host-key policy là reject; không dùng `AutoAddPolicy()` trong automation vì nó biến kết nối đầu tiên thành trust-on-first-use không được kiểm soát. Provision `known_hosts` trước hoặc xác minh fingerprint ngoài băng.

![](Images/Day27_Networking1.png)
![](Images/Day27_Networking2.png)

**Netmiko** xây trên Paramiko và xử lý prompt/config mode cho nhiều network platform. Dùng `device_type` đúng version/platform, timeout rõ ràng và context manager.

Các lựa chọn khác:

- NAPALM cho multi-vendor getters/config workflow.
- Nornir cho inventory/task orchestration trong Python.
- Scrapli cho CLI/NETCONF ecosystem.
- pyATS/Genie cho parsing và validation trong hệ Cisco.
- `ipaddress` trong Python standard library cho IPv4/IPv6; không cần `netaddr` cho mọi use case.
- CSV/JSON/YAML/database hoặc source of truth phù hợp hơn Excel cho automation data. `xlrd` không phải lựa chọn chung cho workbook hiện đại.

> `telnetlib` đã bị xóa khỏi Python standard library từ Python 3.13. Quan trọng hơn, Telnet truyền dữ liệu không mã hóa; không dùng cho management mới. Ưu tiên SSH hoặc model-driven secure API.

## Kiểm tra code

```bash
python -m compileall Networking
ruff check Networking
ruff format --check Networking
```

Không có thiết bị lab trong CI thì mock transport/parser và test validation/dry-run; integration test chạy trong EVE-NG/containerlab được cô lập.

## Tài nguyên

- [Netmiko documentation](https://ktbyers.github.io/netmiko/)
- [Paramiko documentation](https://docs.paramiko.org/)
- [Nornir documentation](https://nornir.readthedocs.io/en/latest/)
- [Python `telnetlib` removal](https://docs.python.org/3/library/telnetlib.html)

Phần Networking kết thúc tại đây. Tiếp theo: [Ngày 28 — DevOps và Cloud](day28.md).
