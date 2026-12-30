
import tkinter as tk


class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Calculator")
        self.root.geometry("350x480")
        self.root.resizable(False, False)
        self.root.configure(bg="#20232a")

        self.expression = tk.StringVar()

        display = tk.Entry(
            root,
            textvariable=self.expression,
            font=("Arial", 25),
            justify="right",
            state="readonly",
            readonlybackground="#ffffff",
            fg="#20232a",
            bd=10
        )
        display.pack(fill="x", padx=15, pady=20, ipady=15)

        buttons = [
            ["7", "8", "9", "/"],
            ["4", "5", "6", "*"],
            ["1", "2", "3", "-"],
            ["C", "0", ".", "+"],
            ["DEL", "=", "", ""]
        ]

        for row in buttons:
            frame = tk.Frame(root, bg="#20232a")
            frame.pack(expand=True, fill="both", padx=10)

            for value in row:
                if not value:
                    tk.Label(
                        frame, bg="#20232a"
                    ).pack(side="left", expand=True, fill="both")
                    continue

                button = tk.Button(
                    frame,
                    text=value,
                    font=("Arial", 16, "bold"),
                    bg="#394150",
                    fg="white",
                    activebackground="#53657c",
                    command=lambda v=value: self.click(v)
                )
                button.pack(
                    side="left",
                    expand=True,
                    fill="both",
                    padx=3,
                    pady=3
                )

    def click(self, value):
        if value == "C":
            self.expression.set("")

        elif value == "DEL":
            self.expression.set(self.expression.get()[:-1])

        elif value == "=":
            try:
                result = self.calculate(self.expression.get())
                self.expression.set(str(result))

            except ZeroDivisionError:
                self.expression.set("Cannot divide by zero")

            except (ValueError, SyntaxError):
                self.expression.set("Invalid expression")

        elif self.expression.get() in (
            "Cannot divide by zero",
            "Invalid expression"
        ):
            self.expression.set(value)

        else:
            self.expression.set(self.expression.get() + value)

    @staticmethod
    def calculate(expression):
        allowed = set("0123456789.+-*/ ")

        if not expression or any(
            character not in allowed for character in expression
        ):
            raise ValueError("Invalid input")

        # Evaluate only basic arithmetic expressions.
        return eval(expression, {"__builtins__": {}}, {})


if __name__ == "__main__":
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()
