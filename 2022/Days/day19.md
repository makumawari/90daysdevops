---
title: '#90DaysOfDevOps - Tự động hóa bằng Bash script - Ngày 19'
published: false
description: 90DaysOfDevOps - Tự động hóa bằng Bash script
tags: 'devops, 90daysofdevops, learning'
cover_image: null
canonical_url: null
id: 1048774
---

# Tự động hóa bằng Bash script

Bash là **Bourne Again Shell**. Shell script hữu ích cho glue code, bootstrap, CI step và task vận hành nhỏ. Với workflow lớn hoặc state phức tạp, nên cân nhắc configuration management, workflow engine hoặc ngôn ngữ có type/test/tooling phù hợp hơn. Script quan trọng vẫn cần code review, test, observability và owner rõ ràng.

## Script đầu tiên

```bash
touch 90DaysOfDevOps.sh
nano 90DaysOfDevOps.sh
```

Shebang portable khi Bash nằm trong `PATH`:

```bash
#!/usr/bin/env bash
```

`#!/bin/bash` phù hợp khi deployment target đảm bảo path đó. Bản gốc dùng `#!/usr/bin/bash`, không tồn tại trên mọi distribution. Kiểm tra bằng `command -v bash` thay vì dựa vào `which`.

Ví dụ idempotent hơn bản năm 2022:

```bash
#!/usr/bin/env bash
set -Eeuo pipefail

readonly workdir='90DaysOfDevOps'
mkdir -p -- "$workdir"
touch -- "$workdir/Day19"
ls -la -- "$workdir"
```

`mkdir -p` cho phép chạy lại. Quote variable và dùng `--` trước path để tránh whitespace/globbing hoặc tên bắt đầu bằng `-`. `set -Eeuo pipefail` hữu ích cho nhiều automation script nhưng không phải phép màu; cần hiểu error semantics của conditional, pipeline, subshell và command substitution.

Cấp execute permission rồi chạy:

```bash
chmod u+x 90DaysOfDevOps.sh
./90DaysOfDevOps.sh
```

![](Images/Day19_Linux1.png)
![](Images/Day19_Linux2.png)
![](Images/Day19_Linux3.png)
![](Images/Day19_Linux4.png)

## Variables và input

Không có khoảng trắng quanh dấu `=`:

```bash
readonly challenge='#90DaysOfDevOps'
printf 'Welcome to %s\n' "$challenge"
```

Phải quote giá trị bắt đầu bằng `#`; dòng gốc `ChallengeName=#90DaysOfDevOps` gán chuỗi rỗng vì phần sau `#` bị Bash coi là comment.

Đọc input:

```bash
read -r -p 'Tên của bạn: ' name
printf 'Xin chào %s\n' "$name"
```

`read -r` không xử lý backslash như escape. Với password, `read -r -s` chỉ ẩn terminal echo; secret vẫn nằm trong memory và có thể bị lộ nếu debug/log không cẩn thận.

![](Images/Day19_Linux5.png)
![](Images/Day19_Linux6.png)

## Conditionals

```bash
#!/usr/bin/env bash
set -Eeuo pipefail

readonly total_days=90
read -r -p 'Số ngày đã hoàn thành: ' days_completed

if [[ ! "$days_completed" =~ ^[0-9]+$ ]]; then
  printf 'Vui lòng nhập số nguyên không âm.\n' >&2
  exit 2
elif (( days_completed == total_days )); then
  printf 'Bạn đã hoàn thành, chúc mừng!\n'
elif (( days_completed < total_days )); then
  printf 'Tiếp tục nhé, bạn đang làm rất tốt.\n'
else
  printf 'Số ngày không thể lớn hơn %d.\n' "$total_days" >&2
  exit 2
fi
```

Với arithmetic trong Bash, `(( ... ))` rõ hơn `[ "$a" -eq "$b" ]`. Các operator test số truyền thống gồm `-eq`, `-ne`, `-gt`, `-ge`, `-lt`, `-le`.

