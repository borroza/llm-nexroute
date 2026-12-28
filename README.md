# llm-nexroute

[LLM](https://llm.datasette.io/) plugin for the chat models served by [NexRoute](https://nexroute.run),
an OpenAI-compatible API gateway.

## Installation

Once the package is on PyPI:

```bash
llm install llm-nexroute
```

Until then, from GitHub:

```bash
llm install git+https://github.com/borroza/llm-nexroute
```

## Configuration

Create a key in the [NexRoute dashboard](https://nexroute.run) and store it:

```bash
llm keys set nexroute
# or: export NEXROUTE_KEY=sk-live-...
```

## Usage

```bash
llm -m nexroute/glm-4.7-flash "Reply with one word: pong"
llm -m nexroute/qwen2.5-coder-32b-instruct "A Python function that reverses a string" --sd
```

Model ids are `nexroute/` followed by the model's id at NexRoute. The current list and live prices are at
<https://nexroute.run/v1/models> (public, no key needed).

Models at the time of release, all usable with streaming and with sync and async prompts:

```
nexroute/gemma-4-26b-a4b-it
nexroute/gemma-sea-lion-v4-27b-it
nexroute/glm-4.7-flash
nexroute/gpt-oss-120b
nexroute/gpt-oss-20b
nexroute/granite-4.0-h-micro
nexroute/llama-3.3-70b-instruct-fp8-fast
nexroute/llama-4-scout-17b-16e-instruct
nexroute/phonellm-mini-alpha-2
nexroute/qwen2.5-coder-32b-instruct
nexroute/qwen3.8-27b
```

Ready-made examples for the OpenAI SDK and other clients live at
[nexroute-examples](https://github.com/borroza/nexroute-examples).

## About NexRoute

NexRoute is a pay-as-you-go gateway: no subscription, the balance does not expire, top-ups from $2 in USDT.
A one-time $0.30 credit is given for linking a Telegram account. Keys without a top-up are limited to
3 requests per second, 30 after it. See the [documentation](https://nexroute.run/docs) and the
[terms](https://nexroute.run/terms).

Disclosure: this plugin is maintained by the operator of NexRoute.

## Development

```bash
cd llm-nexroute
python -m venv venv
source venv/bin/activate
pip install -e '.[test]'
pytest
```
