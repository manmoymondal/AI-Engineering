# Day 1: My First LLM Call

## 1. What is an LLM call?
My code sends a list of messages to a model, and the model sends back generated text. It is an HTTP `POST` request.

    my code -> model + messages -> Groq server
    my code <- answer + usage   <- Groq server

The model turns text into **tokens** and generates the answer one token at a time. In my call it was not searching a database or the web.

How it differs from a normal API:
- The same input can give a different output.
- The answer can be wrong even when the request succeeds.
- Cost and limits depend on tokens as well as number of requests.

## 2. API key
- Proves who I am to Groq. Works like a password.
- Stored in `.env`, listed in `.gitignore`, never written in the code.
- `load_dotenv()` loads `.env`, and `os.getenv("GROQ_API_KEY")` reads the key.

## 3. Client and model
- **Client:** holds my key and settings, sends the request, and turns the reply into a Python object.
- **Model:** the AI that writes the answer. I used `openai/gpt-oss-120b`.
- Models get retired. `llama-3.3-70b-versatile` gave me a `model_not_found` error.

## 4. Messages and roles
Messages are a list of dictionaries, each with `role` and `content`.

| Role | Meaning |
|---|---|
| `system` | Developer's instructions on how the model should behave |
| `user` | The person's question |
| `assistant` | The model's earlier replies |

```python
messages = [
    {"role": "system", "content": "Answer in 2 lines."},
    {"role": "user", "content": "What is a list?"},
]
```

## 5. Context and memory
The API call is **stateless**: the model does not remember my earlier calls. For a follow-up question, my code must send the earlier messages again. More history means more input tokens.

## 6. Making the call
```python
response = client.chat.completions.create(model=model, messages=messages)
```
The synchronous `Groq` client waits here until the reply arrives. `AsyncGroq` is used with `await`.

## 7. Reading the response
```python
answer = response.choices[0].message.content
print(response.usage)
```
- `choices`: list of answers. I use the first one, `[0]`.
- `finish_reason`: why the model stopped.
- `usage`: token counts.

## 8. Tokens
Small pieces of text that the model reads and writes. From my first call:

| Field | Count | Meaning |
|---|---|---|
| `prompt_tokens` | 80 | Input |
| `completion_tokens` | 787 | Output, including 60 reasoning tokens |
| `total_tokens` | 867 | Input + output |

## 9. Hallucination
The model can make up information and sound confident. It described "Padho with Pratyush" as a JEE/NEET channel, which did not match the AI engineering playlist I am following.

- Always verify important facts.
- A system message like "say you don't know if unsure" helps, but gives no guarantee.
- RAG helps by giving the model real information to answer from.

## Quick revision
1. Why is `messages` a list?
2. What is the difference between `system` and `user`?
3. Will the model remember my name in a separate call? Why?
4. Where is the answer inside `response`?
5. What is hallucination?