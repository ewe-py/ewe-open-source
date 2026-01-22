# Ewe.py

**A Python framework prioritizing explicit control over convention.**

Ewe.py is designed for developers who require structural clarity and stability in their applications. It eliminates "magic" in favor of explicit, type-safe flows and autonomous services.

## The Explicit Interface

Ewe.py replaces implicit request/response cycles with explicit logic flows. You define *data movement*, not just endpoints.

```python
from ewe import flow
from app.schemas import UserData
from app.services import UserService

# Define an explicit flow
result = (
    flow.start(request.data)
    .validate(UserData)
    .transform(UserService.normalize_input)
    .execute(UserService.create_user)
    .emit("USER_CREATED")
)
```

## Core Philosophy

1.  **Control over Convenience**: No hidden behavior. Every import and operation is explicit.
2.  **Flows, not Files**: Logic is structured around data flows, separate from delivery mechanisms (HTTP/CLI).
3.  **Unbreakable**: Core components are designed to isolate failures and recover autonomously.

## Project Status

**Current Status**: Pre-Alpha (v0.1.0-dev)

- Core philosophy is stable.
- APIs are subject to change.
- Not yet ready for production use.

## Contributing

We welcome contributions that align with our focus on clarity and modularity. Please review [CONTRIBUTING.md](CONTRIBUTING.md) for our strict coding standards (e.g., max 25 lines per function).

## License

This project is dual-licensed under either of the following licenses, at your option:
* [Apache License, Version 2.0](LICENSE-APACHE)
* [MIT License](LICENSE-MIT)
