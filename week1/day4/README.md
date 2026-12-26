# Pydantic and JSON Mode in LLM Applications

## 1. The Problem: Raw LLM Text Output

LLMs normally generate natural-language text.

For example, suppose we ask an LLM:

> Extract the customer's name, age, and issue from this message: "My name is Rahul, I'm 22 years old, and I cannot log in."

The LLM might respond:

```text
The customer is Rahul, aged 22, and is experiencing a login issue.
```

This is understandable to humans, but inconvenient for applications.

Our application wants predictable data that it can process programmatically.

For example:

```json
{
    "customer_name": "Rahul",
    "age": 22,
    "issue": "Cannot log in"
}
```

This is the fundamental motivation behind structured output in LLM applications.

---

# 2. What Is Pydantic?

**Pydantic is a Python library used for data validation, parsing, and serialization.**

It allows us to define the expected structure of data and validate actual data against that structure.

It is conceptually similar to Zod in JavaScript.

### Comparison: Pydantic vs Zod

| Python / Pydantic | JavaScript / Zod |
|---|---|
| `BaseModel` | `z.object()` |
| `str` | `z.string()` |
| `int` | `z.number().int()` |
| `float` | `z.number()` |
| `bool` | `z.boolean()` |
| `list[str]` | `z.array(z.string())` |
| `Literal` | `z.enum()` / `z.literal()` |
| `ValidationError` | `ZodError` |
| `model_validate()` | `.parse()` |
| `model_dump()` | Parsed JavaScript object |

Pydantic is a Python data-validation library, not an LLM itself.

It acts as a validation layer between external data and our application.

---

# 3. BaseModel: Defining a Data Structure

`BaseModel` is the foundation of Pydantic.

We create our own model by inheriting from `BaseModel`.

```python
from pydantic import BaseModel

class Student(BaseModel):
    name: str
    age: int
    course: str
```

Understanding the code:

- `BaseModel`: Parent class provided by Pydantic.
- `Student`: Our own model.
- `name: str`: Name must be a string.
- `age: int`: Age must be an integer.
- `course: str`: Course must be a string.

By inheriting from `BaseModel`, our class receives Pydantic's validation functionality.

### Creating an object

```python
student = Student(
    name="Rahul",
    age=20,
    course="Computer Science"
)
```

Pydantic validates the supplied data when creating the object.

---

# 4. Type Validation and Type Coercion

By default, Pydantic attempts to convert compatible input values into the expected types.

This process is called **type coercion**.

Example:

```python
student = Student(
    name="Rahul",
    age="20",
    course="Computer Science"
)
```

Even though `"20"` is a string, Pydantic can convert it into the integer `20`.

```python
print(student.age)
print(type(student.age))
```

Output:

```text
20
<class 'int'>
```

### Examples

| Input | Expected type | Result |
|---|---|---|
| `"20"` | `int` | Converted to `20` |
| `"twenty"` | `int` | Validation error |
| `20` | `int` | Accepted |
| `20.5` | `int` | Rejected by default |

**Important:** Type coercion is not unlimited. Pydantic only converts values that are compatible with the expected type.

---

# 5. Strict Mode

Sometimes we don't want Pydantic to convert input automatically.

We want the supplied value to already have the correct type.

This is called strict validation.

### Method 1: Strict Types

Pydantic provides types such as:

- `StrictInt`
- `StrictStr`
- `StrictBool`

Example:

```python
from pydantic import BaseModel, StrictInt

class Student(BaseModel):
    name: str
    age: StrictInt
```

Now:

```python
student = Student(
    name="Rahul",
    age="20"
)
```

This raises a `ValidationError`.

Why?

Because `"20"` is a string, not an integer.

But this works:

```python
student = Student(
    name="Rahul",
    age=20
)
```

### Method 2: Strict Mode for the Entire Model

```python
from pydantic import BaseModel, ConfigDict

class Student(BaseModel):
    model_config = ConfigDict(strict=True)

    name: str
    age: int
    course: str
```

Now strict validation is enabled by default for the model's fields.

### Normal Mode vs Strict Mode

| Input | Normal `int` | `StrictInt` |
|---|---|---|
| `20` | Accepted | Accepted |
| `"20"` | Converted to `20` | Rejected |
| `"twenty"` | Rejected | Rejected |
| `20.5` | Rejected | Rejected |

Use normal mode when compatible conversions are useful. Use strict mode when you want to reject type mismatches.

---

# 6. Literal: Restricting Allowed Values

Sometimes a field should accept only a predefined set of values.

For example, an e-learning platform might have three course difficulty levels:

