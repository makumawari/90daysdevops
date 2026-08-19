---
title: '#90DaysOfDevOps - Go Modules, Workspaces, build và run - Ngày 10'
published: false
description: 90DaysOfDevOps - Cấu trúc project Go hiện đại và các lệnh Go quan trọng
tags: 'devops, 90daysofdevops, learning, go'
cover_image: null
canonical_url: null
id: 1048701
---

## Cấu trúc project Go hiện đại

> **Cập nhật ngày 19/08/2026:** Bản 2022 dùng từ *workspace* để chỉ cây thư mục `GOPATH/src/pkg/bin`. Trong Go hiện đại, project mới dùng **module** với `go.mod`; **workspace** có nghĩa cụ thể hơn là môi trường multi-module được khai báo bằng `go.work`.

### Module là đơn vị chính

Với project một module, cấu trúc tối thiểu là:

```text
hello/
├── go.mod
└── main.go
```

Tạo cấu trúc này bằng:

```bash
mkdir hello
cd hello
go mod init example.com/hello
```

Module path `example.com/hello` phù hợp cho bài học local. Với code sẽ publish, module path thường khớp với vị trí repository, ví dụ `github.com/your-name/hello`.

Khi source code import dependency, hãy chạy:

```bash
go mod tidy
```

`go mod tidy` bổ sung dependency còn thiếu, loại requirement không còn dùng và cập nhật `go.sum` khi cần. Hãy commit `go.mod` và `go.sum` vào Git.

### `GOPATH` vẫn tồn tại, nhưng không còn là nơi bắt buộc đặt source code

Kiểm tra các path mà Go đang sử dụng:

```bash
go env GOROOT GOPATH GOMODCACHE GOCACHE GOBIN
```

- `GOROOT`: nơi cài Go toolchain và standard library.
- `GOPATH`: mặc định thường là `$HOME/go`; module mode vẫn dùng nó làm giá trị mặc định cho một số cache và binary, nhưng source project có thể nằm ở nơi khác.
- `GOMODCACHE`: cache source của các module dependency đã download; mặc định thường là `$GOPATH/pkg/mod`.
- `GOCACHE`: build và test cache của Go.
- `GOBIN`: nơi `go install` cài executable; nếu không đặt, Go thường dùng `$GOPATH/bin` hoặc `$HOME/go/bin`.

Không chỉnh sửa file trong `GOMODCACHE`: đây là cache do Go quản lý và nội dung dependency thường được đánh dấu read-only.

### Go workspace cho nhiều module

Chỉ cần `go.work` khi bạn muốn phát triển nhiều module local cùng lúc. Ví dụ:

```text
workspace/
├── go.work
├── service-a/
│   ├── go.mod
│   └── main.go
└── shared-lib/
    ├── go.mod
    └── library.go
```

Từ thư mục `workspace`, tạo file `go.work`:

```bash
go work init ./service-a ./shared-lib
```

Thêm một module khác:

```bash
go work use ./another-module
```

`go.work` cho phép các module dùng code local của nhau mà không phải publish version tạm thời hoặc thêm `replace` chỉ để phát triển local. Project chỉ có một module không cần `go.work`.

## Các lệnh Go quan trọng

### Chạy code

```bash
go run .
```

`go run` compile và chạy main package trong vùng tạm thời. Dùng `.` để chọn package trong thư mục hiện tại.

### Build executable

```bash
go build -o hello .
```

`go build` compile package và dependency nhưng **không install** kết quả. Với một `main` package, Go ghi executable ra file. Với một non-main package, Go kiểm tra rằng package build được và lưu artifact có thể tái sử dụng trong build cache; nó không đặt executable vào `pkg`.

### Install command

Trong module hiện tại:

```bash
go install .
```

Executable được cài vào `GOBIN` hoặc thư mục bin mặc định. Khi cài một tool mà không muốn thay đổi dependency của module hiện tại, chỉ định version:

```bash
go install golang.org/x/vuln/cmd/govulncheck@latest
```

Trong Go hiện đại, `go get` được dùng chủ yếu để thêm, nâng hoặc hạ dependency trong `go.mod`; không dùng `go get` thay cho `go install` khi cài CLI tool.

### Test, format và static analysis

```bash
go test ./...
gofmt -w .
go vet ./...
go mod tidy
```

Trong CI, bộ lệnh tối thiểu thường gồm test, `go vet`, kiểm tra format và vulnerability scan. Có thể kiểm tra format mà không sửa file bằng:

```bash
test -z "$(gofmt -l .)"
```

Lệnh trên dùng shell syntax của macOS/Linux. Trên Windows hoặc trong CI, hãy dùng cách kiểm tra tương đương của shell đang chạy.

### Cross-compilation

Ví dụ build cho Linux/amd64 từ macOS hoặc Linux:

```bash
GOOS=linux GOARCH=amd64 go build -o hello-linux-amd64 .
```

Với project dùng cgo hoặc native library, cross-compilation có thể cần C cross-compiler và cấu hình bổ sung; đừng giả định mọi Go project đều cross-compile được chỉ bằng hai environment variable.

## Ảnh minh hoạ của bản 2022

<details>
<summary>Mở các screenshot GOPATH gốc</summary>

> Các screenshot này phản ánh cách tổ chức GOPATH cũ và được giữ lại để đối chiếu lịch sử.

![](Images/Day10_Go1.png)
![](Images/Day10_Go2.png)
![](Images/Day10_Go3.png)
![](Images/Day10_Go4.png)
![](Images/Day10_Go5.png)
![](Images/Day10_Go6.png)
![](Images/Day10_Go7.png)
![](Images/Day10_Go8.png)
![](Images/Day10_Go9.png)

</details>

## Tài liệu tham khảo hiện hành

- [Go Modules Reference](https://go.dev/ref/mod)
- [Tutorial: Getting started with multi-module workspaces](https://go.dev/doc/tutorial/workspaces)
- [How to Write Go Code](https://go.dev/doc/code)
- [`go` command documentation](https://pkg.go.dev/cmd/go)
- [Organizing a Go module](https://go.dev/doc/modules/layout)

Hẹn gặp lại tại Ngày 11 — sắp ra mắt.
