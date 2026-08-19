---
title: "#90DaysOfDevOps - Kế hoạch > Viết mã > Xây dựng > Kiểm thử > Phát hành > Triển khai > Vận hành > Giám sát > - Ngày 5"
published: false
description: "90DaysOfDevOps - Kế hoạch > Viết mã > Xây dựng > Kiểm thử > Phát hành > Triển khai > Vận hành > Giám sát >"
tags: "devops, 90daysofdevops, learning"
cover_image: null
canonical_url: null
id: 1048830
---

## Kế hoạch > Viết mã > Xây dựng > Kiểm thử > Phát hành > Triển khai > Vận hành > Giám sát >

Hôm nay chúng ta sẽ tập trung vào các bước riêng lẻ và chu trình liên tục của một ứng dụng từ đầu đến cuối trong thế giới DevOps.

![DevOps](Images/Day5_DevOps8.png)

### Kế hoạch

Tất cả bắt đầu với việc lên kế hoạch, đây là lúc nhóm phát triển họp lại với nhau để thảo luận và tìm ra các tính năng và bản sửa lỗi mà họ muốn có trong sprint tiếp theo. Đây cũng là lúc mà kỹ sư DevOps tham gia và tìm hiểu những phần liên quan tới công việc của mình. Bạn cũng có thể đóng góp ý kiến vào các quyết định của nhóm phát triển, giúp họ có thể làm việc với cơ sở hạ tầng mà bạn đã xây dựng hoặc hướng họ đến lựa chọn tốt hơn nếu họ đang không lựa chọn phương án tốt nhất. Một điều quan trọng nên nhớ là nhóm phát triển đang là khách hàng của bạn, đây là cơ hội tốt để làm việc với họ trước khi mọi thứ không đi trên con đường tốt nhất.

### Viết mã

Sau khi việc lên kế hoạch kết thúc, họ sẽ bắt đầu viết code; bạn có thể tham gia nhiều hoặc ít vào giai đoạn này. Bạn có thể giúp nhóm phát triển hiểu rõ hơn về infrastructure, các service hiện có và cách tương tác tốt nhất với chúng. Sau khi hoàn thành, họ sẽ merge code vào repository.

### Xây dựng

Đây là điểm bắt đầu của quy trình tự động hoá. Chúng ta sẽ lấy source code từ nhóm phát triển và build ứng dụng. Tuỳ thuộc vào ngôn ngữ họ sử dụng, chúng ta có thể transpile, compile hoặc thậm chí build một Docker image từ source code. Dù như thế nào, chúng ta vẫn sẽ sử dụng các CI/CD pipeline cho quá trình này.

### Kiểm thử

Sau khi build xong source code, chúng ta cần chạy test trên bản build mới. Các test này thường sẽ được nhóm phát triển hoặc QA chuẩn bị trước; chúng ta cũng có thể đóng góp ý kiến về cách viết test. Quá trình testing nhằm giảm thiểu việc phát sinh vấn đề trên production. Nó không thể đảm bảo hoàn toàn, nhưng chúng ta muốn tiến càng gần sự đảm bảo càng tốt: không đưa thêm bug mới và không phá vỡ những chức năng đang hoạt động.

### Phát hành

Sau khi vượt qua các bài kiểm tra, chúng ta sẽ thực hiện quá trình phát hành. Quá trình này có thể không tồn tại phụ thuộc vào loại ứng dụng bạn đang làm việc cùng. Mã nguồn có thể được lưu trữ ở bất kỳ đâu, chẳng hạn như GitHub hoặc kho lưu trữ git, hoặc mã đã được biên dịch hay Docker image đã được lưu giữ trong sổ đăng ký (registry) hoặc kho lưu trữ (repository) và có thể truy cập được từ máy chủ sản xuất trong quá trình triển khai.

### Triển khai

Cuối cùng, chúng ta triển khai mã lên môi trường sản xuất (production). Chỉ đến lúc này, doanh nghiệp mới có thể nhận ra giá trị từ thời gian, nỗ lực và sự tận tuỵ mà chúng ta và nhóm phát triển đã đưa vào sản phẩm.

