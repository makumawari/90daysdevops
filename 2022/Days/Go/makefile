GO ?= go
APP_DIR := progress-2026
DIST_DIR := $(APP_DIR)/dist

.PHONY: test build clean

test:
	cd $(APP_DIR) && $(GO) test ./... && $(GO) vet ./...

build: test
	mkdir -p $(DIST_DIR)
	cd $(APP_DIR) && CGO_ENABLED=0 GOOS=linux GOARCH=amd64 $(GO) build -trimpath -o dist/progress-linux-amd64 .
	cd $(APP_DIR) && CGO_ENABLED=0 GOOS=linux GOARCH=arm64 $(GO) build -trimpath -o dist/progress-linux-arm64 .
	cd $(APP_DIR) && CGO_ENABLED=0 GOOS=darwin GOARCH=arm64 $(GO) build -trimpath -o dist/progress-darwin-arm64 .
	cd $(APP_DIR) && CGO_ENABLED=0 GOOS=windows GOARCH=amd64 $(GO) build -trimpath -o dist/progress-windows-amd64.exe .

clean:
	rm -rf -- $(DIST_DIR)
