---
title: '#90DaysOfDevOps - Thiết lập development workstation - Ngày 20'
published: false
description: 90DaysOfDevOps - Thiết lập development workstation
tags: 'devops, 90daysofdevops, learning'
cover_image: null
canonical_url: null
id: 1048734
---

# Thiết lập development workstation

Bài này tùy biến Linux **desktop/workstation**, không phải hardening baseline cho server. Workstation tốt cần reproducible, patchable và bảo vệ credential; giao diện đẹp chỉ là phần phụ.

Video và ảnh dưới đây ghi lại Ubuntu/GNOME năm 2022, nên menu và theme có thể khác trên Ubuntu 26.04:

[![Mở video YouTube năm 2022](Images/Day20_YouTube.png)](https://youtu.be/jeEslAtHfKc)

![](Images/Day20_Linux1.png)
![](Images/Day20_Linux2.png)

## Dotfiles

Dotfiles là file/directory bắt đầu bằng `.`, thường lưu cấu hình theo user, ví dụ:

- `~/.bashrc`: cấu hình interactive Bash.
- `~/.zshrc`: cấu hình interactive Zsh.
- `~/.config/`: chuẩn XDG cho nhiều ứng dụng.
- `~/.ssh/config`: cấu hình SSH client—có thể chứa hostname/username nhưng không được chứa private key/token.

![](Images/Day20_Linux3.png)

Nên quản lý dotfiles bằng Git repository riêng, nhưng:

- Không commit secret, private key, cloud credential, kubeconfig có token hoặc shell history.
- Dùng bootstrap script idempotent; kiểm tra diff trước khi symlink/overwrite.
- Tách cấu hình work/personal và OS-specific.
- Pin version/plugin commit khi cần reproducibility; update có kiểm soát.
- Dùng secret manager hoặc OS keychain cho secret.

Public dotfiles là code của người khác: đọc trước khi chạy, đặc biệt các install script và alias ghi đè command.

## Zsh

Zsh có completion, globbing và customization phong phú. Không có quy tắc Zsh luôn “nhanh hơn Bash”; tốc độ phụ thuộc startup files, plugin và workload.

```bash
sudo apt update
sudo apt install zsh
zsh --version
chsh -s "$(command -v zsh)"
```

Đăng xuất/đăng nhập lại. Kiểm tra:

```bash
printf '%s\n' "$SHELL"
getent passwd "$USER" | cut -d: -f7
```

Bản gốc dùng `which $SHELL`, lệnh này tìm binary dựa trên giá trị đã expand và không phải cách rõ ràng để in login shell.

![](Images/Day20_Linux4.png)
![](Images/Day20_Linux5.png)
![](Images/Day20_Linux6.png)

## Oh My Zsh và plugin supply chain

Oh My Zsh vẫn là framework phổ biến, nhưng không bắt buộc. Command cũ:

```bash
sh -c "$(curl -fsSL https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh)"
```

download rồi thực thi code remote ngay lập tức. Cách kiểm soát hơn:

```bash
curl -fsSLo /tmp/ohmyzsh-install.sh \
  https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh
less /tmp/ohmyzsh-install.sh
sh /tmp/ohmyzsh-install.sh
```

Tốt hơn nữa, pin một release/commit đã review và xác minh checksum/signature nếu upstream cung cấp. Rủi ro tương tự áp dụng cho mọi plugin/theme.

![](Images/Day20_Linux7.png)

Cài plugin theo tài liệu upstream và thêm vào `.zshrc`:

```zsh
plugins=(git zsh-autosuggestions zsh-syntax-highlighting)
```

Đừng cài quá nhiều plugin: chúng làm shell startup chậm, tăng attack surface và có thể thay đổi command behavior. Đo startup khi cần:

```bash
time zsh -i -c exit
```

## GNOME Extensions và theme

Các extension năm 2022 gồm Caffeine, CPU Power Manager, Dash to Dock, Desktop Icons và User Themes. Compatibility phụ thuộc GNOME Shell version; chỉ cài extension hỗ trợ đúng phiên bản, xem source/permission và gỡ extension không còn duy trì.

[GNOME Extensions](https://extensions.gnome.org/) và [Dracula Theme](https://draculatheme.com/) vẫn là nguồn tham khảo, không phải yêu cầu của khóa học.

![](Images/Day20_Linux8.png)

## Tooling workstation năm 2026

Không nên copy một danh sách package cố định từ năm 2022. Hãy bắt đầu tối thiểu và cài theo công việc:

- Git, OpenSSH, terminal multiplexer (`tmux`) và editor/IDE.
- Container tooling theo chuẩn công ty: Docker Engine/Desktop, Podman hoặc compatible runtime; không cài đồng thời nhiều package Docker từ nguồn khác nhau.
- Cloud CLI, Terraform/OpenTofu, Packer, kubectl/Helm chỉ khi dùng; pin version theo project.
- Password manager, disk encryption, screen lock, OS auto-update và endpoint protection theo policy.
- Tool version manager như `mise`/`asdf` có thể hữu ích, nhưng phải đánh giá trust model và pin version.

Ưu tiên package repository chính thức, checksum/signature, SBOM/provenance khi có, và script có thể tái tạo workstation. Tránh để personal access token trong dotfiles hoặc environment global.

## Checklist

```text
[ ] OS và browser được patch
[ ] Full-disk encryption + screen lock
[ ] Password manager và MFA/FIDO2
[ ] SSH key có passphrase; key riêng cho từng trust boundary
[ ] Git identity/signing theo policy
[ ] Secret không nằm trong dotfiles/history
[ ] Tool version được pin theo project
[ ] Backup có kiểm thử restore
[ ] Bootstrap thay đổi có thể review và rollback
```

## Tài nguyên

- [Zsh documentation](https://zsh.sourceforge.io/Doc/)
- [Oh My Zsh](https://ohmyz.sh/)
- [XDG Base Directory Specification](https://specifications.freedesktop.org/basedir-spec/latest/)
- [GNOME Extensions](https://extensions.gnome.org/)

Phần Linux kết thúc tại đây. Phần tiếp theo của lộ trình sẽ bắt đầu với kiến thức Networking ở Ngày 21.
