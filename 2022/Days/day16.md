---
title: '#90DaysOfDevOps - Quản lý Linux, filesystem và storage - Ngày 16'
published: false
description: '90DaysOfDevOps - Quản lý Linux, filesystem và storage'
tags: 'devops, 90daysofdevops, learning'
cover_image: null
canonical_url: null
id: 1048702
---

# Quản lý Linux, filesystem và storage

Sau khi tạo lab ở [Ngày 14](day14.md) và học command ở [Ngày 15](day15.md), hôm nay ta quản lý package, hiểu Filesystem Hierarchy và thực hành storage.

## Quản lý Ubuntu và software

`apt update` chỉ tải metadata package; nó **không cài bản cập nhật** như bản gốc diễn đạt. Quy trình thường dùng:

```bash
sudo apt update
apt list --upgradable
sudo apt upgrade
```

Với server production, đọc changelog, test ở môi trường thấp hơn, có maintenance/rollback plan và reboot khi kernel/library yêu cầu; không tự động coi mọi upgrade là không rủi ro.

![](Images/Day16_Linux1.png)

Cài, kiểm tra và gỡ package demo:

```bash
sudo apt install figlet
figlet '#90DaysOfDevOps'
sudo apt remove figlet
sudo apt autoremove
```

![](Images/Day16_Linux2.png)
![](Images/Day16_Linux3.png)
![](Images/Day16_Linux4.png)
![](Images/Day16_Linux5.png)

### Third-party repository an toàn

Ảnh năm 2022 minh họa thêm HashiCorp repository bằng cách quản lý key cũ:

![](Images/Day16_Linux6.png)
![](Images/Day16_Linux7.png)

`apt-key` đã deprecated. Hiện nay cần:

1. Chỉ lấy key qua HTTPS từ vendor chính thức.
2. Lưu key riêng trong `/etc/apt/keyrings/`.
3. Dùng `signed-by=`/`Signed-By:` để giới hạn key cho đúng repository.
4. Dùng hướng dẫn chính thức của vendor vì URL, distribution và key có thể đổi.
5. Cân nhắc pin version và xác minh provenance; third-party repository có quyền cung cấp code chạy với đặc quyền hệ thống.

Ubuntu còn có Snap; container image, language package manager và binary download phục vụ use case khác nhau. Không trộn package source tùy tiện vì sẽ khó patch và audit.

## Filesystem Hierarchy

Linux có một cây filesystem bắt đầu tại `/`; device/partition được mount vào các điểm trong cây. Các directory quan trọng:

- `/boot`: bootloader, kernel và initramfs cần cho quá trình boot.
- `/dev`: device nodes do kernel/udev cung cấp; tên disk không luôn là `sda`—NVMe thường là `nvme0n1`, virtio có thể là `vda`.
- `/etc`: system-wide configuration.
- `/home`: home directory của user thường.
- `/root`: home directory của user `root`.
- `/run`: runtime state từ lần boot hiện tại; thường là tmpfs.
- `/tmp`: temporary files; lifecycle phụ thuộc hệ thống.
- `/var`: dữ liệu thay đổi như log, spool, cache và application state; không chỉ chứa log.
- `/usr`: phần lớn user-space programs, libraries và read-only shareable data.
- `/usr/local`: software do administrator cài ngoài distribution package manager.
- `/opt`: add-on application packages.
- `/mnt`: mount point tạm do administrator quản lý.
- `/media`: mount point cho removable media.
- `/proc`: pseudo-filesystem cung cấp process/kernel view, không giống `/dev`.
- `/sys`: pseudo-filesystem biểu diễn device/kernel objects.

Trên distribution hiện đại, `/bin`, `/sbin` và `/lib*` thường là symlink vào `/usr` theo merged-`/usr`; giải thích “`/sbin` là sudo bin” trong bản gốc là sai. `sbin` có nguồn gốc lịch sử là system binaries, không phải viết tắt của `sudo`.

![](Images/Day16_Linux8.png)
![](Images/Day16_Linux9.png)
![](Images/Day16_Linux10.png)
![](Images/Day16_Linux11.png)
![](Images/Day16_Linux12.png)
![](Images/Day16_Linux13.png)
![](Images/Day16_Linux14.png)
![](Images/Day16_Linux15.png)
![](Images/Day16_Linux16.png)
![](Images/Day16_Linux17.png)
![](Images/Day16_Linux18.png)
![](Images/Day16_Linux19.png)
![](Images/Day16_Linux20.png)
![](Images/Day16_Linux21.png)
![](Images/Day16_Linux22.png)
![](Images/Day16_Linux23.png)
![](Images/Day16_Linux24.png)

## Storage

Các command đọc trạng thái an toàn:

```bash
lsblk -f
findmnt
df -hT
du -sh /var/* 2>/dev/null
sudo blkid
```

![](Images/Day16_Linux25.png)
![](Images/Day16_Linux26.png)

### Format và mount một disk lab

`mkfs` phá hủy filesystem/data hiện có. Không được đoán device name. Trước tiên đối chiếu `lsblk -f`, serial/size và đảm bảo đây là disk lab disposable.

```bash
# Ví dụ CHỈ dành cho disk lab đã xác nhận là /dev/sdb1
sudo mkfs.ext4 /dev/sdb1
sudo mkdir -p /mnt/newdisk
sudo mount /dev/sdb1 /mnt/newdisk
findmnt /mnt/newdisk
sudo umount /mnt/newdisk
```

Bản gốc format toàn bộ `/dev/sdb` nhưng mount cùng path tương đối `newdisk`; bản này dùng partition `/dev/sdb1` và mount point tuyệt đối để rõ ràng. Production thường cần partition table, LVM, encryption, RAID hoặc cloud volume workflow trước `mkfs`.

### Persistent mount với `/etc/fstab`

Không dùng `/dev/sdb1` trong `fstab` nếu tên device có thể đổi; lấy UUID:

```bash
sudo blkid /dev/sdb1
```

Ví dụ:

```fstab
UUID=<uuid-thực-tế> /mnt/newdisk ext4 defaults,nofail 0 2
```

Sau khi backup `/etc/fstab` và sửa cẩn thận:

```bash
sudo mount -a
findmnt --verify
```

Một dòng `fstab` sai có thể làm boot thất bại hoặc rơi vào emergency mode. Luôn giữ console/recovery access khi thay đổi remote server.

## Tài nguyên

- [Filesystem Hierarchy Standard](https://refspecs.linuxfoundation.org/fhs.shtml)
- [Ubuntu package management](https://documentation.ubuntu.com/server/how-to/software/package-management/)
- [`lsblk` manual](https://man7.org/linux/man-pages/man8/lsblk.8.html)
- [`fstab` manual](https://man7.org/linux/man-pages/man5/fstab.5.html)

Tiếp theo là text editor tại [Ngày 17](day17.md).
