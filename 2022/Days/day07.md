---
title: '#90DaysOfDevOps - Bức tranh toàn cảnh: DevOps & Học một ngôn ngữ lập trình'
published: false
description: '90DaysOfDevOps -  Bức tranh toàn cảnh: DevOps & Học một ngôn ngữ lập trình'
tags: 'devops, 90daysofdevops, learning'
cover_image: null
canonical_url: null
id: 1048856
---

## Bức tranh toàn cảnh: DevOps & Học một ngôn ngữ lập trình

Khả năng đọc và viết code ở mức cơ bản là một lợi thế lớn cho các vai trò liên quan đến DevOps. Bạn không cần trở thành chuyên gia của nhiều ngôn ngữ, nhưng nên đủ khả năng đọc application code, viết automation có test và debug integration.

Không có một ngôn ngữ đúng cho mọi người. Python và Go là hai lựa chọn phổ biến, nhưng ngôn ngữ tốt nhất để bắt đầu thường là ngôn ngữ mà application, tool hoặc team của bạn đang sử dụng.

Với những câu trả lời đó, tôi có thể hiểu được rằng để trở thành một kỹ sư DevOps thành công bạn cần có một kiến thức tốt về kỹ năng lập trình. Nhưng chúng ta phải hiểu lý do tại sao nó lại cần thiết để chọn một con đường phù hợp.

## Hiểu tại sao bạn cần học một ngôn ngữ lập trình

Python và Go thường được khuyến nghị vì chúng có ecosystem mạnh cho automation, cloud và infrastructure tooling. Go đặc biệt hữu ích nếu bạn muốn đọc hoặc đóng góp vào các project cloud-native như Kubernetes; Python rất hiệu quả cho scripting, API integration, testing và data workflow.

Tuy nhiên, trong trường hợp nếu bạn không có một lý do rõ ràng như vậy ví dụ như bạn đang là sinh viên hoặc đang chuẩn bị cho một bước mới trong sự nghiệp của bạn thì tôi nghĩ bạn nên chọn thứ gì đó phù hợp với ứng dụng hoặc stack công nghệ mà bạn muốn làm việc cùng.

Mục tiêu của phần này không phải biến bạn thành software developer chuyên nghiệp trong một tuần. Mục tiêu là tạo nền tảng để bạn có thể đọc code, automation, test, debug và trao đổi hiệu quả với application team.

Nhiều công cụ được điều khiển bằng configuration hoặc declarative code như HCL, YAML và JSON. Đó là code-like artifact: cần version control, review, validation và test thay vì xem như file phụ được sửa trực tiếp trên production.

## Có phải tôi đã thuyết phục bản thân không học một ngôn ngữ lập trình?

Hầu hết nó sẽ tuỳ thuộc vào vai trò, bạn sẽ giúp các nhóm kỹ sư triển khai DevOps trong quy trình làm việc của họ, thực hiện nhiều thử nghiệm trên ứng dụng và đảm bảo quy trình được xây dựng phù hợp với các nguyên tắc DevOps mà chúng ta đã đề cập trong những ngày đầu tiên. Tuy nhiên, trong thực tế, dường như phần lớn thời gian thường sẽ là việc khắc phục sự cố về hiệu suất ứng dụng và tương tự như vậy. Điều này quay trở lại quan điểm đầu tiên: ngôn ngữ lập trình mình cần biết có phải là ngôn ngữ mà ứng dụng được viết không? Nếu ứng dụng được viết bằng NodeJS thì bạn sẽ không giúp ích được nhiều nếu bạn chỉ biết Go hoặc Python.

## Tại sao là Go?

Trong bản 2022, tác giả chọn Go vì công việc nằm trong ecosystem Kubernetes và cloud native. Đó vẫn là một lý do hợp lý năm 2026; tuy nhiên, bạn không nên chọn ngôn ngữ chỉ dựa trên thứ hạng của một survey cũ.

Tôi đã đề cập đến một số công cụ và nền tảng DevOps được biết đến nhiều nhất được viết bằng Go như Kubernetes, Docker, Grafana và Prometheus.

Những đặc điểm của Go khiến nó trở nên phù hợp với DevOps là gì?

## Xây dựng và Triển khai với Go

