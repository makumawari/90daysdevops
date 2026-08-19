# Nguồn kiểm chứng cho bản cập nhật tháng 8/2026

Tài liệu Ngày 1–10 được audit ngày **19/08/2026**. Các thay đổi kỹ thuật dựa trên primary/official documentation sau.

## DevOps và software delivery

- [DORA software delivery performance metrics](https://dora.dev/guides/dora-metrics/) — năm metric hiện hành: change lead time, deployment frequency, failed deployment recovery time, change fail rate và deployment rework rate.
- [DORA Continuous Delivery](https://dora.dev/capabilities/continuous-delivery/) — phân biệt Continuous Delivery với Continuous Deployment và các outcome cần đo.
- [DORA Deployment Automation](https://dora.dev/capabilities/deployment-automation/) — reproducible deployment, version-controlled configuration, idempotence và giảm manual step.
- [DORA Platform Engineering](https://dora.dev/capabilities/platform-engineering/) — platform được quản lý như product và đánh giá bằng delivery performance, DevEx, adoption và task success.
- [DORA State of AI-assisted Software Development 2025](https://dora.dev/research/2025/dora-report/) — AI là amplifier của điểm mạnh và điểm yếu trong hệ thống tổ chức.
- [DORA Monitoring and Observability](https://dora.dev/capabilities/monitoring-and-observability/) — observability và continuous delivery.
- [CNCF Annual Cloud Native Survey 2025](https://www.cncf.io/reports/the-cncf-annual-cloud-native-survey/) — báo cáo công bố tháng 1/2026 về mức độ sử dụng Kubernetes và cloud native.
- [OpenTelemetry: What is OpenTelemetry?](https://opentelemetry.io/docs/what-is-opentelemetry/) — framework vendor-neutral cho traces, metrics và logs; OpenTelemetry không phải observability backend.

## Go

- [Go Release History](https://go.dev/doc/devel/release) — Go 1.26.6 phát hành ngày 13/08/2026 và là bản stable mới nhất tại ngày audit.
- [Go 1.26 Release Notes](https://go.dev/doc/go1.26) — release chính tháng 2/2026 và compatibility policy.
- [Download and install Go](https://go.dev/doc/install) — quy trình cài đặt chính thức.
- [How to Write Go Code](https://go.dev/doc/code) — module, package, `go.mod`, build và install.
- [Go Modules Reference](https://go.dev/ref/mod) — module là cơ chế dependency management chính thức.
- [Go workspace tutorial](https://go.dev/doc/tutorial/workspaces) — `go.work`, `go work init`, `go work use` và multi-module workspace.
- [Go command documentation](https://pkg.go.dev/cmd/go) — semantics hiện hành của `go run`, `go build`, `go install`, build cache, `GOBIN`, `GOMODCACHE` và `GOCACHE`.
- [Organizing a Go module](https://go.dev/doc/modules/layout) — cấu trúc module hiện hành.
- [Go Security Best Practices](https://go.dev/doc/security/best-practices) — test, fuzzing, race detection và `govulncheck`.
- [`govulncheck`](https://pkg.go.dev/golang.org/x/vuln/cmd/govulncheck) — cài bằng `go install ...@latest` và scan bằng `govulncheck ./...`.

## Phạm vi

- Bản English năm 2022 được giữ nguyên trong `2022/EN/days`.
- Bản Việt không cố duy trì word-for-word equivalence khi nội dung gốc đã lỗi thời hoặc sai kỹ thuật.
- Không khẳng định một tool phù hợp cho mọi tổ chức; các lựa chọn phải dựa trên workload, rủi ro, compliance, năng lực team và chi phí.
