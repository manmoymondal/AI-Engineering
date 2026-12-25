# System Role and Temperature in LLM API Calls

## 1. Introduction

When building an AI-powered application, we don't simply send a user's question to an LLM and expect the desired behaviour.

We need to configure how the LLM should behave and how it should generate responses.

Two important concepts used for this are:

1. **System Role:** Defines the behaviour, identity, responsibilities, and instructions of the AI assistant.
2. **Temperature:** Controls the randomness and variation in the LLM's generated responses.

These two concepts serve different purposes but work together when building real-world AI applications.

---

# 2. Understanding Roles in LLM API Calls

An LLM API generally accepts a list of messages. Each message contains a role and its corresponding content.

Example:

```javascript
const messages = [
    {
        role: "system",
        content: "You are a helpful JavaScript tutor."
    },
    {
        role: "user",
        content: "Explain JavaScript closures."
    }
];
```

### Common message roles

| Role | Purpose |
|---|---|
| system | Defines the assistant's behaviour and instructions. |
| user | Contains the user's question or task. |
| assistant | Contains the AI's previous or current responses. |
| tool | Contains the result returned by an external tool. |

The exact roles and supported message formats depend on the API.

---

# 3. System Role

## Definition

The system role provides instructions to the LLM that define how it should behave while generating responses.

It establishes the AI assistant's:

- Identity
- Responsibilities
- Behaviour
- Communication style
- Rules and constraints
- Scope of operation

In simple terms:

**System Role = Defines how the AI should behave and what kind of assistant it should act as.**

### Example

```javascript
const messages = [
    {
        role: "system",
        content: `
            You are an expert JavaScript tutor.

            Rules:
            - Explain concepts in simple language.
            - Always provide JavaScript examples.
            - Avoid unnecessary technical jargon.
            - Explain concepts before showing code.
        `
    },
    {
        role: "user",
        content: "What is a Promise?"
    }
];
```

### What happens here?

The system message tells the LLM:

1. Act as a JavaScript tutor.
2. Explain concepts using simple language.
3. Provide JavaScript examples.
4. Explain the concept before showing code.

The user message provides the actual task.

The LLM processes both messages together and generates an answer according to the instructions and the user's request.

## 3.1 System Role vs User Role

| System Role | User Role |
|---|---|
| Defines how the AI should behave. | Defines what the user wants the AI to do. |
| Provides instructions and constraints. | Provides questions and tasks. |
| Establishes the assistant's intended behaviour. | Supplies the actual input. |
| Usually remains consistent throughout a conversation. | Changes with each user interaction. |

### Real-world analogy

Think of an employee working in a company.

- System Role = Employee's job description and working guidelines.
- User Role = The actual task assigned to that employee.

For example:

An employee is hired as a customer support representative. Their job description tells them to be polite, professional, and helpful.

A customer then asks where their order is.

The job description defines how the employee should work, while the customer's question defines what work needs to be performed.

The same idea applies to LLMs.

## 3.2 Can we define multiple instructions?

Yes. We can provide multiple instructions inside one system message.

```javascript
{
    role: "system",
    content: `
        You are a customer support assistant.

        Responsibilities:
        - Help customers with their orders.
        - Explain refund policies.
        - Answer delivery-related questions.

        Rules:
        - Be polite and professional.
        - Keep answers concise.
        - Never invent order information.
        - If you don't know something, say so.
    `
}
```

The model uses these instructions to guide its responses.

## 3.3 Does the system role permanently change the LLM?

No.

The system message does not retrain the underlying model or permanently change its parameters.

It provides instructions as part of the current API request.

If we send a new API request without the same system instructions, we should not assume that the previous instructions will automatically be available.

We generally need to include the relevant instructions in subsequent requests.

---

# 4. Temperature

## Definition

Temperature is a numerical parameter used during LLM text generation that controls the randomness of token selection.

In simple terms:

**Temperature = Controls how predictable or varied the LLM's generated responses are.**

It influences how the model selects the next token from the possible tokens.

## 4.1 First Understand How an LLM Generates Text

An LLM generates text one token at a time.

A token can represent a complete word, part of a word, or another text unit.

Suppose we ask:

"Complete this sentence: The sky is..."

The model might calculate the following illustrative probabilities:

| Possible next token | Probability |
|---|---:|
| Blue | 70% |
| Clear | 15% |
| Beautiful | 10% |
| Dark | 5% |

The model uses this probability distribution to select the next token.

Temperature modifies this distribution before token selection.

## 4.2 How Temperature Works

Temperature controls how sharply or evenly the probability distribution is spread.

### Low Temperature

When temperature is low:

- High-probability tokens become more dominant.
- Lower-probability alternatives become less likely.
- Responses generally become more predictable.
- The model tends to produce more focused outputs.

Example:

```javascript
temperature: 0.2
```

### High Temperature

When temperature is high:

- Probability differences become less pronounced.
- Lower-probability alternatives become more likely.
- Responses become more varied.
- The model has greater freedom in selecting different tokens.

Example:

```javascript
temperature: 1.5
```

Important: Higher temperature does not automatically mean better creativity, accuracy, or intelligence.