Một lợi thế của việc sử dụng ngôn ngữ như Python trong vai trò DevOps là mã được thông dịch và bạn không cần phải biên dịch trước khi chạy các chương trình sử dụng Python. Đặc biệt với các tác vụ tự động hoá nhỏ, bạn không muốn mất thời gian cho quá trình biên dịch, dù vậy Go là một ngôn ngữ lập trình biên dịch và **Go biên dịch trực tiếp ra mã máy**. Go cũng nổi tiếng với tốc độ biên dịch nhanh.

## Go và Python dành cho DevOps năm 2026

Cả Go lẫn Python đều là lựa chọn tốt; hãy chọn theo codebase, team và bài toán, không theo một bảng xếp hạng chung.

**Go phù hợp khi:**

- Xây CLI, controller/operator, network service hoặc cloud-native tooling.
- Cần concurrency model rõ ràng, startup nhanh và deployment dạng một executable.
- Team đang làm việc với codebase Go hoặc ecosystem Kubernetes.

**Python phù hợp khi:**

- Viết automation/script nhanh, data processing, API integration hoặc glue code.
- Cần ecosystem package rộng cho cloud SDK, data, ML/AI hoặc testing.
- Team đang có codebase và năng lực Python.

Các phát biểu kỹ thuật cần hiểu đúng:

- Go thường tạo một executable dễ phân phối, nhưng không phải mọi binary đều hoàn toàn statically linked. Code dùng cgo hoặc system library có thể tạo dynamic dependency.
- Go hỗ trợ cross-compilation cho nhiều `GOOS`/`GOARCH`, nhưng executable được build cho một target không tự động chạy trên target khác. Project dùng cgo có thể cần cross-compiler riêng.
- Python deployment có thể reproducible bằng virtual environment, lock file, container và build tool; việc quản lý dependency không phải lý do để loại Python.
- Performance phải được đo trên workload thực. Go thường phù hợp hơn cho long-running concurrent service, còn tốc độ phát triển và ecosystem có thể quan trọng hơn runtime benchmark đối với automation script.

Ngoài một general-purpose language, người làm DevOps nên sử dụng thành thạo shell cơ bản, Git, data format như JSON/YAML và cách gọi HTTP API. JavaScript/TypeScript, Java, C#, Rust hoặc ngôn ngữ khác có thể quan trọng hơn Go/Python nếu đó là stack của sản phẩm.

## Tài liệu tham khảo

- [Go release history](https://go.dev/doc/devel/release)
- [How to Write Go Code](https://go.dev/doc/code)
- [Organizing a Go module](https://go.dev/doc/modules/layout)
- [CNCF Annual Cloud Native Survey 2025](https://www.cncf.io/reports/the-cncf-annual-cloud-native-survey/)
- [StackOverflow 2021 Developer Survey](https://insights.stackoverflow.com/survey/2021)
- [Why we are choosing Golang to learn](https://www.youtube.com/watch?v=7pLqIIAqZD4&t=9s)
- [Jake Wright - Learn Go in 12 minutes](https://www.youtube.com/watch?v=C8LgvuEBraI&t=312s)
- [Techworld with Nana - Golang full course - 3 hours 24 mins](https://www.youtube.com/watch?v=yyUHQIec83I)
- [**NOT FREE** Nigel Poulton Pluralsight - Go Fundamentals - 3 hours 26 mins](https://www.pluralsight.com/courses/go-fundamentals)
- [FreeCodeCamp - Learn Go Programming - Golang Tutorial for Beginners](https://www.youtube.com/watch?v=YS4e4q9oBaU&t=1025s)
- [Hitesh Choudhary - Complete playlist](https://www.youtube.com/playlist?list=PLRAV69dS1uWSR89FRQGZ6q9BR2b44Tr9N)

Trong 6 ngày tiếp theo của chủ đề này, tôi dự định sẽ viết lại các ghi chú của tôi cho mỗi ngày với mỗi tài liệu ở trên. Bạn sẽ nhận thấy rằng thường mất khoảng 3 giờ cho mỗi khoá học. Nếu bạn có thời gian, hãy tiếp tục và học nếu thời gian cho phép.

Hẹn gặp lại các bạn vào [Ngày 8](day08.md).
