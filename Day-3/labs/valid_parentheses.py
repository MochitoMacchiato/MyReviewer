def is_valid(s):
    stack = []
    validkeyCloser = {
        "(" : ")",
        "[" : "]",
        "{" : "}", 
    }

    for ch in s:
        if ch in validkeyCloser:
            stack.append(ch)
        else:
            if not stack or validkeyCloser[stack.pop()] != ch:
                return False
    return not stack

if __name__ == "__main__":
    cases = [
        ("()", True), ("()[]{}", True), ("(]", False), ("([)]", False),
        ("{[]}", True), ("", True), ("(", False), (")", False),
        (")(", False), ("((", False), ("(((()))", False), ("([{}])", True),
    ]

    passed = 0
    for s, expected in cases:
        got = is_valid(s)
        ok = got == expected
        passed += ok
        print("PASS" if ok else "FAIL", repr(s), "got", got, "expected", expected)
    print(f"{passed}/{len(cases)} passed")