- BEGINNER
- INTERMEDIATE
- ADVANCED

If we define the field as a normal string:

```python
class Course(BaseModel):
    title: str
    difficulty: str
```

Pydantic accepts any string, including `"EXPERT"`.

But we want only three allowed values.

### Using Literal

```python
from typing import Literal
from pydantic import BaseModel

class Course(BaseModel):
    title: str
    difficulty: Literal[
        "BEGINNER",
        "INTERMEDIATE",
        "ADVANCED"
    ]
```

Now:

```python
course = Course(
    title="Python Basics",
    difficulty="BEGINNER"
)
```

This is valid.

But:

```python
course = Course(
    title="Python Basics",
    difficulty="EXPERT"
)
```

Raises a `ValidationError`.

### Connection to Zod

JavaScript:

```javascript
const CourseSchema = z.object({
    title: z.string(),
    difficulty: z.enum([
        "BEGINNER",
        "INTERMEDIATE",
        "ADVANCED"
    ])
});
```

Python:

```python
difficulty: Literal[
    "BEGINNER",
    "INTERMEDIATE",
    "ADVANCED"
]
```

**Use Literal when you want to restrict a field to specific predefined values.**

LLM example:

```python
priority: Literal["LOW", "MEDIUM", "HIGH"]
```

This prevents unexpected priority values from silently entering our application.

---

# 7. Optional Fields and Default Values

By default, fields without defaults are required.

Example:

```python
class Student(BaseModel):
    name: str
    age: int
    course: str
```

If we omit `course`, Pydantic raises a `ValidationError`.

We can make it optional:

```python
from typing import Optional

class Student(BaseModel):
    name: str
    age: int
    course: Optional[str] = None
```

Now `course` can be omitted or set to `None`.

### Important distinction

- `Optional[str]` means the value can be a string or `None`.
- `= None` gives the field a default, allowing it to be omitted.

In modern Python, the same type can be written as:

```python
course: str | None = None
```

---

# 8. model_validate(): Validating Existing Data

In real applications, we often receive data from external sources.

For example:

```python
student_data = {
    "name": "Rahul",
    "age": 20,
    "course": "Computer Science"
}
```

This is a normal Python dictionary.

We want to validate it against our `Student` model.

### Using model_validate()

```python
student = Student.model_validate(student_data)

print(student)
```

Output:

```text
name='Rahul' age=20 course='Computer Science'
```

What happened?

1. We supplied a dictionary.
2. Pydantic checked the data against the model.
3. It validated the fields and values.
4. It returned a validated `Student` object.

### Invalid data example

```python
student_data = {
    "name": "Rahul",
    "age": "twenty",
    "course": "Computer Science"
}

student = Student.model_validate(student_data)
```

This raises a `ValidationError`.

### Connection to Zod

JavaScript:

```javascript
const student = StudentSchema.parse(studentData);
```

Python:

```python
student = Student.model_validate(student_data)
```

Both validate external data and return a parsed result.

---

# 9. model_dump(): Converting a Model into a Dictionary

After validating data, we may want to convert the Pydantic object back into a normal Python dictionary.

That's what `model_dump()` does.

Example:

```python
student = Student(
    name="Rahul",
    age=20,
    course="Computer Science"
)

student_data = student.model_dump()

print(student_data)
print(type(student_data))
```

Output:

```python
{
    'name': 'Rahul',
    'age': 20,
    'course': 'Computer Science'
}

<class 'dict'>
```

Now `student_data` is a normal Python dictionary, not a Pydantic object.

### model_dump_json()

Pydantic also provides:

```python
student_json = student.model_dump_json()

print(student_json)
```

Output:

```json
{"name":"Rahul","age":20,"course":"Computer Science"}
```

### Difference

| Method | Returns |
|---|---|
| `model_dump()` | Python dictionary (`dict`) |
| `model_dump_json()` | JSON string (`str`) |

Remember:

- Python dictionary and JSON are not the same thing.
- A dictionary is a Python data structure.
- JSON is a language-independent data-interchange format.

---

# 10. ValidationError: Handling Invalid Data

When data doesn't satisfy our model, Pydantic raises a `ValidationError`.

Example:

```python
student = Student(
    name="Rahul",
    age="twenty",
    course="Computer Science"
)
```

The program raises an exception.

We can handle it using Python's `try` and `except`.

### Error handling

```python
from pydantic import ValidationError

try:
    student = Student(
        name="Rahul",
        age="twenty",
        course="Computer Science"
    )

    print(student)

except ValidationError as error:
    print("Invalid student data!")
    print(error)
```

