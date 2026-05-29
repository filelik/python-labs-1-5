"""Демонстрационный запуск сервера и нескольких клиентов."""

from __future__ import annotations

import subprocess
import sys
import time

PORT = 5055


def main() -> None:
    server = subprocess.Popen(
        [sys.executable, "server.py", "--port", str(PORT), "--max-clients", "3"],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding="utf-8",
    )
    time.sleep(0.7)

    commands = [
        ["stats", "Привет от клиента"],
        ["upper", "межпроцессное взаимодействие"],
        ["reverse", "Python"],
    ]
    for command in commands:
        result = subprocess.run(
            [sys.executable, "client.py", command[0], command[1], "--port", str(PORT)],
            text=True,
            encoding="utf-8",
            capture_output=True,
            check=True,
        )
        print(result.stdout.strip())

    server.wait(timeout=5)
    print("\n--- Вывод сервера ---")
    print(server.stdout.read().strip() if server.stdout else "")


if __name__ == "__main__":
    main()