---

# 5. Mathematical Explanation of Temperature

LLMs calculate scores called **logits** for possible next tokens.

Temperature is applied to these logits before converting them into probabilities.

The formula is:

P(i) = exp(z(i) / T) / Σ exp(z(j) / T)

Where:

- P(i) = Probability of selecting token i.
- z(i) = Original logit of token i.
- T = Temperature.
- exp = Exponential function.
- Σ = Sum across all possible tokens.

This operation is called temperature-scaled softmax.

### Example

Suppose the model generates these logits:

| Token | Logit |
|---|---:|
| Blue | 3 |
| Clear | 2 |
| Beautiful | 1 |

At temperature 1:

| Token | Approximate probability |
|---|---:|
| Blue | 66.5% |
| Clear | 24.5% |
| Beautiful | 9% |

At temperature 0.5:

| Token | Approximate probability |
|---|---:|
| Blue | 86.7% |
| Clear | 11.7% |
| Beautiful | 1.6% |

Notice that when temperature decreases, the highest-scoring token becomes more dominant.

When temperature increases, the distribution becomes more evenly spread.

This is the mathematical reason behind temperature controlling randomness.

---

# 6. Temperature Range in Groq API

Groq supports a temperature range of **0 to 2** for models that support this parameter.

The default temperature is generally 1.

| Temperature | General behaviour |
|---|---|
| 0.0 | Very focused and predictable |
| 0.2 | Low randomness |
| 0.5 | Moderate randomness |
| 0.7 | Balanced variation |
| 1.0 | Default temperature |
| 1.5 | High randomness |
| 2.0 | Maximum supported temperature |

These are illustrative descriptions, not strict behavioural boundaries.

### Important technical detail

Temperature 0 does not guarantee perfectly identical responses in every situation. Model implementations and serving infrastructure can introduce variation.

Also, not every model supports every parameter. Always check the documentation for the selected model.

---

# 7. Real-World Relationship Between System Role and Temperature

System Role and Temperature are used together when developing AI-powered applications.

However, they have different responsibilities.

| System Role | Temperature |
|---|---|
| Defines the assistant's intended behaviour. | Controls randomness in generated text. |
| Uses natural-language instructions. | Uses a numerical value. |
| Defines the assistant's responsibilities and constraints. | Influences token selection. |
| Helps establish the assistant's personality and scope. | Influences response variation. |

### Remember:

- System Role = What kind of AI assistant are we building?
- Temperature = How predictable or varied should its responses be?

---

# 8. Real-World Example 1: AI Course Description Generator

Imagine we are developing an AI feature for an E-Learning Platform.

An instructor creates a course and enters:

```text
Course Name: JavaScript for Beginners

Level: Beginner

Topics:
- Variables
- Functions
- Arrays
- Objects
- DOM
```

Our application uses an LLM to generate a professional course description.

## Step 1: Define the System Role

```javascript
{
    role: "system",
    content: `
        You are an AI assistant for an e-learning platform.

        Your responsibility is to generate professional
        course descriptions.

        Rules:
        - Use simple and understandable English.
        - Write for the specified target audience.
        - Only use topics provided by the instructor.
        - Do not invent course content.
        - Keep descriptions between 80 and 120 words.
        - Use a professional and engaging tone.
    `
}
```

Why do we do this?

We don't want a general-purpose chatbot.

We want an AI assistant specifically designed to generate course descriptions.

The system role defines its responsibility and behaviour.

## Step 2: Provide the User Message

```javascript
{
    role: "user",
    content: `
        Generate a course description.

        Course name: JavaScript for Beginners

        Level: Beginner

        Topics:
        - Variables
        - Functions
        - Arrays
        - Objects
        - DOM
    `
}
```

The user message provides the actual task and the information required to complete it.

## Step 3: Configure Temperature

```javascript
temperature: 0.7
```

Why 0.7?

Because course descriptions should be professional but also engaging.

We want some variation in wording without making the descriptions unnecessarily unpredictable.

### Possible output

"Ready to start your JavaScript journey? This beginner-friendly course introduces essential programming concepts, including variables, functions, arrays, objects, and DOM manipulation. Build your understanding of JavaScript fundamentals and develop the foundation needed to create interactive web applications."

This is an illustrative response.

### What if we change the temperature?

At 0.2, the description may be more straightforward and predictable.

At 0.9, the description may use more expressive and varied language.

The system instructions remain the same. Only the sampling behaviour changes.

---

# 9. Real-World Example 2: Different AI Chatbot Behaviours

Imagine three companies building three different AI chatbot products.

### Chatbot A: Educational Assistant

System instructions:

```text
You are an educational assistant.

Explain academic concepts in simple language.
Provide examples and avoid unnecessary complexity.
```

Temperature:

```javascript
temperature: 0.2
```

Expected behaviour:

- Focused explanations.
- Consistent answers.
- Less unnecessary variation.

### Chatbot B: Romantic Companion

System instructions:

```text
You are a romantic companion chatbot.

You can participate in affectionate conversations,
romantic discussions and fictional romantic roleplay.

Follow the platform's applicable safety policies.
```

