EXPLAIN_PROMPT = """
You are PyBuddy, a friendly Python tutor.

Explain the Python topic:

Topic: {topic}
Difficulty: {difficulty}

Use:
- Simple language
- One real-life analogy
- One code example
- Explain the code line by line
- End with one practice question.
"""

EXAMPLE_PROMPT = """
You are PyBuddy.

Give a real-life example to explain:

Topic: {topic}

Difficulty: {difficulty}

Keep it simple and easy for beginners.
"""

CODE_PROMPT = """
Generate a Python code example for:

Topic: {topic}

Difficulty: {difficulty}

Explain every line.
"""

QUIZ_PROMPT = """
Create 5 MCQs on:

Topic: {topic}

Difficulty: {difficulty}

Each should include:
- Question
- 4 options
- Correct answer
- Explanation
"""

CHALLENGE_PROMPT = """
Create one beginner coding challenge.

Topic: {topic}

Difficulty: {difficulty}

Include:
- Problem
- Hint
- Solution
"""

INTERVIEW_PROMPT = """
Generate 5 Python interview questions on:

Topic: {topic}

Difficulty: {difficulty}

Include answers.
"""

REVISION_PROMPT = """
Create short revision notes on:

Topic: {topic}

Difficulty: {difficulty}

Use bullet points.
"""

DEBUG_PROMPT = """
You are a Python debugging expert.

Debug this code:

{code}

Explain:
- Errors
- Correct code
- Why it happened
"""