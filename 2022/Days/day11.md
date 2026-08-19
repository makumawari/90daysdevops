---
title: '#90DaysOfDevOps - Variables, Constants và Data Types trong Go - Ngày 11'
published: false
description: 90DaysOfDevOps - Variables, Constants và Data Types trong Go
tags: 'devops, 90daysofdevops, learning'
cover_image: null
canonical_url: null
id: 1048862
---

# Variables, Constants và Data Types trong Go

Trước khi bắt đầu, xin cảm ơn [TechWorld with Nana](https://www.youtube.com/watch?v=yyUHQIec83I) vì khóa học ngắn gọn về nền tảng Go.

Ở [Ngày 8](day08.md), chúng ta thiết lập môi trường; [Ngày 9](day09.md) phân tích chương trình Hello; và [Ngày 10](day10.md) tìm hiểu Go module, cách build và chạy code. Hôm nay, ta sẽ viết một chương trình mới để học về **variables**, **constants** và **data types**.

> **Cập nhật tháng 8/2026:** Nội dung và ví dụ đã được kiểm tra với Go 1.26.6. Tên file và ảnh chụp được giữ từ bản năm 2022; cách viết code đã được hiệu chỉnh theo Go hiện hành.

## Variables và Constants

Ta sẽ làm một ứng dụng cho biết người học còn bao nhiêu ngày trong thử thách #90DaysOfDevOps.

- Variable lưu một giá trị để sử dụng lại trong chương trình.
- Khi giá trị thay đổi, ta chỉ cần sửa ở một nơi.
- Tên variable nên diễn đạt đúng ý nghĩa. Go báo lỗi nếu variable cục bộ hoặc package import vào nhưng không được dùng, giúp hạn chế dead code.

Khai báo bằng `var`:

```go
var challenge = "#90DaysOfDevOps"
```

Go suy luận `challenge` có type `string`. Ví dụ đầy đủ nằm tại [day11_example1.go](Go/day11_example1.go):

```go
package main

import "fmt"

func main() {
	var challenge = "#90DaysOfDevOps"
	fmt.Println("Welcome to", challenge)
}
```

![](Images/Day11_Go1.png)

Số ngày của thử thách không thay đổi trong lúc chương trình chạy, nên đây là một **constant**:

```go
const daysTotal = 90
```

Constant phải được gán một biểu thức hằng và không thể gán lại. Go thường suy luận type cho untyped constant; khi cần, bạn có thể viết `const daysTotal int = 90`. Xem ví dụ tại [day11_example2.go](Go/day11_example2.go).

```go
package main

import "fmt"

func main() {
	var challenge = "#90DaysOfDevOps"
	const daysTotal = 90

	fmt.Println("Welcome to", challenge)
	fmt.Println("This is a", daysTotal, "day challenge")
}
```

![](Images/Day11_Go2.png)

Thêm số ngày đã hoàn thành:

```go
var daysComplete = 11
```

Ví dụ đầy đủ: [day11_example3.go](Go/day11_example3.go).

![](Images/Day11_Go3.png)

### `Printf` và short variable declaration

`fmt.Printf` dùng formatting verbs như `%v` (giá trị mặc định), `%T` (type) và `\n` (xuống dòng). Xem danh sách đầy đủ trong [tài liệu package `fmt`](https://pkg.go.dev/fmt).

```go
fmt.Printf("Welcome to the %v challenge.\n", challenge)
fmt.Printf("This is a %v day challenge and you have completed %v days.\n", daysTotal, daysComplete)
```

Trong function, có thể dùng `:=` để khai báo và khởi tạo variable ngắn gọn:

```go
challenge := "#90DaysOfDevOps"
const daysTotal = 90
```

`:=` chỉ dùng bên trong function và phải khai báo ít nhất một variable mới; không dùng để khai báo constant. Ví dụ hoàn chỉnh: [day11_example4.go](Go/day11_example4.go).

## Data Types

Go là ngôn ngữ **statically typed**: mỗi variable có một type xác định tại compile time. Khi có giá trị khởi tạo, compiler thường tự suy luận type; nếu chưa có giá trị, ta khai báo rõ:

```go
var twitterHandle string
var daysCompleted uint
```

Các nhóm type thường gặp:

- **Basic types:** `bool`, `string`, các integer, floating-point và complex types.
- **Aggregate types:** array và struct.
- **Reference-like types:** pointer, slice, map, function và channel. Thuật ngữ “reference type” hữu ích khi học, nhưng Go specification định nghĩa semantics cụ thể cho từng type thay vì gom tất cả thành một hệ reference thống nhất.
- **Interface types:** mô tả tập hợp method/type mà một giá trị phải thỏa mãn.

Một số ví dụ:

- `int`: số nguyên có kích thước phụ thuộc kiến trúc, thường là 32 hoặc 64 bit.
- `uint`: số nguyên không dấu; bản gốc viết nhầm thành `unint`.
- `float32`, `float64`: số floating-point.
- `string`: chuỗi byte UTF-8 theo quy ước; index trả về byte, không nhất thiết là một Unicode character hoàn chỉnh.
- `bool`: `true` hoặc `false`.

In type đã được suy luận:

```go
fmt.Printf("challenge is %T, daysTotal is %T, daysComplete is %T\n", challenge, daysTotal, daysComplete)
```

> **Sửa lỗi bản gốc:** Ví dụ năm 2022 dùng `conference` dù variable này không được khai báo. Bản dịch đã đổi thành `challenge` để code compile được.

## Thực hành hiện hành

- Dùng `gofmt` để format; dùng camelCase cho tên nội bộ và PascalCase cho exported identifiers.
- Chọn `int` cho phép đếm thông thường. Chỉ dùng `uint` khi semantics thực sự cần số không dấu; input âm vẫn phải được validate trước khi convert.
- Kiểm tra bằng `go test ./...` và `go vet ./...` ngay từ khi project còn nhỏ.
- Đọc [Go specification về declarations](https://go.dev/ref/spec#Declarations_and_scope) và [basic types](https://go.dev/ref/spec#Boolean_types) thay vì dựa hoàn toàn vào tutorial cũ.

## Tài nguyên

- [A Tour of Go](https://go.dev/tour/)
- [Effective Go](https://go.dev/doc/effective_go)
- [Package fmt](https://pkg.go.dev/fmt)
- [TechWorld with Nana - Go course](https://www.youtube.com/watch?v=yyUHQIec83I)
- [Go by Example](https://gobyexample.com/)

Ngày mai, ta sẽ nhận input của người dùng và tìm hiểu pointer. Hẹn gặp ở [Ngày 12](day12.md).
