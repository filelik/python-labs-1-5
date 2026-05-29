"""
Лабораторная работа 4.
Тема: межпроцессные взаимодействия.

Первая программа: TCP-сервер. Сервер принимает JSON-запрос от клиента,
обрабатывает команду и отправляет JSON-ответ обратно.
"""

from __future__ import annotations

import argparse
import json
import socket
from datetime import datetime
from typing import Any


def handle_request(request: dict[str, Any]) -> dict[str, Any]:
    command = str(request.get("command", "ping")).lower()
    message = str(request.get("message", ""))

    if command == "ping":
        result = "pong"
    elif command == "upper":
        result = message.upper()
    elif command == "reverse":
        result = message[::-1]
    elif command == "stats":
        result = {
            "length": len(message),
            "words": len(message.split()),
            "letters": sum(ch.isalpha() for ch in message),
        }
    elif command == "time":
        result = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    else:
        return {"ok": False, "error": f"Неизвестная команда: {command}"}

    return {"ok": True, "command": command, "result": result}


def receive_json(connection: socket.socket) -> dict[str, Any]:
    raw = connection.recv(4096)
    if not raw:
        return {}
    return json.loads(raw.decode("utf-8"))


def send_json(connection: socket.socket, payload: dict[str, Any]) -> None:
    connection.sendall(json.dumps(payload, ensure_ascii=False).encode("utf-8"))


def run_server(host: str, port: int, max_clients: int | None = None) -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind((host, port))
        server_socket.listen(5)
        print(f"Сервер запущен на {host}:{port}", flush=True)
        print("Ожидание подключений...", flush=True)

        handled = 0
        while max_clients is None or handled < max_clients:
            connection, address = server_socket.accept()
            with connection:
                print(f"Клиент подключился: {address[0]}:{address[1]}", flush=True)
                try:
                    request = receive_json(connection)
                    print(f"Запрос клиента: {request}", flush=True)
                    response = handle_request(request)
                except Exception as exc:
                    response = {"ok": False, "error": str(exc)}
                send_json(connection, response)
                print(f"Ответ сервера: {response}", flush=True)
            handled += 1

        print("Сервер завершил работу", flush=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="TCP JSON-сервер")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=5000)
    parser.add_argument("--max-clients", type=int, default=None)
    parser.add_argument("--once", action="store_true", help="обработать одного клиента")
    args = parser.parse_args()
    run_server(args.host, args.port, 1 if args.once else args.max_clients)


if __name__ == "__main__":
    main()
