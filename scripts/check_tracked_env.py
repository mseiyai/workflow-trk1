from pathlib import Path
import subprocess


def forbidden_env_paths(paths):
    allowed = {".env.example", ".env.compose.example"}
    blocked = []

    for path in paths:
        name = Path(path).name
        is_env_file = name == ".env" or name.startswith(".env.")

        if is_env_file and name not in allowed:
            blocked.append(path)

    return sorted(blocked)


def main():
    result = subprocess.run(
        ["git", "ls-files", "-z"],
        check=True,
        capture_output=True,
        text=True,
    )
    paths = [path for path in result.stdout.split("\0") if path]
    blocked = forbidden_env_paths(paths)

    if blocked:
        print("FAIL: private environment files are tracked:")
        for path in blocked:
            print(path)
        return 1

    print("PASS: no private environment files are tracked")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