### JavaScript vs Python

| JavaScript | Python |
|---|---|
| `try` | `try` |
| `catch` | `except` |
| `finally` | `finally` |
| `throw` | `raise` |

### Inspecting validation errors

Pydantic provides useful methods:

```python
except ValidationError as error:
    print(error.errors())
```

`errors()` returns a list of dictionaries containing details about validation failures.

These details can include:

- Field where the error occurred.
- Type of validation error.
- Input value that failed.
- Expected value or type.

We can also use:

```python
error.json()
```

This returns the validation error information as a JSON string.

### Why is this important?

LLMs can return incorrect, incomplete, or unexpected data.

Instead of allowing invalid data into our application, we catch the error and decide how to handle it.

---

# 11. What Is JSON Mode?

Now we move from Pydantic to the LLM API itself.

Pydantic validates data, but how do we encourage an LLM to return structured JSON instead of ordinary conversational text?

This is where JSON Mode comes in.

**JSON Mode is an API feature that instructs a supported model to return valid JSON-formatted output.**

Example:

Normal LLM response:

```text
The customer is Rahul, aged 22, and has a login problem.
```

Desired JSON response:

```json
{
    "customer_name": "Rahul",
    "age": 22,
    "issue": "Cannot log in"
}
```

The JSON response is much easier for an application to process.

### Example API configuration

For an OpenAI-compatible Chat Completions API:

```python
completion = client.chat.completions.create(
    model="your-model",
    messages=[
        {
            "role": "user",
            "content": "Extract the customer name and age from: My name is Rahul and I am 22."
        }
    ],
    response_format={
        "type": "json_object"
    }
)
```

The important part is:

```python
response_format={
    "type": "json_object"
}
```

This enables JSON Mode for supported models and APIs.

The exact syntax and availability depend on the provider and model.

---

# 12. JSON Mode Does Not Guarantee Correct Data

This is one of the most important concepts.

Suppose an LLM returns:

```json
{
    "customer_name": "Rahul",
    "age": "twenty-two"
}
```

This is valid JSON syntax.

But our application expects:

```python
class Customer(BaseModel):
    customer_name: str
    age: int
```

The `age` field contains a string instead of an integer.

JSON Mode does not guarantee that every value has the correct type or meaning.

This is why we need Pydantic.

### JSON Mode vs Pydantic

| JSON Mode | Pydantic |
|---|---|
| LLM API feature | Python library |
| Controls output format | Validates returned data |
| Generates JSON-formatted output | Checks fields and types |
| Doesn't guarantee our expected schema | Validates against our defined model |

---

# 13. JSON Mode vs Structured Outputs

These are related but different features.

| Feature | JSON Mode | Structured Outputs |
|---|---|---|
| Valid JSON syntax | Yes | Yes |
| Follows supplied JSON Schema | Not guaranteed | Enforced for supported schemas and models |
| Application-specific business rules | Not guaranteed | Still require application validation |

Structured Outputs provides stronger schema adherence than basic JSON Mode.

However, even schema-constrained output cannot guarantee that the extracted information is factually correct.

For example, an LLM might return an integer age of `22` even when the customer's actual age is different.

We still need application-level checks.

---

# 14. Practical Example: Customer Information Extraction

Now let's combine everything.

### Our goal

A customer sends a natural-language message.

The LLM extracts the relevant information and returns structured JSON.

Pydantic validates that JSON before our application uses it.

### Step 1: Define the Pydantic model

```python
from typing import Literal
from pydantic import BaseModel

class CustomerInfo(BaseModel):
    customer_name: str
    age: int
    issue: str
    priority: Literal["LOW", "MEDIUM", "HIGH"]
```

This defines the exact structure expected by our application.

### Step 2: Prepare the customer message

```python
customer_message = """
Hi, I'm Rahul. I'm 22 years old.
I cannot log in to my account.
This is quite urgent.
"""
```

### Step 3: Prepare the LLM prompt

```python
prompt = f"""
Extract customer information from this message.

Return these fields:
- customer_name
- age
- issue
- priority

Priority must be LOW, MEDIUM, or HIGH.

Customer message:
{customer_message}
"""
```

We send this prompt to an LLM API with JSON Mode enabled.

### Step 4: Assume the LLM returns this JSON

For learning purposes, we'll simulate the API response:

```python
llm_response = """
{
    "customer_name": "Rahul",
    "age": 22,
    "issue": "Cannot log in to my account",
    "priority": "HIGH"
}
"""
```

### Step 5: Convert JSON into a Python dictionary

