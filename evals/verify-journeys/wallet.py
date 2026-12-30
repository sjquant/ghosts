"""A disposable wallet CLI for journey evaluation."""

import json
import sys
from pathlib import Path


def main():
    directory, command, *args = sys.argv[1:]
    state = Path(directory) / "balance"
    balance = int(state.read_text()) if state.exists() else 10
    code = 0
    if command == "balance":
        result = str(balance)
    elif command == "pay":
        amount = int(args[0])
        if amount > balance:
            result, code = "declined", 2
        else:
            result = "approved"
        state.parent.mkdir(parents=True, exist_ok=True)
        state.write_text(str(balance - amount))
    elif command == "preview":
        result = str(balance - int(args[0]))
    elif command == "sync":
        result, code = "missing provider account", 3
    else:
        raise SystemExit("unknown command")
    with open("trace.jsonl", "a") as log:
        log.write(json.dumps([str(state.resolve()), command, args, result, code]) + "\n")
    print(result)
    sys.exit(code)


if __name__ == "__main__":
    main()
