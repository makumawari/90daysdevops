---
title: '#90DaysOfDevOps - Bức tranh tổng quan: DevOps và Linux - Ngày 14'
published: false
description: 90DaysOfDevOps - Bức tranh tổng quan DevOps và Linux
tags: 'devops, 90daysofdevops, learning'
cover_image: null
canonical_url: null
id: 1049033
---

# Bức tranh tổng quan: DevOps và Linux

Linux và DevOps cùng coi trọng khả năng tùy biến, tự động hóa và mở rộng. Phần lớn công cụ cloud native, container, orchestration và infrastructure automation chạy tốt nhất hoặc xuất phát từ Linux, nên kỹ năng Linux là nền tảng quan trọng cho DevOps, SRE và Platform Engineering.

Điều này không có nghĩa mọi workload đều là Linux: Windows Server, PowerShell và hệ sinh thái Microsoft vẫn quan trọng. Hãy chọn hệ điều hành theo workload, support model và yêu cầu tổ chức, không theo định kiến.

## Chọn môi trường lab năm 2026

Bản năm 2022 dùng Ubuntu Desktop 20.04 trong VirtualBox/Vagrant. Tại tháng 8/2026:

- Ubuntu **26.04 LTS** là LTS mới nhất, được standard support đến năm 2031.
- Ubuntu **24.04 LTS** vẫn được support và hiện có Vagrant box/provider compatibility trưởng thành hơn; đây là lựa chọn mặc định hợp lý cho bài lab.
- Windows có thể dùng WSL 2 hoặc VM. macOS/Windows/Linux đều có thể dùng Vagrant với provider tương thích.
- Apple Silicon cần box `arm64`; không thể mặc định dùng box `amd64`. Vagrant 2.4+ hỗ trợ metadata architecture và tự chọn box phù hợp nếu publisher cung cấp.
- Container là lựa chọn nhẹ cho command-line lab, nhưng không thay thế VM khi cần học boot, kernel, block device, systemd hoặc network isolation đầy đủ.

Không cần cài Linux làm daily driver để học. Một VM disposable, WSL 2 hoặc cloud sandbox đều đủ; tránh thay đổi máy chính nếu chưa có backup.

## Vagrant và provider

Vagrant quản lý lifecycle của development environment bằng code. Nó cần một provider như VirtualBox, VMware hoặc Hyper-V; box là artifact riêng theo provider và architecture.

Cài Vagrant và provider theo tài liệu chính thức, sau đó kiểm tra:

```bash
vagrant --version
VBoxManage --version
```

HashiCorp hiện dùng `bento/ubuntu-24.04` trong tutorial chính thức. Ví dụ Vagrantfile tối giản:

```ruby
Vagrant.configure("2") do |config|
  config.vm.box = "bento/ubuntu-24.04"

  config.vm.provider "virtualbox" do |vb|
    vb.memory = 4096
    vb.cpus = 2
  end
end
```

Chọn CPU/RAM theo tài nguyên máy host. Ubuntu Desktop 26.04 khuyến nghị ít nhất 6 GB RAM; Ubuntu Server cần ít hơn. Bài command-line này phù hợp với Server image và 2–4 GB RAM hơn Desktop 8 GB.

> [VAGRANTFILE tiếng Việt](Linux/VAGRANTFILE) đã dùng `bento/ubuntu-24.04`. VAGRANTFILE gốc với third-party box `chenhan/ubuntu-desktop-20.04` vẫn được giữ trong [English source](../EN/days/Linux/VAGRANTFILE) để đối chiếu lịch sử.

![](Images/Day14_Linux1.png)

## Tạo và truy cập VM

Trong thư mục chứa `Vagrantfile`:

```bash
vagrant validate
vagrant up --provider=virtualbox
vagrant ssh
```

![](Images/Day14_Linux2.png)
![](Images/Day14_Linux3.png)

Vagrant tải box, tạo VM, cấu hình provider và chạy provisioner nếu có. `vagrant ssh` dùng SSH key do Vagrant quản lý; không nên dựa vào username/password mặc định. Xem cấu hình kết nối thực tế bằng:

```bash
vagrant ssh-config
```

VirtualBox thường dùng NAT mặc định. NAT đủ để VM truy cập internet; host-only hoặc forwarded port phù hợp hơn bridged networking cho nhiều bài lab vì giảm phạm vi VM xuất hiện trên LAN.

Các lệnh lifecycle hữu ích:

```bash
vagrant status
vagrant suspend
vagrant halt
vagrant destroy
```

`vagrant destroy` xóa VM và dữ liệu nằm trong virtual disk, nên chỉ dùng với lab disposable hoặc sau khi đã backup dữ liệu cần giữ.

Ảnh console và credential `vagrant/vagrant` dưới đây thuộc box năm 2022; box hiện đại thường dùng key authentication và có thể không cho password login.

![](Images/Day14_Linux4.png)

## Tài nguyên

- [Vagrant Get Started](https://developer.hashicorp.com/vagrant/tutorials/get-started)
- [Vagrant boxes và architecture](https://developer.hashicorp.com/vagrant/docs/boxes)
- [Ubuntu release list](https://ubuntu.com/project/docs/release-team/list-of-releases/)
- [Ubuntu Server tutorials](https://documentation.ubuntu.com/server/tutorial/)

Ngày mai, ta thực hành các command Linux thường dùng tại [Ngày 15](day15.md).
