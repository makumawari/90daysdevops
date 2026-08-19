---
title: '#90DaysOfDevOps - SSH và Web Server - Ngày 18'
published: false
description: 90DaysOfDevOps - SSH và Web Server
tags: 'devops, 90daysofdevops, learning'
cover_image: null
canonical_url: null
id: 1048733
---

# SSH và Web Server

SSH cung cấp remote shell, file transfer và tunneling qua kết nối được mã hóa. Bài này thiết lập OpenSSH an toàn, sau đó tạo một web server lab.

## SSH căn bản

`sshd` thường lắng nghe TCP port 22, nhưng encryption không tự giải quyết mọi rủi ro: client vẫn phải xác minh host key, server phải được patch, account/credential phải được quản lý và network access phải giới hạn.

![](Images/Day18_Linux1.png)

Với Vagrant, `vagrant ssh` đã dùng key và port forwarding do Vagrant cấu hình. Không cần chuyển VM sang bridged network chỉ để học SSH:

```bash
vagrant ssh-config
```

Bridged mode làm VM xuất hiện trực tiếp trên LAN và tăng attack surface. Nếu dùng, chọn network tin cậy và firewall phù hợp. Ảnh thiết lập bridged adapter năm 2022:

![](Images/Day18_Linux2.png)

## Cài và kiểm tra OpenSSH Server

```bash
sudo apt update
sudo apt install openssh-server
sudo systemctl enable --now ssh
sudo systemctl status ssh
sudo ss -lntp | grep ':22'
```

Tên package đúng là `openssh-server` (lowercase). Ubuntu service unit là `ssh.service`; `sshd.service` có thể chỉ là alias hoặc không tồn tại tùy distribution.

![](Images/Day18_Linux3.png)

Nếu UFW đang active, giới hạn nguồn thay vì mở SSH cho toàn internet khi có thể:

```bash
sudo ufw status
sudo ufw allow from 192.168.1.0/24 to any port 22 proto tcp
```

## Host key và kết nối lần đầu

```bash
ssh user@server-ip
```

Khi client hỏi chấp nhận host key, đừng chọn “yes” chỉ vì IP trông quen. So sánh fingerprint qua kênh tin cậy:

```bash
sudo ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub
```

PuTTY vẫn dùng được trên Windows, nhưng Windows/macOS/Linux hiện đều phổ biến OpenSSH client tích hợp. Ảnh PuTTY dưới đây thuộc workflow năm 2022:

![](Images/Day18_Linux4.png)
![](Images/Day18_Linux5.png)
![](Images/Day18_Linux6.png)

## Key authentication

Tạo key Ed25519 trên client và đặt passphrase:

```bash
ssh-keygen -t ed25519 -a 100
ssh-copy-id user@server-ip
ssh user@server-ip
```

![](Images/Day18_Linux7.png)
![](Images/Day18_Linux8.png)
![](Images/Day18_Linux9.png)

Private key (`~/.ssh/id_ed25519`) không bao giờ được copy lên server hoặc commit. Public key được thêm vào `~/.ssh/authorized_keys`. Dùng `ssh-agent` để tránh nhập passphrase liên tục. Với tài khoản đặc quyền cao, cân nhắc hardware-backed FIDO2 key (`ed25519-sk`/`ecdsa-sk`) và MFA theo threat model.

### Hardening mà không tự khóa mình

Ubuntu hỗ trợ snippet trong `/etc/ssh/sshd_config.d/`. Trước khi tắt password, mở một SSH session thứ hai và xác nhận key login hoạt động.

```text
# /etc/ssh/sshd_config.d/90days-hardening.conf
PasswordAuthentication no
PermitRootLogin no
PubkeyAuthentication yes
```

Validate rồi reload:

```bash
sudo sshd -t
sudo systemctl reload ssh
sudo journalctl -fu ssh.service
```

Giữ session hiện tại mở cho tới khi session mới đăng nhập thành công. Trên production, thêm rate limiting/network ACL, centralized identity, short-lived certificates hoặc bastion khi phù hợp; key lâu dài nằm rải rác khó thu hồi.

## File transfer

```bash
scp local.txt user@server:/tmp/
sftp user@server
rsync -av --progress ./site/ user@server:/var/tmp/site/
```

`rsync` thường hiệu quả cho đồng bộ lặp lại; kiểm tra trailing slash và thử `--dry-run` trước khi thêm `--delete`.

## Web server lab

LAMP gồm Linux, Apache, MySQL/MariaDB và PHP. Đây vẫn là stack hợp lệ, nhưng không phải mặc định cho mọi ứng dụng; reverse proxy/container/managed database là các lựa chọn khác.

```bash
sudo apt install apache2
sudo systemctl enable --now apache2
curl -I http://127.0.0.1/
```

![](Images/Day18_Linux10.png)

Nếu cần PHP/MySQL cho lab:

```bash
sudo apt install mysql-server php libapache2-mod-php php-mysql
sudo systemctl restart apache2
```

Không expose database ra LAN/internet, dùng password ngẫu nhiên và không dùng credential ví dụ như `password`.

### Không để `phpinfo()` công khai

Bản gốc tạo `/var/www/html/90Days.php` chứa `phpinfo()`:

```php
<?php
phpinfo();
?>
```

![](Images/Day18_Linux11.png)
![](Images/Day18_Linux12.png)

Trang này có thể lộ module, path và cấu hình nhạy cảm. Chỉ dùng tạm trên loopback/lab rồi xóa ngay:

```bash
sudo rm -- /var/www/html/90Days.php
```

### WordPress

Tutorial Ubuntu 18.04 liên kết trong bản 2022 đã lỗi thời. Nếu thực hành WordPress năm 2026:

- Dùng [tài liệu WordPress chính thức](https://developer.wordpress.org/advanced-administration/before-install/howto-install/) và phiên bản Ubuntu/PHP được support.
- Bắt buộc HTTPS nếu có người dùng thật; tự động cấp/renew certificate.
- Không cấp `GRANT ALL` rộng hơn database cần thiết; dùng riêng DB user và secret manager.
- Cập nhật core/plugin/theme, backup và test restore; loại plugin không duy trì.
- Không dùng `curl | sh`, archive hoặc container image không xác minh nguồn/checksum.

## Tài nguyên

- [Ubuntu OpenSSH Server](https://documentation.ubuntu.com/server/how-to/security/openssh-server/)
- [OpenSSH manuals](https://www.openssh.com/manual.html)
- [Apache HTTP Server documentation](https://httpd.apache.org/docs/)
- [WordPress installation](https://developer.wordpress.org/advanced-administration/before-install/howto-install/)

Tiếp theo: Bash scripting ở [Ngày 19](day19.md).
