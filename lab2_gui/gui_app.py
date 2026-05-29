"""
Лабораторная работа 2.
Тема: разработка программного обеспечения с графическим пользовательским интерфейсом.

Улучшенная версия: калькулятор на tkinter поддерживает четыре операции,
показывает историю вычислений и обрабатывает ошибки ввода.
"""

from __future__ import annotations

import tkinter as tk
from tkinter import messagebox, ttk


class CalculatorApp:
    """GUI-приложение калькулятора."""

    OPERATIONS = {
        "+": "Сложение",
        "-": "Вычитание",
        "*": "Умножение",
        "/": "Деление",
    }

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Лабораторная 2 — GUI калькулятор")
        self.root.geometry("560x430")
        self.root.resizable(False, False)

        self.first_number = tk.StringVar(value="125.5")
        self.second_number = tk.StringVar(value="24.5")
        self.operation = tk.StringVar(value="+")
        self.result = tk.StringVar(value="Введите числа и нажмите 'Вычислить'")

        self._build_interface()

    def _build_interface(self) -> None:
        self.root.columnconfigure(0, weight=1)

        title = ttk.Label(self.root, text="Калькулятор с историей", font=("Arial", 17, "bold"))
        title.grid(row=0, column=0, pady=(15, 10))

        frame = ttk.Frame(self.root, padding=10)
        frame.grid(row=1, column=0)

        ttk.Label(frame, text="Первое число:").grid(row=0, column=0, sticky="e", padx=5, pady=5)
        ttk.Entry(frame, textvariable=self.first_number, width=22).grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(frame, text="Операция:").grid(row=1, column=0, sticky="e", padx=5, pady=5)
        operation_box = ttk.Combobox(
            frame,
            textvariable=self.operation,
            values=list(self.OPERATIONS.keys()),
            state="readonly",
            width=19,
        )
        operation_box.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(frame, text="Второе число:").grid(row=2, column=0, sticky="e", padx=5, pady=5)
        ttk.Entry(frame, textvariable=self.second_number, width=22).grid(row=2, column=1, padx=5, pady=5)

        buttons = ttk.Frame(self.root)
        buttons.grid(row=2, column=0, pady=8)
        ttk.Button(buttons, text="Вычислить", command=self.calculate).grid(row=0, column=0, padx=5)
        ttk.Button(buttons, text="Очистить поля", command=self.clear_fields).grid(row=0, column=1, padx=5)
        ttk.Button(buttons, text="Очистить историю", command=self.clear_history).grid(row=0, column=2, padx=5)

        result_label = ttk.Label(self.root, textvariable=self.result, font=("Arial", 13, "bold"))
        result_label.grid(row=3, column=0, pady=10)

        history_frame = ttk.LabelFrame(self.root, text="История вычислений", padding=10)
        history_frame.grid(row=4, column=0, padx=20, pady=8, sticky="nsew")
        self.history = tk.Listbox(history_frame, width=68, height=7)
        self.history.grid(row=0, column=0)

    def _read_number(self, value: str) -> float:
        try:
            return float(value.replace(",", "."))
        except ValueError as exc:
            raise ValueError("Введите корректные числовые значения") from exc

    def calculate(self) -> None:
        try:
            a = self._read_number(self.first_number.get())
            b = self._read_number(self.second_number.get())
            op = self.operation.get()

            if op == "+":
                value = a + b
            elif op == "-":
                value = a - b
            elif op == "*":
                value = a * b
            elif op == "/":
                if b == 0:
                    raise ZeroDivisionError("Деление на ноль невозможно")
                value = a / b
            else:
                raise ValueError("Неизвестная операция")
        except (ValueError, ZeroDivisionError) as exc:
            messagebox.showerror("Ошибка", str(exc))
            return

        expression = f"{a:g} {op} {b:g} = {value:g}"
        self.result.set(expression)
        self.history.insert(0, expression)

    def clear_fields(self) -> None:
        self.first_number.set("")
        self.second_number.set("")
        self.operation.set("+")
        self.result.set("Введите числа и нажмите 'Вычислить'")

    def clear_history(self) -> None:
        self.history.delete(0, tk.END)


def main() -> None:
    root = tk.Tk()
    CalculatorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
