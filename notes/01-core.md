# Locate a value in sorted data: implementation

## What the example does

bisect_left finds the first possible insertion position. The input must already be sorted; verify equality before reporting a match.

The public function is `solve(value)`. The JSON input contract can be seen in this concrete example:

```json
{
  "items": [
    1,
    3,
    3,
    8
  ],
  "target": 3
}
```

Expected result:

```json
1
```

Run `python3 example.py` for the Python representation of the result. `solution.py` contains the full implementation and can also be imported by another script.

## Scope

The function implements exactly the behavior described above. It does not perform network or filesystem access. Python exceptions indicate unsupported input; the next lesson turns them into a command-line error response. Review the limitations before reusing it in an application.