Python provides a built-in module called `json`.

```python
import json

customer_data = json.loads(llm_response)

print(type(customer_data))
```

Output:

```text
<class 'dict'>
```

`json.loads()` converts a JSON string into a Python object, which in this case is a dictionary.

### Step 6: Validate using Pydantic

```python
from pydantic import ValidationError

try:
    customer = CustomerInfo.model_validate(customer_data)

    print(customer)

except ValidationError as error:
    print("Invalid LLM response!")
    print(error.errors())
```

If everything is valid, we get a Pydantic object.

### Step 7: Access validated information

```python
print(customer.customer_name)
print(customer.age)
print(customer.issue)
print(customer.priority)
```

Output:

```text
Rahul
22
Cannot log in to my account
HIGH
```

Now our application can safely use the validated structure, subject to any additional business rules.

---

# 15. What Happens If the LLM Returns Invalid Data?

Suppose the LLM returns:

```json
{
    "customer_name": "Rahul",
    "age": 22,
    "issue": "Login problem",
    "priority": "URGENT"
}
```

But our Pydantic model allows only:

```python
priority: Literal["LOW", "MEDIUM", "HIGH"]
```

When we execute:

```python
customer = CustomerInfo.model_validate(customer_data)
```

Pydantic raises a `ValidationError`.

Why?

Because `"URGENT"` is not an allowed value.

The JSON syntax is valid, but the application-level structure is not valid according to our model.

This is exactly why both JSON formatting and data validation are useful.

---

# 16. Complete LLM Data Processing Pipeline

The complete flow looks like this:

```text
Customer Message
       |
       v
     LLM API
       |
       v
    JSON Mode
       |
       v
  JSON Response (string)
       |
       v
    json.loads()
       |
       v
 Python Dictionary
       |
       v
Pydantic model_validate()
       |
       v
 Validation Success?
       |
       +------ Yes ------> Validated Pydantic Object
       |                            |
       |                            v
       |                    Application Logic
       |
       +------ No -------> ValidationError
                                    |
                                    v
                            Error Handling
```

A production application should also handle API failures, malformed JSON, missing information, and business-rule violations.

---

# 17. Temperature and Structured Output Reliability

Temperature controls the randomness of token sampling during LLM generation.

- Low temperature: More predictable and consistent responses.
- High temperature: More variation in generated responses.

For structured extraction tasks, a low temperature is often useful because we generally want consistent results rather than creative responses.

However:

**Temperature = 0 does not guarantee correctness.**

Even at temperature zero, an LLM can extract incorrect information or misunderstand a message.

Pydantic and schema-constrained output help control structure, not factual accuracy.

---

# 18. Important Python Functions and Concepts

| Function / Concept | Purpose |
|---|---|
| `BaseModel` | Define a Pydantic model |
| `StrictInt` | Require a strict integer |
| `ConfigDict(strict=True)` | Enable strict validation |
| `Literal` | Restrict allowed values |
| `Optional` | Allow a value to be `None` |
| `model_validate()` | Validate external Python data |
| `model_dump()` | Convert model to dictionary |
| `model_dump_json()` | Convert model to JSON string |
| `ValidationError` | Pydantic validation exception |
| `.errors()` | Get structured error details |
| `.json()` | Get error details as JSON text |
| `json.loads()` | JSON string to Python object |
| `json.dumps()` | Python object to JSON string |
| `try/except` | Handle exceptions |

---

# 19. Important Terms to Remember

**Schema:** A definition of the expected structure and rules for data.

**Validation:** Checking whether data satisfies specified rules.

**Type coercion:** Converting a compatible input value into the expected type.

**Strict validation:** Rejecting values that don't already have the required type.

**Serialization:** Converting an object into a format suitable for storage or transfer.

**Deserialization:** Converting serialized data back into a usable object.

**JSON Mode:** An LLM API feature for generating JSON-formatted output.

**Structured Outputs:** A feature that enforces a supplied JSON Schema for supported models and schemas.

**ValidationError:** An exception raised when data fails Pydantic validation.

---

# 20. Final Mental Model

Remember these responsibilities:

| Component | Responsibility |
|---|---|
| LLM | Understand the user's natural-language message and generate information |
| JSON Mode | Produce JSON-formatted output |
| `json.loads()` | Convert JSON text into a Python object |
| Pydantic | Validate and parse data against our expected model |
| `try/except` | Handle validation failures |
| Application | Use validated data to perform actual work |

The key idea:

**LLMs are good at understanding and generating language, but applications need predictable data. Pydantic helps bridge that gap by validating the information returned by an LLM.**

