---
title: '#90DaysOfDevOps - Giải thích code Hello World - Ngày 9'
published: false
description: 90DaysOfDevOps - Package, import, function và quá trình build của Go
tags: 'devops, 90daysofdevops, learning, go'
cover_image: null
canonical_url: null
id: 1099682
---

## Giải thích code Hello World

Trong [Ngày 8](day08.md), chúng ta đã cài Go, tạo một module và chạy chương trình đầu tiên. Hôm nay, chúng ta sẽ xem compiler và từng dòng code hoạt động như thế nào.

### Compiler và runtime

Go là ngôn ngữ compiled. Go compiler chuyển source code và các dependency thành native executable cho một hệ điều hành và kiến trúc CPU cụ thể.

Không nên khái quát rằng mọi high-level language đều được compile thẳng thành machine code:

- Go và C++ thường được ahead-of-time compile thành native code.
- Java thường compile thành bytecode cho JVM; JVM có thể dùng JIT compilation khi chạy.
- Python thông dụng compile source thành bytecode rồi thực thi qua interpreter/virtual machine.

Với project của chúng ta:

```bash
go run .
```

Lệnh trên compile package `main` vào vùng tạm thời, sau đó chạy chương trình. Nó không để lại executable trong thư mục project.

```bash
go build -o hello .
```

Lệnh này build package `main` và ghi executable `hello` vào thư mục hiện tại.

### Module, package và file

Ba khái niệm này khác nhau:

- **Repository** là kho source code trong Git; một repository có thể chứa một hoặc nhiều module.
- **Module** là tập hợp các package được version và phát hành cùng nhau. Module root chứa file `go.mod`.
- **Package** là các file `.go` trong cùng một thư mục và được compile cùng nhau.

Project Hello World hiện có dạng:

```text
hello/
├── go.mod
└── main.go
```

Khi project có thêm dependency bên ngoài, Go có thể tạo thêm `go.sum` để ghi checksum phục vụ việc xác minh module content. Nên commit cả `go.mod` và `go.sum` vào version control.

### Hello #90DaysOfDevOps — từng dòng một

```go
package main

import "fmt"

func main() {
	fmt.Println("Hello #90DaysOfDevOps")
}
```

#### `package main`

Các file source không phải test và cùng được chọn cho một build trong một thư mục phải khai báo cùng package name. File `*_test.go` có thể dùng chính package đó hoặc external test package có hậu tố `_test`. Package có tên `main` được dùng để tạo executable command.

#### `import "fmt"`

`import` khai báo package mà file này sử dụng. `fmt` là package trong standard library, cung cấp các function cho formatted I/O.

Go compiler báo lỗi nếu bạn import một package nhưng không sử dụng nó.

#### `func main()`

`func` khai báo một function. Trong package `main`, function `main` là entry point mà Go runtime gọi khi executable khởi động. `main` không nhận argument và không trả về value; muốn đọc argument dòng lệnh, chương trình thường dùng `os.Args` hoặc package `flag`.

#### `fmt.Println(...)`

`Println` là exported function của package `fmt`. Function này format các operand, thêm dấu cách khi cần, ghi ra standard output và kết thúc bằng newline.

Tên bắt đầu bằng chữ hoa như `Println` có thể được truy cập từ package khác.

### Format và static analysis

Go có formatter chuẩn, vì vậy không nên căn chỉnh code thủ công:

```bash
gofmt -w .
go vet ./...
```

- `gofmt` chuẩn hoá format source code.
- `go vet` phân tích các construct đáng ngờ, nhưng không thay thế test hoặc security scanner.

## Ảnh minh hoạ của bản 2022

<details>
<summary>Mở các screenshot gốc</summary>

![](Images/Day9_Go1.png)
![](Images/Day9_Go2.png)
![](Images/Day9_Go3.png)
![](Images/Day9_Go4.png)
![](Images/Day9_Go5.png)
![](Images/Day9_Go6.png)

</details>

## Tài liệu tham khảo hiện hành

- [How to Write Go Code](https://go.dev/doc/code)
- [Go Modules Reference](https://go.dev/ref/mod)
- [Go standard library](https://pkg.go.dev/std)
- [`fmt.Println` documentation](https://pkg.go.dev/fmt#Println)

Hẹn gặp lại vào [Ngày 10](day10.md).
