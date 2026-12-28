# Streaming 


## The idea in one line

Streaming means receiving the model's reply **piece by piece while it is being generated**, instead of waiting for the whole thing.

It does not mainly make generation faster. It makes the wait *feel* shorter, because the first words appear early.

## Without and with streaming

| | `stream=False` (default) | `stream=True` |
| --- | --- | --- |
| What you get | One complete response | A `Stream` object that yields chunks |
| When you see text | After generation ends | As it is generated |
| Where the text is | `choices[0].message.content` | `choices[0].delta.content` |
| Good for | Batch jobs, code that needs the full result | Chat, voice, long answers |

## Working code

```python
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("API key kidhar hain bhai?")

client = Groq(api_key=api_key)

stream = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[{"role": "user", "content": "tell me how internet works?"}],
    stream=True,
)

full = ""
for chunk in stream:
    if not chunk.choices:
        continue
    content = chunk.choices[0].delta.content
    if content:
        print(content, end="", flush=True)
        full += content
print()
```

## What the Stream object is

Printing it gives something like `<groq.Stream object at 0x7f47...>`. That is the object itself, not the answer.

Think of a **tap, not a bucket**: the text is still arriving. Looping over the stream collects it, one chunk per turn, until the model finishes. A stream can be read **only once**.

## Inside a chunk

```
chunk
└── choices (list of replies, usually just one)
    └── [0]
        ├── delta
        │   ├── role      (usually in the first chunk)
        │   └── content   (only the NEW text)
        └── finish_reason
```

- **choices**: a list, because the API format allows several alternative replies (`n`). `[0]` is the first one.
- **delta**: what is new in this chunk, not everything so far.
- **content**: can be `None` or empty, so check before using it.
- **finish_reason**: `None` while writing, `"stop"` when done normally, `"length"` when cut off by the token limit.

## print settings

- `end=""` stops `print` adding a new line after every piece.
- `flush=True` pushes text to the screen immediately. Without it, text waits in a **buffer** and appears in lumps.
- The final `print()` adds one newline so the terminal prompt starts on its own line.

## Measuring speed

- **TTFT (time to first token):** delay before the first text appears.
- **Tokens per second:** how fast the rest arrives.

```python
import time
start = time.perf_counter()
# inside the loop, when the first content arrives:
print(time.perf_counter() - start)
```

Start the timer just before calling `create`. `openai/gpt-oss-120b` is a reasoning model, so it thinks before the visible answer begins.

## Production concerns

- **Transport:** usually Server-Sent Events (SSE) over an open HTTP connection.
- **Partial data:** JSON and tool arguments arrive in fragments, so collect them before parsing.
- **Mid-stream errors:** decide whether to retry or mark the answer as incomplete.
- **Cancellation:** close the stream when the user presses stop.
- **Proxy buffering:** servers such as Nginx can hold chunks back.
- **Moderation:** harder, since the user is reading while text arrives.

## Self-test

1. Why does `print(stream)` not show the answer?
2. How do `message` and `delta` differ?
3. Why check `if content:`?
4. What happens without `flush=True`?
5. What does `finish_reason="length"` mean?

**Answers:** (1) It prints the object; you must iterate it. (2) `message` is the full reply, `delta` is only the new piece. (3) Some chunks carry no text. (4) Output may be buffered and arrive in lumps. (5) The reply hit the token limit.