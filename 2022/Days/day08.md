---
title: '#90DaysOfDevOps - Thiết lập môi trường Go hiện đại & Hello World - Ngày 8'
published: false
description: 90DaysOfDevOps - Cài đặt Go, Go Modules và Hello World
tags: 'devops, 90daysofdevops, learning, go'
cover_image: null
canonical_url: null
id: 1048857
---

## Thiết lập môi trường Go & Hello World

> **Cập nhật ngày 19/08/2026:** Go 1.26.6 là bản stable mới nhất. Bài thực hành này dùng **Go Modules**, không dùng cấu trúc `GOPATH/src/pkg/bin` cũ của bản 2022.

### 1. Cài đặt Go

Tải bản stable phù hợp với hệ điều hành và kiến trúc CPU từ trang chính thức:

- [Download and install Go](https://go.dev/doc/install)
- [Go downloads](https://go.dev/dl/)
- [Go release history](https://go.dev/doc/devel/release)

Sau khi cài đặt, mở terminal hoặc PowerShell mới và kiểm tra:

```bash
go version
go env GOROOT GOPATH GOMODCACHE GOCACHE GOBIN
```

Kết quả của `go version` sẽ phụ thuộc vào hệ điều hành và CPU, ví dụ:

```text
go version go1.26.6 darwin/arm64
```

Không cần tự tạo các thư mục `src`, `pkg` và `bin`. Trong module mode, project có thể nằm ở bất kỳ thư mục nào mà bạn có quyền ghi.

### 2. Chọn editor

Bạn có thể dùng bất kỳ editor nào. Các lựa chọn phổ biến gồm:

- Visual Studio Code với extension **Go** chính thức; extension sử dụng `gopls` cho code completion, navigation và diagnostics.
- GoLand.
- Vim/Neovim với LSP dùng `gopls`.

Với VS Code, cài extension có publisher là **Go Team at Google**. Khi extension đề nghị cài các tool như `gopls` hoặc Delve, hãy xem lại danh sách rồi chấp nhận.

Tài liệu: [Editors and IDEs for Go](https://go.dev/wiki/IDEsAndTextEditorPlugins).

### 3. Tạo Go module đầu tiên

Tạo project ở một thư mục bạn dùng cho source code:

```bash
mkdir hello
cd hello
go mod init example.com/hello
```

Lệnh `go mod init` tạo file `go.mod`. File này khai báo module path, phiên bản Go tối thiểu và sau này sẽ ghi nhận các dependency của project.

Tạo file `main.go` với nội dung sau:

```go
package main

import "fmt"

func main() {
	fmt.Println("Hello #90DaysOfDevOps")
}
```

Bạn có thể đối chiếu với [example hoàn chỉnh trong repository](Go/hello-2026/main.go). Directive `go` trong `go.mod` của example thể hiện **minimum Go version** mà module yêu cầu; nó không bắt buộc phải trùng với toolchain stable mới nhất.

Format code và chạy chương trình:

```bash
gofmt -w .
go run .
```

Kết quả:

```text
Hello #90DaysOfDevOps
```

Dùng `go run .` thay vì chỉ liệt kê `main.go` là thói quen tốt: dấu `.` yêu cầu Go chạy toàn bộ package trong thư mục hiện tại, bao gồm cả các file `.go` khác khi project lớn dần.

### 4. Kiểm tra và build

```bash
go test ./...
go vet ./...
go build -o hello .
```

- `go test ./...` chạy test của tất cả package trong module.
- `go vet ./...` tìm các lỗi đáng ngờ mà compiler vẫn có thể chấp nhận.
- `go build -o hello .` tạo executable cho hệ điều hành và CPU hiện tại.

Chạy executable trên macOS/Linux:

```bash
./hello
```

Trên Windows PowerShell, hãy build và chạy như sau:

```powershell
go build -o hello.exe .
.\hello.exe
```

Executable được build cho một OS/architecture không mặc nhiên chạy được trên OS/architecture khác. Muốn cross-compile, bạn phải chỉ định `GOOS` và `GOARCH`, ví dụ từ macOS/Linux:

```bash
GOOS=windows GOARCH=amd64 go build -o hello.exe .
```

### 5. Security check cơ bản

Khi project bắt đầu có dependency, cài và chạy `govulncheck`:

```bash
go install golang.org/x/vuln/cmd/govulncheck@latest
govulncheck ./...
```

`govulncheck` dùng Go Vulnerability Database và phân tích các function mà code thực sự có thể gọi, giúp giảm cảnh báo không liên quan.

## Ảnh minh hoạ của bản 2022

<details>
<summary>Mở các screenshot gốc</summary>

> Các ảnh dưới đây mô tả workflow dựa trên `GOPATH` cũ. Chúng được giữ lại để đối chiếu lịch sử, không phải quy trình khuyến nghị cho project mới.

![](Images/Day8_Go1.png)
![](Images/Day8_Go2.png)
![](Images/Day8_Go3.png)
![](Images/Day8_Go4.png)
![](Images/Day8_Go5.png)
![](Images/Day8_Go6.png)
![](Images/Day8_Go7.png)
![](Images/Day8_Go8.png)
![](Images/Day8_Go9.png)
![](Images/Day8_Go10.png)
![](Images/Day8_Go11.png)
![](Images/Day8_Go12.png)
![](Images/Day8_Go13.png)

</details>

## Tài liệu tham khảo hiện hành

- [Tutorial: Get started with Go](https://go.dev/doc/tutorial/getting-started)
- [How to Write Go Code](https://go.dev/doc/code)
- [Go Modules Reference](https://go.dev/ref/mod)
- [Security Best Practices for Go Developers](https://go.dev/doc/security/best-practices)

Hẹn gặp lại vào [Ngày 9](day09.md).