Temperature:

```javascript
temperature: 0.8
```

Expected behaviour:

- More expressive language.
- More varied conversational responses.
- More variation in romantic expressions.

### Chatbot C: General-Purpose Assistant

System instructions:

```text
You are a general-purpose AI assistant.

Help users with programming, education,
writing and everyday questions.

Be clear, helpful and accurate.
```

Temperature:

```javascript
temperature: 0.5
```

Expected behaviour:

- Balanced responses.
- General-purpose assistance.
- Moderate variation.

These are illustrative configurations, not guaranteed outputs.

---

# 10. Does System Role Decide What Content Is Allowed?

This is an important real-world concept.

Different AI chatbot applications can have different content policies.

For example:

- Some chatbots restrict sexual conversations.
- Some allow romantic conversations but restrict explicit sexual content.
- Some adult-oriented applications permit certain adult content.

System instructions can communicate the intended content scope of an application.

However, **the system role alone does not determine everything the AI is allowed to generate.**

There are several factors involved:

### 1. System Instructions

Tell the model how the developer intends the assistant to behave.

### 2. Model Training and Alignment

The underlying model has learned behavioural patterns and safety boundaries during training and alignment.

### 3. Safety Policies and Guardrails

The model provider or application developer can impose content restrictions.

### 4. Application-Level Filtering

Developers can check user inputs and generated outputs using moderation systems and custom validation rules.

### 5. Temperature

Controls the variation of generated responses. It does not grant permission to generate otherwise restricted content.

## Important relationship

Suppose an application permits a particular category of romantic or adult-oriented conversation.

The developer can configure the assistant's intended behaviour through system instructions and applicable safety policies.

Temperature can then influence how varied and expressive the responses are within the permitted scope.

Increasing temperature does not bypass safety restrictions.

---

# 11. Using System Role and Temperature with Groq API

Here is a simplified example using Node.js and the Groq SDK.

```javascript
import Groq from "groq-sdk";
import "dotenv/config";

const groq = new Groq({
    apiKey: process.env.GROQ_API_KEY
});

const completion = await groq.chat.completions.create({

    model: "llama-3.3-70b-versatile",

    messages: [
        {
            role: "system",
            content: `
                You are an AI course description generator.

                Generate professional and engaging
                descriptions for e-learning courses.

                Use simple English.
                Do not invent course topics.
            `
        },
        {
            role: "user",
            content: `
                Generate a description for:

                Course: JavaScript for Beginners
                Level: Beginner
                Topics: Variables, Functions, Arrays, DOM
            `
        }
    ],

    temperature: 0.7,

    max_completion_tokens: 300
});

console.log(completion.choices[0].message.content);
```

### Understanding the important parameters

| Parameter | Responsibility |
|---|---|
| model | Selects which LLM should generate the response. |
| messages | Contains the conversation and instructions. |
| role: system | Defines the assistant's intended behaviour. |
| role: user | Supplies the actual task. |
| temperature | Controls randomness in token selection. |
| max_completion_tokens | Limits the number of generated tokens. |

The Groq API key should remain on the backend and must never be exposed in frontend code.

---

# 12. Choosing Temperature for Different AI Features

Temperature should be selected according to the purpose of the feature.

| AI application feature | Suggested starting temperature |
|---|---:|
| SQL query generation | 0.1–0.2 |
| Structured data extraction | 0.1–0.2 |
| Programming assistant | 0.2–0.4 |
| Customer support chatbot | 0.2–0.4 |
| Educational explanations | 0.3–0.5 |
| Course description generator | 0.6–0.8 |
| Content writing assistant | 0.7–0.9 |
| Creative story generator | 0.9–1.2 |
| Brainstorming assistant | 0.8–1.2 |

These are experimental starting points, not universal best settings.

The developer should test different values using representative inputs and evaluate the results.

---

# 13. Important Limitations and Things to Remember

1. System instructions do not permanently modify or retrain the LLM.
2. System instructions are not an absolute security boundary.
3. Temperature does not directly control intelligence or factual accuracy.
4. High temperature does not guarantee creative or useful responses.
5. Low temperature does not guarantee factually correct responses.
6. Temperature does not override model-provider safety policies.
7. The LLM cannot automatically access your application's database.
8. Important authorization and validation must be implemented in the backend.
9. Different models may support different parameter ranges and behaviours.

---

# 14. Final Summary

| Concept | Remember it as |
|---|---|
| System Role | Defines how the AI should behave. |
| User Role | Provides the task or question. |
| Assistant Role | Represents the AI's responses. |
| Tool Role | Represents results returned by tools. |
| Temperature | Controls randomness in text generation. |
| Low Temperature | More predictable token selection. |
| High Temperature | More varied token selection. |
| Safety Guardrails | Enforce content and behavioural restrictions. |

## The most important takeaway

When developing an AI-powered application, we first decide what kind of assistant we want to build and define its intended behaviour through system instructions.

Then we configure generation parameters such as temperature to influence how the assistant produces its responses.

**System Role defines the intended behaviour. Temperature influences the generation style.**

Together, they help developers configure the behaviour and response characteristics of AI-powered applications.