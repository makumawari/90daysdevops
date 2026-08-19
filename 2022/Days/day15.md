---
title: '#90DaysOfDevOps - Các Linux command thiết yếu - Ngày 15'
published: false
description: 90DaysOfDevOps - Các Linux command thiết yếu
tags: 'devops, 90daysofdevops, learning'
cover_image: null
canonical_url: null
id: 1048834
---

# Các Linux command thiết yếu

Từ thư mục Vagrant project, chạy `vagrant ssh` để vào VM. Bài này tập trung vào command line—công cụ làm việc chính trên Linux server không có GUI.

![](Images/Day15_Linux1.png)

> **Nguyên tắc an toàn:** luôn kiểm tra working directory và target trước lệnh thay đổi/xóa dữ liệu. Không chạy command chưa hiểu với `sudo`, không copy-paste pipeline từ internet vào production.

## Tự tra cứu

```bash
man man
man ls
ls --help
type -a ls
```

`man` mở manual page; nhấn `q` để thoát. `type` cho biết tên đang trỏ tới binary, builtin, function hay alias.

![](Images/Day15_Linux2.png)
![](Images/Day15_Linux3.png)

## Quyền quản trị

`sudo command` chạy **command cụ thể** với identity được policy cho phép, mặc định thường là `root`; nó không hoàn toàn tương đương “Run as administrator”. Ưu tiên quyền tối thiểu.

```bash
sudo apt update
sudo -i       # login shell của root, chỉ khi thực sự cần
exit
```

Không khuyến nghị `sudo su` và không nên ở root shell lâu. `sudo` thường hỏi password của user hiện tại, không phải “root password”.

![](Images/Day15_Linux4.png)
![](Images/Day15_Linux5.png)

## Điều hướng và quản lý file

```bash
clear                     # xóa phần hiển thị terminal
pwd                       # in working directory
mkdir -p Day15/lab        # tạo directory, gồm cả parent
cd Day15                  # chuyển directory
cd ..                     # lên parent
touch notes.txt           # tạo file rỗng/cập nhật timestamp
ls -lah                   # liệt kê, gồm hidden file
cp notes.txt notes.bak    # copy
mv notes.bak archive.txt  # move hoặc rename
rmdir empty-dir           # chỉ xóa directory rỗng
rm -- archive.txt         # xóa file
```

![](Images/Day15_Linux6.png)
![](Images/Day15_Linux7.png)
![](Images/Day15_Linux8.png)
![](Images/Day15_Linux9.png)
![](Images/Day15_Linux10.png)
![](Images/Day15_Linux11.png)
![](Images/Day15_Linux12.png)
![](Images/Day15_Linux14.png)
![](Images/Day15_Linux15.png)
![](Images/Day15_Linux16.png)
![](Images/Day15_Linux17.png)

`rm -rf` có thể xóa cây directory mà không hỏi. Trước khi dùng, kiểm tra target bằng `pwd`, `ls -- "$target"` và quote variable. Không bao giờ thử ví dụ `sudo rm -rf /`; nó có thể phá hủy hệ thống và dữ liệu.

## Tìm kiếm và đọc nội dung

```bash
printf '%s\n' 'Hello #90DaysOfDevOps' > notes.txt
printf '%s\n' 'Commands are fun!' >> notes.txt
cat notes.txt
less notes.txt
grep -nF '#90DaysOfDevOps' notes.txt
find . -type f -name 'notes.txt'
```

Không cần viết `cat file | grep pattern`; `grep pattern file` ngắn và tránh một process. Dùng `find` để tìm theo filesystem hiện tại. `locate`/`plocate` dựa trên database có thể chưa cập nhật; trên Ubuntu hiện đại package thường là `plocate`, không nên mặc định dùng `mlocate` như bản 2022.

![](Images/Day15_Linux13.png)
![](Images/Day15_Linux18.png)
![](Images/Day15_Linux19.png)
![](Images/Day15_Linux20.png)

## History

```bash
history
history | grep 'apt'
```

`Ctrl+R` tìm ngược trong history; `Ctrl+C` hủy command đang nhập/chạy. History không phải audit log đáng tin cậy: user có thể sửa/xóa và command chạy qua automation không nhất thiết xuất hiện. Không đặt password/token trực tiếp trên command line vì có thể lộ qua history hoặc process listing.

Muốn hiển thị timestamp trong Bash session:

```bash
export HISTTIMEFORMAT='%F %T '
```

Đặt cấu hình interactive Bash trong `~/.bashrc` trên Ubuntu; `.bash_profile` chỉ được đọc bởi login shell và không phải lựa chọn mặc định cho mọi terminal.

![](Images/Day15_Linux21.png)

## User và group

Trên Ubuntu, `adduser` thân thiện hơn cho thao tác thủ công; `useradd` là low-level utility phù hợp automation khi cung cấp đầy đủ option.

```bash
sudo adduser newuser
sudo groupadd devops
sudo usermod -aG devops newuser
sudo passwd newuser
id newuser
```

Bản gốc thiếu username trong `sudo usermod -a -G DevOps`; cú pháp đúng là `usermod -aG GROUP USER`. Việc thêm user vào group `sudo` cấp quyền rất lớn và phải tuân theo least privilege.

![](Images/Day15_Linux22.png)
![](Images/Day15_Linux23.png)
![](Images/Day15_Linux24.png)

## Permission và ownership

Ba quyền cơ bản là read (`r=4`), write (`w=2`) và execute (`x=1`), áp dụng lần lượt cho owner, group và others.

```text
0 ---   1 --x   2 -w-   3 -wx
4 r--   5 r-x   6 rw-   7 rwx
```

```bash
ls -l notes.txt
chmod 640 notes.txt
chmod u+x script.sh
sudo chown newuser:devops notes.txt
```

Không dùng `777` như cách “sửa nhanh” permission. Trên directory, `x` nghĩa là có thể traverse; semantics khác file. Tránh `chmod -R`/`chown -R` nếu chưa kiểm tra cây target và symlink behavior.

![](Images/Day15_Linux25.png)
![](Images/Day15_Linux26.png)
![](Images/Day15_Linux27.png)

## Xử lý text và pipeline

```bash
who | awk '{print $1}'
cut -d: -f1 /etc/passwd | sort -u
printf '%s\0' file1 file2 | xargs -0 -n1 printf 'file: %s\n'
```

`awk` xử lý record/field; `cut` tách field; `xargs` biến standard input thành argument. Với filename, ưu tiên delimiter NUL (`find ... -print0 | xargs -0`) để xử lý đúng khoảng trắng và newline. Khi command hỗ trợ đọc stdin trực tiếp, không cần `xargs`.

![](Images/Day15_Linux28.png)
![](Images/Day15_Linux29.png)
![](Images/Day15_Linux30.png)
![](Images/Day15_Linux31.png)

## Tài nguyên

- [GNU Coreutils manual](https://www.gnu.org/software/coreutils/manual/coreutils.html)
- [Ubuntu command-line tutorial](https://ubuntu.com/tutorials/command-line-for-beginners)
- [Linux man-pages](https://www.kernel.org/doc/man-pages/)

Tiếp theo: quản lý package, filesystem và storage ở [Ngày 16](day16.md).
