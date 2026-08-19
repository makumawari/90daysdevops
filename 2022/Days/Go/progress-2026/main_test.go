package main

import (
	"context"
	"io"
	"net/http"
	"strings"
	"testing"
)

type roundTripFunc func(*http.Request) (*http.Response, error)

func (function roundTripFunc) RoundTrip(request *http.Request) (*http.Response, error) {
	return function(request)
}

func TestProgressMessage(t *testing.T) {
	t.Parallel()

	message, err := progressMessage("Mai", 13)
	if err != nil {
		t.Fatal(err)
	}
	if want := "Mai has completed 13 days of #90DaysOfDevOps and has 77 days left."; message != want {
		t.Fatalf("message = %q, want %q", message, want)
	}
}

func TestProgressMessageRejectsInvalidInput(t *testing.T) {
	t.Parallel()

	for _, test := range []struct {
		name string
		days int
	}{
		{name: "", days: 13},
		{name: "Mai", days: -1},
		{name: "Mai", days: 91},
	} {
		if _, err := progressMessage(test.name, test.days); err == nil {
			t.Fatalf("progressMessage(%q, %d) returned no error", test.name, test.days)
		}
	}
}

func TestCreatePost(t *testing.T) {
	t.Parallel()

	client := &http.Client{Transport: roundTripFunc(func(request *http.Request) (*http.Response, error) {
		if request.Method != http.MethodPost {
			t.Errorf("method = %s, want POST", request.Method)
		}
		if got := request.Header.Get("Authorization"); got != "Bearer test-token" {
			t.Errorf("Authorization = %q", got)
		}
		body, err := io.ReadAll(request.Body)
		if err != nil {
			t.Fatal(err)
		}
		if !strings.Contains(string(body), `"text":"hello"`) {
			t.Errorf("body = %s", body)
		}
		return &http.Response{
			StatusCode: http.StatusCreated,
			Status:     "201 Created",
			Body:       io.NopCloser(strings.NewReader(`{"data":{"id":"1"}}`)),
			Header:     make(http.Header),
		}, nil
	})}

	if err := createPost(context.Background(), client, "https://api.example.test/2/tweets", "test-token", "hello"); err != nil {
		t.Fatal(err)
	}
}
