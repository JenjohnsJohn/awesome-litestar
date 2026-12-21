# Awesome Litestar response DTOs

Separate public profile fields from stored records.

## Decision

Use a return DTO to describe the public representation. Compare excluding one internal field with explicitly selecting the public fields. Add a new internal column and run the same GET through TestClient. An allowlist keeps the response stable as the model grows.

## Reading path

1. [Decide where to declare the response](https://docs.litestar.dev/2/usage/routing/handlers.html)
2. [Configure a DTO](https://docs.litestar.dev/2/usage/dto/0-basic-use.html)
3. [Exercise the route in memory](https://docs.litestar.dev/2/usage/testing.html)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def public(record):
    return {key: record[key] for key in ("id", "alias") if key in record}

assert public({"id": 8, "internal": True}) == {"id": 8}
assert public({"alias": "", "score": 4}) == {"alias": ""}
assert public({}) == {}
```

## Limitations

The projection is shallow. Nested relations need their own public schema and authorization checks. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
