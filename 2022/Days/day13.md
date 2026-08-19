---
title: '#90DaysOfDevOps - Chia sẻ tiến độ từ ứng dụng Go - Ngày 13'
published: false
description: 90DaysOfDevOps - Chia sẻ tiến độ từ ứng dụng Go
tags: 'devops, 90daysofdevops, learning'
cover_image: null
canonical_url: null
id: 1048865
---

# Chia sẻ tiến độ từ ứng dụng Go

Đây là ngày cuối của phần nhập môn Go. Ta sẽ mở rộng ứng dụng để gửi trạng thái lên một dịch vụ bên ngoài và học cách cross-compile.

## Cảnh báo quan trọng về bài Twitter năm 2022

Phần hướng dẫn dưới đây được giữ để giải thích bối cảnh và ảnh gốc, nhưng **không còn là cách triển khai nên dùng vào tháng 8/2026**:

- Twitter đã đổi tên thành X; giao diện và access tier đã thay đổi.
- Library `github.com/dghubble/go-twitter` trong ví dụ dùng Twitter API v1.1 và OAuth 1.0a cũ. Endpoint `Statuses.Update` không phải ví dụ tham chiếu cho ứng dụng mới.
- X API hiện tạo Post qua `POST /2/tweets`; quyền truy cập và chi phí có thể thay đổi, cần kiểm tra [tài liệu X API chính thức](https://docs.x.com/x-api/posts/create-post) trước khi làm lab.
- Không commit token, secret hoặc file `.env`. Nếu credential từng xuất hiện trong Git, phải revoke/rotate; chỉ xóa file không loại secret khỏi history.

## Quy trình lịch sử năm 2022

Người học đăng nhập Twitter Developer Platform, tạo Project/App, rồi lấy consumer key, consumer secret, access token và access-token secret.

![](Images/Day13_Go1.png)
![](Images/Day13_Go2.png)
![](Images/Day13_Go3.png)
![](Images/Day13_Go4.png)
![](Images/Day13_Go5.png)
![](Images/Day13_Go6.png)

Các ảnh trên chỉ phản ánh UI và quota năm 2022. Không dùng chúng để xác định access tier hiện tại.

Ví dụ gốc được giữ nguyên tại:

- [day13_example1.go](Go/day13_example1.go): chương trình tiến độ.
- [day13_example2.go](Go/day13_example2.go): client Twitter v1.1 cũ.
- [day13_example3.go](Go/day13_example3.go): ghép hai phần.

Credential từng được truyền qua environment variables:

```bash
export CONSUMER_KEY="..."
export CONSUMER_SECRET="..."
export ACCESS_TOKEN="..."
export ACCESS_TOKEN_SECRET="..."
```

Environment variable tốt hơn hard-code, nhưng vẫn có thể rò rỉ qua process, shell history, log hoặc CI configuration. Trong production, dùng secret manager của platform, cấp quyền tối thiểu và rotate định kỳ.

![](Images/Day13_Go7.png)
![](Images/Day13_Go8.png)
![](Images/Day13_Go9.png)

## Cách thiết kế integration hiện nay

Thay vì ghép mọi thứ vào `main.go`, nên tách phần tính tiến độ khỏi API client:

```text
cmd/progress/main.go       # CLI, đọc input và config
internal/progress/         # business logic, có unit test
internal/social/           # interface và X API client
```

Nguyên tắc:

1. Dùng Go module và một X API v2 client được duy trì, hoặc gọi HTTPS bằng `net/http` theo tài liệu chính thức.
2. Dùng `context.Context`, timeout và kiểm tra HTTP status/body.
3. Không log token hoặc toàn bộ response chứa dữ liệu nhạy cảm.
4. Retry có exponential backoff và jitter chỉ cho lỗi tạm thời; không retry mù quáng với `4xx`.
5. Có dry-run mặc định để lab không vô tình đăng nhiều Post.
6. Validate số ngày trước khi tạo message; unit test business logic mà không gọi API thật.

Một implementation có dry-run mặc định và unit test nằm tại [Go/progress-2026](Go/progress-2026/). Chạy:

```bash
cd Go/progress-2026
go test ./...
go run . -name Mai -days 13
```

Chỉ thêm `-post` sau khi đã cấu hình token/scope đúng và thực sự muốn tạo Post.

Ví dụ gọi API tối giản bằng `net/http` (cần token OAuth 2.0 có scope phù hợp):

```go
payload := strings.NewReader(`{"text":"Day 13 of #90DaysOfDevOps"}`)
req, err := http.NewRequestWithContext(ctx, http.MethodPost, "https://api.x.com/2/tweets", payload)
if err != nil {
	return err
}
req.Header.Set("Authorization", "Bearer "+token)
req.Header.Set("Content-Type", "application/json")

resp, err := client.Do(req)
if err != nil {
	return err
}
defer resp.Body.Close()
if resp.StatusCode != http.StatusCreated {
	return fmt.Errorf("X API returned %s", resp.Status)
}
```

Đây chỉ là skeleton kỹ thuật, không thay thế quy trình OAuth và policy hiện hành của X.

## Cross-compilation

Liệt kê các cặp target Go hỗ trợ:

```bash
go tool dist list
```

Với chương trình pure Go (`CGO_ENABLED=0`), có thể build cho nhiều OS/architecture:

```bash
GOOS=linux GOARCH=amd64 CGO_ENABLED=0 go build -trimpath -o dist/progress-linux-amd64 .
GOOS=linux GOARCH=arm64 CGO_ENABLED=0 go build -trimpath -o dist/progress-linux-arm64 .
GOOS=darwin GOARCH=arm64 CGO_ENABLED=0 go build -trimpath -o dist/progress-darwin-arm64 .
GOOS=windows GOARCH=amd64 CGO_ENABLED=0 go build -trimpath -o dist/progress-windows-amd64.exe .
```

Lưu ý:

- Không phải mọi combination từ `go tool dist list` đều chạy trên mọi thiết bị thực tế.
- Code dùng `cgo` cần cross C toolchain và library tương ứng; đặt `CGO_ENABLED=0` chỉ hợp lệ nếu dependency không yêu cầu cgo.
- Nên tự động hóa matrix build bằng CI, chạy test trước khi publish, tạo checksum/SBOM và ký artifact khi phát hành production.
- [Makefile tiếng Việt](Go/makefile) đã được sửa để test rồi build module `progress-2026` cho nhiều target. [Makefile gốc](../EN/days/Go/makefile) được giữ trong English source; CI matrix hoặc GoReleaser thường dễ duy trì hơn khi có nhiều target.

## Tài nguyên

- [X API - Create or Edit Post](https://docs.x.com/x-api/posts/create-post)
- [Go command documentation](https://pkg.go.dev/cmd/go)
- [Go security best practices](https://go.dev/doc/security/best-practices)
- [Go by Example](https://gobyexample.com/)
- [A Tour of Go](https://go.dev/tour/)

Phần Go kết thúc tại đây. Tiếp theo là các nền tảng Linux ở [Ngày 14](day14.md).
