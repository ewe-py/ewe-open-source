# The Ewe.py Philosophy

**"Magic is just debt you haven't paid yet."**

Ewe.py was built on a single premise: Python frameworks have optimized too far for convenience, at the cost of clarity and control. We are reversing that trend.

## 1. Explicit > Implicit

Most modern frameworks rely heavily on "magic":
- Global state
- Thread-local context
- Implicit dependency injection
- Auto-magical request binding

These features save you 10 seconds of typing today, but cost you 10 hours of debugging next month.

**Ewe.py Approach**:
- data is passed explicitly between functions.
- Context is a visible arguments, not a hidden global.
- "Boilerplate" that adds clarity is good boilerplate.

## 2. Flows > Files

Traditional frameworks force you to think in terms of files: `controllers.py`, `models.py`, `service.py`. This scatters your logic across the codebase.

**Ewe.py Approach**:
We structure logic around **Flows**. A flow is a linear, readable description of a data journey.

```python
# You can read the entire logic in one place
(
    flow.start(request)
    .validate(Schema)
    .execute(db.save)
    .emit("saved")
)
```

## 3. Control > Convenience

Convenience is guessing what you want. Control is doing exactly what you say.

- **Convenience**: "I'll try to connect to the database automatically using environment variables I guessed."
- **Control**: "You explicitly told me to connect using this config object, so I will."

We choose control.

## 4. Unbreakable

Software shouldn't be fragile. Ewe.py components are designed to be autonomous. They monitor themselves, report their own health, and recover from failures without manual intervention.

---

**This is why Ewe.py exists.** Not to be the fastest or the easiest, but to be the most reliable and understandable.