### Vận hành

Sau khi deploy ứng dụng, chúng ta sẽ chuyển qua giai đoạn Operations. Đây là lúc bạn có thể nhận các cuộc gọi từ khách hàng về việc website hoặc ứng dụng của họ rất chậm. Bạn cần tìm hiểu lý do và có thể xây dựng auto-scaling để tăng số lượng máy chủ trong giờ cao điểm và giảm trong giờ thấp điểm. Một hoạt động khác là feedback loop từ production về Ops team, thông báo các sự kiện quan trọng đã xảy ra trên production. Tuỳ môi trường, deployment có thể được tự động hoá hoặc chưa, nhưng mục tiêu là luôn tự động hoá khi có thể. Nếu deployment được tự động hoá, bạn nên thêm notification để Ops team biết khi deployment diễn ra.

### Giám sát

Tất cả đều dẫn đến bước cuối cùng: Monitoring. Monitoring rất quan trọng đối với các vấn đề Operations như troubleshooting và auto-scaling. Bạn sẽ không biết có vấn đề xảy ra nếu không có monitoring. Một số metric có thể giám sát là mức sử dụng memory, CPU, disk space, API endpoint và response time. Logs cũng là một phần rất quan trọng, giúp nhóm phát triển xem điều gì đang diễn ra mà không cần truy cập production system.

## Lặp lại

Sau khi hoàn thành, chúng ta quay lại từ đầu bắt đầu bằng việc lên kế hoạch và lặp lại toàn bộ chu trình.

## Liên tục

Nhiều công cụ giúp chúng ta thực hiện quy trình liên tục ở trên với mục tiêu cuối cùng là tự động toàn bộ quy trình. Việc này thường được gọi là Tích hợp liên tục / Phân phối liên tục / Triển khai liên tục hoặc viết tắt là "CI/CD". Chúng ta sẽ có nguyên một tuần trong 90 ngày để tìm hiểu kiến ​​thức cơ bản với một số ví dụ và hướng dẫn.

### Phân phối liên tục

Phân phối liên tục = Kế hoạch > Viết mã > Xây dựng > Kiểm thử

### Tích hợp liên tục

Đây là kết quả của Phân phối liên tục cộng với kết quả của giai đoạn Phát hành. Nếu thất bại thì sẽ quay trở lại Phân phối liên tục, nếu thành công thì chuyển sang giai đoạn Triển khai liên tục.

Tích hợp liên tục = Kế hoạch > Viết mã > Xây dựng > Kiểm thử > Phát hành

### Triển khai liên tục

Sau khi có bản phát hành thành công từ Tích hợp liên tục, chúng ta sẽ chuyển sang Triển khai liên tục gồm các giai đoạn sau.

Tích hợp liên tục phát hành thành công = Triển khai liên tục = Triển khai > Vận hành > Giám sát

Bạn có thể xem ba khái niệm liên tục ở trên là tập hợp đơn giản của các giai đoạn của Vòng đời DevOps.

Phần cuối cùng này là một chút tóm tắt nội dung của ngày thứ 3 nhưng qua bài viết này, tôi nghĩ rằng mọi thứ trở nên rõ ràng hơn.

## Tài liệu tham khảo

- [DevOps for Developers – Software or DevOps Engineer?](https://www.youtube.com/watch?v=a0-uE3rOyeU)
- [Techworld with Nana -DevOps Roadmap 2022 - How to become a DevOps Engineer? What is DevOps?](https://www.youtube.com/watch?v=9pZ2xmsSDdo&t=125s)
- [How to become a DevOps Engineer in 2021 - DevOps Roadmap](https://www.youtube.com/watch?v=5pxbp6FyTfk)

Nếu bạn đã đi được tới đây, bạn chắc hẳn đã biết rõ liệu đây có phải là hành trình bạn muốn theo đuổi hay không.

Hẹn gặp lại vào [ngày 6](day06.md).
