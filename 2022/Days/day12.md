---
title: '#90DaysOfDevOps - Nhận input, pointer và hoàn thiện chương trình - Ngày 12'
published: false
description: 90DaysOfDevOps - Nhận input, pointer và hoàn thiện chương trình
tags: 'devops, 90daysofdevops, learning'
cover_image: null
canonical_url: null
id: 1048864
---

# Nhận input, pointer và hoàn thiện chương trình

Ở [Ngày 11](day11.md), các giá trị đều được hard-code. Hôm nay, chương trình sẽ nhận tên và số ngày đã hoàn thành từ standard input, rồi tính số ngày còn lại.

> **Cập nhật tháng 8/2026:** `fmt.Scan` vẫn hợp lệ cho ví dụ nhỏ. Với input có khoảng trắng hoặc ứng dụng thực tế, nên dùng `bufio.Scanner`/`bufio.Reader`, kiểm tra error và validate range.

## Nhận input từ người dùng

Ta bắt đầu từ [day11_example4.go](Go/day11_example4.go) và thêm `twitterName`; kết quả cũ được minh họa dưới đây.

![](Images/Day12_Go1.png)

Package `fmt` hỗ trợ formatted I/O: in output, đọc input và ghi vào writer. Để đọc một giá trị:

```go
var twitterName string
_, err := fmt.Scan(&twitterName)
if err != nil {
	return
}
```

Dấu `&` lấy địa chỉ của variable để `Scan` có thể ghi kết quả vào đó. Đây không phải bản thân pointer “đặc biệt” nào do `fmt` tạo ra; biểu thức `&twitterName` có type `*string`.

Ví dụ năm 2022 đọc hai giá trị nằm tại [day12_example2.go](Go/day12_example2.go):

![](Images/Day12_Go2.png)

Tính số ngày còn lại:

```go
remainingDays := daysTotal - daysCompleted
```

Không nên khởi tạo `remainingDays = 90` rồi trừ dần nếu `daysTotal` đã là nguồn dữ liệu chính. Ngoài ra, cần đảm bảo `0 <= daysCompleted <= daysTotal`; nếu dùng `uint`, phép trừ có thể underflow khi input lớn hơn 90.

Ví dụ gốc hoàn chỉnh ở [day12_example3.go](Go/day12_example3.go).

![](Images/Day12_Go3.png)

## Pointer là gì?

Pointer lưu địa chỉ bộ nhớ của một giá trị. Với:

```go
daysCompleted := 12
pointer := &daysCompleted
```

- `daysCompleted` có type `int`.
- `pointer` có type `*int`.
- `*pointer` dereference pointer và đọc/ghi giá trị `daysCompleted`.

```go
fmt.Println(daysCompleted) // 12
fmt.Println(pointer)       // một địa chỉ, ví dụ 0xc000...
fmt.Println(*pointer)      // 12
```

Địa chỉ in ra có thể thay đổi giữa các lần chạy; không được dùng nó như định danh ổn định. Go không cho phép pointer arithmetic như C. Ví dụ minh họa gốc: [day12_example4.go](Go/day12_example4.go).

![](Images/Day12_Go4.png)

## Phiên bản an toàn hơn cho năm 2026

```go
package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"strings"
)

func main() {
	const daysTotal = 90
	reader := bufio.NewReader(os.Stdin)

	fmt.Print("Tên của bạn: ")
	name, err := reader.ReadString('\n')
	if err != nil {
		fmt.Fprintln(os.Stderr, "không đọc được tên:", err)
		os.Exit(1)
	}

	fmt.Print("Số ngày đã hoàn thành: ")
	rawDays, err := reader.ReadString('\n')
	if err != nil {
		fmt.Fprintln(os.Stderr, "không đọc được số ngày:", err)
		os.Exit(1)
	}

	daysCompleted, err := strconv.Atoi(strings.TrimSpace(rawDays))
	if err != nil || daysCompleted < 0 || daysCompleted > daysTotal {
		fmt.Fprintf(os.Stderr, "số ngày phải nằm trong khoảng 0–%d\n", daysTotal)
		os.Exit(1)
	}

	fmt.Printf("%s đã hoàn thành %d ngày và còn %d ngày.\n",
		strings.TrimSpace(name), daysCompleted, daysTotal-daysCompleted)
}
```

Điểm quan trọng là xử lý error thay vì bỏ qua, validate input trước khi tính toán và viết thông báo lỗi ra `os.Stderr`.

## Tài nguyên

- [Go specification - Pointer types](https://go.dev/ref/spec#Pointer_types)
- [Package fmt](https://pkg.go.dev/fmt)
- [Package bufio](https://pkg.go.dev/bufio)
- [A Tour of Go - Pointers](https://go.dev/tour/moretypes/1)

Hẹn gặp ở [Ngày 13](day13.md).
