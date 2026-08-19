---
title: '#90DaysOfDevOps - OSI Model và TCP/IP Model - Ngày 22'
published: false
description: 90DaysOfDevOps - OSI Model và TCP/IP Model
tags: 'devops, 90daysofdevops, learning'
cover_image: null
canonical_url: null
id: 1049037
---

# OSI Model và TCP/IP Model

OSI Model là mô hình tham chiếu giúp chia nhỏ chức năng network để học và troubleshoot. Internet thực tế thường được mô tả bằng TCP/IP Model; không phải mọi protocol hoặc thiết bị nằm gọn trong đúng một layer.

![](Images/Day22_Networking1.png)

## Bảy layer

### Layer 1 — Physical

Truyền bit qua môi trường vật lý/vô tuyến: cable, fiber, connector, radio, signal, transceiver, repeater. Với Wi-Fi, phần radio thuộc Layer 1 nhưng chuẩn 802.11 còn có chức năng Layer 2.

![](Images/Day22_Networking2.png)

### Layer 2 — Data Link

Trao đổi frame trên local link, MAC addressing, VLAN và error detection như FCS. Ethernet switch hoạt động chủ yếu ở đây. Layer 2 thường **phát hiện** frame lỗi rồi drop; không nên khái quát rằng nó luôn “error-correct” lỗi vật lý.

![](Images/Day22_Networking3.png)

### Layer 3 — Network

IP addressing và routing packet giữa network. Router/Layer-3 switch chọn next hop dựa trên prefix/routing table.

![](Images/Day22_Networking4.png)

Trong một đường đi Ethernet thông thường:

- Source/destination IP mô tả endpoint Layer 3, nhưng có thể bị thay đổi bởi NAT/tunnel; vì vậy câu “IP luôn giữ nguyên end-to-end” trong bản 2022 không tuyệt đối đúng.
- Source/destination MAC chỉ có ý nghĩa trên local Layer-2 segment và được viết lại ở mỗi routed hop.
- ARP ánh xạ IPv4 address sang link-layer address trên local link; IPv6 dùng Neighbor Discovery, không dùng ARP.

### Layer 4 — Transport

TCP/UDP sử dụng port để phân biệt service/flow. TCP cung cấp byte stream có thứ tự, retransmission và congestion control; UDP là datagram, không tự cung cấp các đảm bảo đó. QUIC chạy trên UDP nhưng tự triển khai reliability, security và multiplexing cho HTTP/3.

![](Images/Day22_Networking5.png)

### Layer 5–7 — Session, Presentation, Application

- **Session:** quản lý hội thoại/session theo mô hình OSI.
- **Presentation:** encoding, serialization, compression, encryption.
- **Application:** protocol gần ứng dụng như HTTP, DNS, SMTP, SSH.

Trong TCP/IP Model, các chức năng này thường gộp vào Application layer; TLS cũng không nằm gọn hoàn hảo trong một layer OSI.

## Encapsulation và decapsulation

Một HTTP request đi qua stack có thể được mô tả:

```text
Application data
  → TCP segment hoặc UDP datagram/QUIC packet
  → IP packet
  → Ethernet/Wi-Fi frame
  → bits/signals
```

Receiver decapsulate theo chiều ngược lại. Tên PDU phụ thuộc protocol; gọi mọi Layer-4 data là “segment” chỉ đúng theo quy ước thường dùng cho TCP.

![](Images/Day22_Networking6.png)
![](Images/Day22_Networking7.png)
![](Images/Day22_Networking8.png)

## Dùng model để troubleshoot

```text
L1: link/carrier/signal có hoạt động?
L2: VLAN, MAC learning, ARP/NDP đúng?
L3: address, prefix, route, MTU đúng?
L4: port listen, stateful firewall, TCP handshake/QUIC đúng?
L5–7: TLS, DNS name, authentication và application response đúng?
```

Model là checklist, không thay thế packet capture, flow log, metric và distributed trace.

## Tài nguyên

- [Practical Networking — OSI Model](https://www.practicalnetworking.net/series/packet-traveling/osi-model/)
- [HTTP/3 — RFC 9114](https://www.rfc-editor.org/rfc/rfc9114.html)
- [IPv6 Neighbor Discovery — RFC 4861](https://www.rfc-editor.org/info/rfc4861)

Tiếp theo: [Ngày 23 — Network Protocols](day23.md).
