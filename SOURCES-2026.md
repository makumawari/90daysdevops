# Nguồn kiểm chứng cho bản cập nhật tháng 8/2026

Tài liệu Ngày 1–20 được audit ngày **19/08/2026**. Các thay đổi kỹ thuật dựa trên primary/official documentation sau.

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

## Go application integration

- [X API — Create or Edit Post](https://docs.x.com/x-api/posts/create-post) — endpoint `POST /2/tweets` và OAuth 2.0 access token hiện hành; ví dụ Twitter API v1.1 trong bản 2022 chỉ được giữ để tham khảo lịch sử.
- [Go specification](https://go.dev/ref/spec) — variable, constant, type, pointer và declaration semantics.
- [`bufio` package](https://pkg.go.dev/bufio) — buffered input cho CLI thay vì giả định `fmt.Scan` xử lý mọi loại input.

## Ubuntu, Linux và Vagrant

- [Ubuntu release list](https://ubuntu.com/project/docs/release-team/list-of-releases/) — Ubuntu 26.04 LTS phát hành ngày 23/04/2026 và được standard support đến năm 2031; Ubuntu 24.04 LTS vẫn được support.
- [Ubuntu 26.04 LTS release notes](https://documentation.ubuntu.com/release-notes/26.04/) — requirements, compatibility và support lifespan.
- [Vagrant Get Started](https://developer.hashicorp.com/vagrant/tutorials/get-started/setup-project) — workflow hiện hành với `bento/ubuntu-24.04`, VirtualBox và Apple Silicon.
- [Vagrant box architecture](https://developer.hashicorp.com/vagrant/vagrant-cloud/boxes/architecture) — box metadata cho `amd64`/`arm64` từ Vagrant 2.4+.
- [Filesystem Hierarchy Standard](https://refspecs.linuxfoundation.org/fhs.shtml) — ý nghĩa chuẩn của các directory Linux; sửa mô tả sai rằng `/sbin` là “sudo bin”.
- [GNU Coreutils manual](https://www.gnu.org/software/coreutils/manual/coreutils.html) — semantics của các file/text command căn bản.
- [Debian Reference](https://www.debian.org/doc/manuals/debian-reference/) — `apt-key` deprecated và repository key nên được scope bằng `Signed-By`.
- [Ubuntu package management](https://documentation.ubuntu.com/server/how-to/software/package-management/) — cách dùng APT và quản lý repository.
- [`lsblk(8)`](https://man7.org/linux/man-pages/man8/lsblk.8.html) và [`fstab(5)`](https://man7.org/linux/man-pages/man5/fstab.5.html) — block device, UUID, mount và persistent mount.

## SSH, Web và shell

- [Ubuntu OpenSSH Server](https://documentation.ubuntu.com/server/how-to/security/openssh-server/) — `openssh-server`, Ed25519, `sshd_config.d`, `ssh-copy-id`, log và FIDO/U2F.
- [OpenSSH manuals](https://www.openssh.com/manual.html) — client/server configuration và key management.
- [Apache HTTP Server documentation](https://httpd.apache.org/docs/) — cấu hình web server.
- [WordPress installation](https://developer.wordpress.org/advanced-administration/before-install/howto-install/) — thay tutorial Ubuntu 18.04 đã lỗi thời trong bản gốc.
- [GNU Bash manual](https://www.gnu.org/software/bash/manual/) — quoting, conditional, arithmetic và shell execution semantics.
- [ShellCheck](https://www.shellcheck.net/) — static analysis cho shell script.
- [Zsh documentation](https://zsh.sourceforge.io/Doc/) và [XDG Base Directory Specification](https://specifications.freedesktop.org/basedir-spec/latest/) — shell/dotfile configuration hiện hành.

## Phạm vi

- Bản English năm 2022 được giữ nguyên trong `2022/EN/days`.
- Bản Việt không cố duy trì word-for-word equivalence khi nội dung gốc đã lỗi thời hoặc sai kỹ thuật.
- Không khẳng định một tool phù hợp cho mọi tổ chức; các lựa chọn phải dựa trên workload, rủi ro, compliance, năng lực team và chi phí.
