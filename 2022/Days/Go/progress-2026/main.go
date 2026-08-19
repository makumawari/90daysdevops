package main

import (
	"bytes"
	"context"
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"io"
	"net/http"
	"os"
	"strings"
	"time"
)

const (
	daysTotal = 90
	xEndpoint = "https://api.x.com/2/tweets"
)

type postRequest struct {
	Text string `json:"text"`
}

func progressMessage(name string, daysCompleted int) (string, error) {
	name = strings.TrimSpace(name)
	if name == "" {
		return "", errors.New("name must not be empty")
	}
	if daysCompleted < 0 || daysCompleted > daysTotal {
		return "", fmt.Errorf("days must be between 0 and %d", daysTotal)
	}

	return fmt.Sprintf(
		"%s has completed %d days of #90DaysOfDevOps and has %d days left.",
		name,
		daysCompleted,
		daysTotal-daysCompleted,
	), nil
}

func createPost(ctx context.Context, client *http.Client, endpoint, token, message string) error {
	if strings.TrimSpace(token) == "" {
		return errors.New("X_BEARER_TOKEN is required when -post is enabled")
	}

	body, err := json.Marshal(postRequest{Text: message})
	if err != nil {
		return fmt.Errorf("encode request: %w", err)
	}

	req, err := http.NewRequestWithContext(ctx, http.MethodPost, endpoint, bytes.NewReader(body))
	if err != nil {
		return fmt.Errorf("create request: %w", err)
	}
	req.Header.Set("Authorization", "Bearer "+token)
	req.Header.Set("Content-Type", "application/json")

	resp, err := client.Do(req)
	if err != nil {
		return fmt.Errorf("send request: %w", err)
	}
	defer resp.Body.Close()

	if resp.StatusCode != http.StatusCreated {
		responseBody, readErr := io.ReadAll(io.LimitReader(resp.Body, 4<<10))
		if readErr != nil {
			return fmt.Errorf("X API returned %s; read response: %w", resp.Status, readErr)
		}
		return fmt.Errorf("X API returned %s: %s", resp.Status, strings.TrimSpace(string(responseBody)))
	}

	return nil
}

func main() {
	name := flag.String("name", "", "name or handle to include in the progress message")
	days := flag.Int("days", -1, "number of completed days (0-90)")
	post := flag.Bool("post", false, "create an X Post; default is dry-run")
	flag.Parse()

	message, err := progressMessage(*name, *days)
	if err != nil {
		fmt.Fprintln(os.Stderr, "error:", err)
		os.Exit(2)
	}

	if !*post {
		fmt.Println("dry-run:", message)
		return
	}

	client := &http.Client{Timeout: 10 * time.Second}
	if err := createPost(context.Background(), client, xEndpoint, os.Getenv("X_BEARER_TOKEN"), message); err != nil {
		fmt.Fprintln(os.Stderr, "error:", err)
		os.Exit(1)
	}
	fmt.Println("Post created successfully")
}
