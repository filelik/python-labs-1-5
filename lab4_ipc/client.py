"""
Лабораторная работа 4.
Тема: межпроцессные взаимодействия.

Вторая программа: TCP-клиент. Клиент отправляет JSON-запрос серверу
и выводит полученный JSON-ответ.
"""

from __future__ import annotations

import argparse
import json
import socket
from typing import Any


def send_request(host: str, port: int, command: str, message: str) -> dict[str, Any]:
    payload = {"command": command, "message": message}
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        client_socket.connect((host, port))
        client_socket.sendall(json.dumps(payload, ensure_ascii=False).encode("utf-8"))
        raw = client_socket.recv(4096)
    return json.loads(raw.decode("utf-8"))


def main() -> None:
    parser = argparse.ArgumentParser(description="TCP JSON-клиент")
    parser.add_argument("command", nargs="?", default="stats", choices=["ping", "upper", "reverse", "stats", "time"])
    parser.add_argument("message", nargs="?", default="Привет от клиента")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=5000)
    args = parser.parse_args()

    print(f"Отправка запроса: command={args.command}, message={args.message!r}")
    response = send_request(args.host, args.port, args.command, args.message)
    print("Ответ сервера:")
    print(json.dumps(response, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
