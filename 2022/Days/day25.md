---
title: '#90DaysOfDevOps - Python cho Network Automation và môi trường lab - Ngày 25'
published: false
description: 90DaysOfDevOps - Python cho Network Automation
tags: 'devops, 90daysofdevops, learning'
cover_image: null
canonical_url: null
id: 1049038
---

# Python cho Network Automation và môi trường lab

Python được sử dụng rộng rãi trong network automation nhờ cú pháp dễ đọc, hệ sinh thái library và SDK của vendor. Đây không phải lựa chọn duy nhất: Ansible, Go, controller API và declarative tooling đều có vai trò. Chọn công cụ theo interface của thiết bị, quy mô, team skill và yêu cầu vận hành.

```python
print("hello world")
```

## Python environment hiện hành

Không cài package automation trực tiếp vào system Python. Tạo virtual environment và lưu dependency metadata:

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate          # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install netmiko
```

Trong project thật, pin dependency bằng lock file/tool được team chọn, chạy vulnerability scan và review transitive dependencies. PyPI package là code chạy trên máy bạn; kiểm tra publisher, source repository và release history trước khi cài.

Tooling nên có:

```bash
python -m compileall Networking
ruff check Networking
ruff format --check Networking
pytest
```

## Từ script tới intent-based automation

- **CLI automation:** Netmiko/Paramiko/Scrapli điều khiển thiết bị qua SSH; cần parser, prompt handling và validation.
- **Model-driven API:** NETCONF/RESTCONF/gNMI/OpenConfig trả structured data, dễ kiểm tra schema hơn CLI text.
- **Controller/SDN:** thay đổi intent/policy ở controller thay vì đăng nhập từng device.
- **Orchestration:** phối hợp network, cloud, Kubernetes, DNS, load balancer và application rollout.

Desired state không có nghĩa controller luôn tự biết điều đúng. Source of truth, reconciliation, conflict policy và human ownership vẫn cần rõ ràng.

## Chọn lab

Các lựa chọn phổ biến gồm EVE-NG, GNS3, Cisco Modeling Labs, containerlab và lab do vendor/cloud cung cấp. Bài gốc dùng EVE-NG Community trong VMware Workstation; ảnh và UI dưới đây thuộc năm 2022.

![](Images/Day25_Networking1.png)

Trước khi cài:

- Kiểm tra [system requirements và installation guide chính thức của EVE-NG](https://www.eve-ng.net/index.php/documentation/installation/system-requirement/).
- Xác minh CPU architecture và nested virtualization. Nhiều network image là `x86_64` và không chạy native trên Apple Silicon/ARM.
- Không tắt Hyper-V/WSL2 bằng `bcdedit` chỉ theo tutorial cũ. Việc tương thích thay đổi theo Windows, hypervisor và hardware; dùng tài liệu hiện hành, backup và hiểu ảnh hưởng bảo mật trước khi đổi boot configuration.
- Cấp CPU/RAM theo topology và image; con số 4 CPU/8 GB năm 2022 không phù hợp mọi lab.
- Tách management network của lab khỏi LAN/production; không expose web UI, SSH hoặc device management ra internet.

## Import appliance lịch sử

Workflow năm 2022 tải OVF, import vào VMware Workstation, bật nested virtualization rồi cấu hình hostname, DNS và static IP.

![](Images/Day25_Networking2.png)
![](Images/Day25_Networking3.png)
![](Images/Day25_Networking4.png)
![](Images/Day25_Networking5.png)
![](Images/Day25_Networking6.png)
![](Images/Day25_Networking7.png)
![](Images/Day25_Networking8.png)
![](Images/Day25_Networking9.png)
![](Images/Day25_Networking10.png)
![](Images/Day25_Networking11.png)
![](Images/Day25_Networking12.png)

Default credential như `root/eve` hoặc `admin/eve` phải được đổi ngay nếu appliance hiện tại còn sử dụng. Dùng password manager, SSH key và firewall. Không tái sử dụng credential của lab ở hệ thống khác.

## Lab checklist

```text
[ ] Image/appliance lấy từ nguồn chính thức và checksum đã xác minh
[ ] Có license hợp lệ cho từng network OS image
[ ] Management interface chỉ reachable từ trusted host/network
[ ] Default credential đã đổi; SSH host key được xác minh
[ ] Snapshot/backup trước thay đổi lớn
[ ] IP plan và topology được lưu trong Git nhưng không chứa secret
[ ] Lab có thể bị xóa và dựng lại
```

## Tài nguyên

- [Python venv](https://docs.python.org/3/library/venv.html)
- [PyPA packaging guide](https://packaging.python.org/en/latest/tutorials/installing-packages/)
- [EVE-NG documentation](https://www.eve-ng.net/index.php/documentation/)
- [containerlab documentation](https://containerlab.dev/)
- [Netmiko documentation](https://ktbyers.github.io/netmiko/)

Tiếp theo: [Ngày 26 — Xây dựng topology lab](day26.md).
