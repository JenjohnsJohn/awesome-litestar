def public(record):
    return {key: record[key] for key in ("id", "alias") if key in record}


if __name__ == "__main__":
    assert public({"id": 8, "internal": True}) == {"id": 8}
    assert public({"alias": "", "score": 4}) == {"alias": ""}
    assert public({}) == {}
    print("All examples passed")
