# Orders · Live code review demo

A small Python and SQLite order service for [ComfyUI-DevTools](https://github.com/damirazo/ComfyUI-DevTools). The open pull request is deliberately incomplete. Leave it open for repeatable reviews. No production data, dependencies or API keys are needed to run the tests.

## Try it

Run `python -m unittest -v` in this directory with Python 3.12+. Each test creates a new in-memory database.

In ComfyUI, load the [GitHub + OpenAI workflow](https://github.com/damirazo/ComfyUI-DevTools/blob/main/workflows/code_review_github_openai.json). The GitHub provider reads the [open pull request](https://github.com/damirazo/devtools-orders-demo/pulls) by number, including its acceptance criteria, diff and files. OpenAI review requires a separately configured API key.

The base branch provides the schema and a read-only order lookup. The feature branch adds order creation and listing. Compare the tests with the acceptance criteria and inspect the reviewer's evidence before acting on a finding.