File tests thường gặp:

```bash
file='90DaysOfDevOps.txt'
if [[ -f "$file" ]]; then
  printf '%s là regular file\n' "$file"
elif [[ -d "$file" ]]; then
  printf '%s là directory\n' "$file"
else
  printf '%s không tồn tại hoặc là loại khác\n' "$file"
fi
```

`-e`: tồn tại; `-f`: regular file; `-d`: directory; `-r`/`-w`/`-x`: quyền effective; `-s`: size lớn hơn 0. Bản gốc mô tả `-g` là “group id set”; chính xác hơn, `-g` kiểm tra set-group-ID bit.

![](Images/Day19_Linux7.png)
![](Images/Day19_Linux8.png)

## Arguments

`$0` là tên script, `$1...` là positional arguments, `$#` là số argument, `"$@"` giữ nguyên danh sách argument. Validate trước khi dùng:

```bash
if (( $# != 1 )); then
  printf 'Usage: %s <username>\n' "$0" >&2
  exit 2
fi

readonly username=$1
if [[ ! "$username" =~ ^[a-z_][a-z0-9_-]*$ ]]; then
  printf 'Username không hợp lệ.\n' >&2
  exit 2
fi
```

![](Images/Day19_Linux9.png)
![](Images/Day19_Linux10.png)

## Bài toán tạo user: bản an toàn hơn

Ví dụ gốc truyền password bằng argument:

```bash
./create_user.sh 90DaysOfDevOps password
```

Cách này **không được dùng**, kể cả lab dùng chung: password có thể lộ trong shell history, process list, audit log và screenshot. Script tiếng Việt [create-user.sh](Linux/create-user.sh) đã được thay bằng phiên bản an toàn hơn; script gốc được giữ trong [English source](../EN/days/Linux/create-user.sh) để đối chiếu lịch sử. Kể cả bản mới cũng chỉ là lab, không phải hệ thống quản lý identity production.

Trên Ubuntu, có thể để `adduser` xử lý password tương tác:

```bash
#!/usr/bin/env bash
set -Eeuo pipefail

if (( $# != 1 )); then
  printf 'Usage: %s <username>\n' "$0" >&2
  exit 2
fi

readonly username=$1
if [[ ! "$username" =~ ^[a-z_][a-z0-9_-]*$ ]]; then
  printf 'Username không hợp lệ.\n' >&2
  exit 2
fi

if getent passwd "$username" >/dev/null; then
  printf 'User %s đã tồn tại.\n' "$username" >&2
  exit 1
fi

sudo adduser "$username"
printf 'Đã tạo user %s.\n' "$username"
```

![](Images/Day19_Linux11.png)
![](Images/Day19_Linux12.png)
![](Images/Day19_Linux14.png)
![](Images/Day19_Linux15.png)
![](Images/Day19_Linux16.png)

Trong production, user lifecycle thường thuộc centralized identity/IAM hoặc configuration management. Account phải có owner, approval, expiry/offboarding, least privilege và audit trail; một local script không giải quyết các yêu cầu đó.

## Kiểm tra script

```bash
bash -n 90DaysOfDevOps.sh       # syntax check
shellcheck 90DaysOfDevOps.sh    # static analysis
bash -x 90DaysOfDevOps.sh       # trace; không dùng khi có secret
```

Có thể dùng Bats hoặc framework test khác cho behavior. CI nên chạy `bash -n` và ShellCheck; test trong container/VM disposable nếu script thay đổi user, disk hoặc network.

## Tài nguyên

- [GNU Bash manual](https://www.gnu.org/software/bash/manual/)
- [ShellCheck](https://www.shellcheck.net/)
- [Google Shell Style Guide](https://google.github.io/styleguide/shellguide.html)
- [Bats testing](https://bats-core.readthedocs.io/)

Tiếp theo: thiết lập workstation và dotfiles tại [Ngày 20](day20.md).
