---
title: '#90DaysOfDevOps - Network Protocols và Subnetting - Ngày 23'
published: false
description: 90DaysOfDevOps - Network Protocols và Subnetting
tags: 'devops, 90daysofdevops, learning'
cover_image: null
canonical_url: null
id: 1048704
---

# Network Protocols và Subnetting

Protocol định nghĩa format message, semantics và quy tắc trao đổi. Nên tra RFC/standard và tài liệu implementation thay vì suy luận chỉ từ port number.

## ARP và NDP

**ARP** (RFC 826) ánh xạ IPv4 address sang link-layer address trong local broadcast domain. ARP không đi qua router và dễ bị spoof nếu network không có guardrail. IPv6 dùng **Neighbor Discovery Protocol (NDP)** qua ICMPv6.

![](Images/Day23_Networking1.png)

## File transfer

FTP truyền control/data theo protocol cũ và bản thường không mã hóa credential/content. FTPS là FTP qua TLS; **SFTP là protocol khác**, chạy trên SSH. Với hệ thống mới, ưu tiên SFTP/SCP, HTTPS hoặc object-storage API tùy use case; không bật anonymous FTP ngoài lab cô lập.

![](Images/Day23_Networking2.png)

## SMTP

SMTP chuyển email giữa client/server và mail server. Production cần TLS, authentication, anti-abuse control và DNS records như MX, SPF, DKIM, DMARC. Port và TLS mode phụ thuộc submission/relay; không giả định mọi SMTP traffic đều được mã hóa end-to-end.

![](Images/Day23_Networking3.png)

## HTTP, HTTPS và TLS

HTTP là application protocol theo request/response. HTTP/1.1 và HTTP/2 thường chạy trên TCP; HTTP/3 chạy trên QUIC/UDP.

HTTPS là HTTP được bảo vệ bởi TLS, cung cấp confidentiality, integrity và server authentication khi certificate được xác minh đúng. TLS không tự bảo đảm application an toàn hoặc client identity.

- SSL 2.0/3.0 đã obsolete; không gọi kết nối hiện đại là “SSL”.
- TLS 1.0/1.1 đã deprecated; baseline hiện đại là TLS 1.2 hoặc TLS 1.3 theo compatibility/policy.
- Không bỏ certificate verification để “sửa” lỗi lab.

![](Images/Day23_Networking4.png)
![](Images/Day23_Networking5.png)
![](Images/Day23_Networking6.png)

## DNS

DNS là distributed naming system ánh xạ tên sang record như `A`, `AAAA`, `CNAME`, `MX`, `TXT`, `SRV`; reverse lookup dùng `PTR`. Ví dụ năm 2022 nói mở `https://8.8.8.8` sẽ ra Google là không đúng: `8.8.8.8` là Google Public DNS resolver, không phải địa chỉ website Google.

```bash
dig example.com A
dig example.com AAAA
dig +trace example.com
```

DNS thường dùng UDP/TCP port 53; encrypted DNS gồm DNS over TLS và DNS over HTTPS. DoH/DoT cải thiện privacy trên đường truyền tới resolver nhưng không tự quyết định resolver có đáng tin hay record có đúng hay không. DNSSEC xác thực origin/integrity của DNS data khi validation chain đầy đủ.

![](Images/Day23_Networking7.png)

## DHCP và IPv6 autoconfiguration

DHCPv4 thường cấp:

- IPv4 address và subnet mask/prefix.
- Default gateway.
- DNS resolver và lease information.

Quy trình thường được nhớ là DORA: Discover, Offer, Request, Acknowledge. IPv6 có thể dùng Router Advertisement/SLAAC, DHCPv6 hoặc kết hợp; default route của IPv6 thường đến từ Router Advertisement chứ không phải DHCPv6.

![](Images/Day23_Networking8.png)

## Subnetting và CIDR

Subnet là một IP prefix. `/24` nghĩa 24 bit đầu là network prefix trong IPv4; `/64` là kích thước subnet phổ biến cho IPv6 LAN.

Ví dụ `10.10.88.0/24`:

```text
network:    10.10.88.0
host range: 10.10.88.1–10.10.88.254
broadcast:  10.10.88.255
```

Trong IPv4 truyền thống, network/broadcast address không gán cho host; có ngoại lệ như point-to-point `/31`. IPv6 không có broadcast, dùng multicast.

Subnetting giúp address planning, route summarization, failure-domain và policy boundary. **Subnet không tự tạo security**: phải có firewall/ACL/security group/network policy và kiểm thử đường đi. Microsegmentation, identity-aware access và zero-trust design có thể bổ sung cho segmentation theo IP.

![](Images/Day23_Networking9.png)

## Công cụ chẩn đoán

```bash
ip address
ip route
ip neigh
ss -lntup
dig example.com
curl -v https://example.com/
traceroute example.com
tcpdump -ni any 'port 53 or port 443'
```

Packet capture có thể chứa credential, token và dữ liệu cá nhân; giới hạn scope, thời gian lưu và quyền truy cập.

## Tài nguyên

- [ARP — RFC 826](https://www.rfc-editor.org/rfc/rfc826)
- [TLS 1.3 — RFC 8446](https://www.rfc-editor.org/info/rfc8446/)
- [Deprecating TLS 1.0/1.1 — RFC 8996](https://www.rfc-editor.org/info/rfc8996/)
- [DNS over HTTPS — RFC 8484](https://www.rfc-editor.org/info/rfc8484/)
- [IPv6 Addressing — RFC 4291](https://www.rfc-editor.org/info/rfc4291/)

Tiếp theo: [Ngày 24 — Network Automation](day24.md).
