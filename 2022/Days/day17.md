---
title: '#90DaysOfDevOps - Text editor trong terminal: nano và Vim - Ngày 17'
published: false
description: 90DaysOfDevOps - Text editor trong terminal - nano và Vim
tags: 'devops, 90daysofdevops, learning'
cover_image: null
canonical_url: null
id: 1048703
---

# Text editor trong terminal: nano và Vim

Phần lớn Linux server không có GUI. Vì hệ thống và ứng dụng được điều khiển qua nhiều configuration file, bạn cần biết chỉnh sửa an toàn trong terminal. `nano` dễ bắt đầu; Vim/Neovim mạnh hơn khi thao tác lặp lại hoặc làm việc lâu dài.

Trước khi sửa file hệ thống:

```bash
sudo cp -a /etc/example.conf /etc/example.conf.bak
sudoedit /etc/example.conf
```

`sudoedit` mở bản tạm bằng editor của user rồi ghi lại với quyền phù hợp, giảm nhu cầu chạy toàn bộ editor dưới root. Kiểm tra syntax và reload service sau thay đổi; đừng restart mù quáng.

## nano

Mở hoặc tạo file:

```bash
nano 90DaysOfDevOps.txt
```

![](Images/Day17_Linux1.png)

Các phím tắt hiển thị ở cuối màn hình; ký hiệu `^` là `Ctrl`:

- `Ctrl+O`: ghi file, nhấn `Enter` xác nhận tên.
- `Ctrl+X`: thoát; nếu có thay đổi, nano hỏi có lưu hay không.
- `Ctrl+W`: tìm kiếm.
- `Ctrl+K` / `Ctrl+U`: cut/paste một dòng hoặc vùng đã chọn.

Kiểm tra kết quả:

```bash
ls -l 90DaysOfDevOps.txt
cat 90DaysOfDevOps.txt
```

![](Images/Day17_Linux2.png)

## Vim

`vi` thường có mặt trên Unix-like system, nhưng không đảm bảo đó là full Vim. Ubuntu có thể cài `vim`; Neovim là một lựa chọn hiện đại khác nhưng command cơ bản tương tự.

```bash
vim 90DaysOfDevOps.txt
```

Vim là modal editor:

- **Normal mode:** điều hướng và command chỉnh sửa; nhấn `Esc` để trở lại.
- **Insert mode:** nhấn `i` để nhập text.
- **Visual mode:** nhấn `v` để chọn.
- **Command-line mode:** từ Normal mode, nhấn `:`.

Thoát/lưu:

```vim
:q      " thoát nếu không có thay đổi
:q!     " bỏ thay đổi và thoát
:w      " lưu
:wq     " lưu rồi thoát
```

![](Images/Day17_Linux3.png)
![](Images/Day17_Linux4.png)
![](Images/Day17_Linux5.png)

### Thao tác thường dùng

- `h`, `j`, `k`, `l`: trái, xuống, lên, phải.
- `yy`: yank (copy) dòng hiện tại.
- `p`: paste sau cursor/dòng; `P`: paste trước cursor/dòng. Bản gốc mô tả “cùng dòng/dòng mới” chưa chính xác.
- `dd`: xóa/cut một dòng; `3dd`: ba dòng.
- `u`: undo; `Ctrl+R`: redo.
- `/word`: tìm xuôi; `n`/`N`: kết quả kế tiếp/trước.

Thay mọi `Day` bằng `90DaysOfDevOps` trong toàn file:

```vim
:%s/Day/90DaysOfDevOps/g
```

Flag `g` thay mọi match trên mỗi dòng. Command gốc thiếu `g`, nên chỉ thay match đầu tiên của từng dòng.

![](Images/Day17_Linux6.png)
![](Images/Day17_Linux7.png)
![](Images/Day17_Linux8.png)

Chạy `vimtutor` để học tương tác. Editor là lựa chọn cá nhân; trong vận hành, điều quan trọng hơn là backup, validation, review và version-control configuration.

## Tài nguyên

- [Vim documentation](https://www.vim.org/docs.php)
- [GNU nano documentation](https://www.nano-editor.org/docs.php)
- [Vim tutor](https://vimhelp.org/usr_01.txt.html)

Tiếp theo: SSH và web server ở [Ngày 18](day18.md).
