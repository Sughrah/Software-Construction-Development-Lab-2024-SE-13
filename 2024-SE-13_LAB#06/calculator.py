import tkinter as tk


class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.resizable(False, False)
        self.root.configure(bg="#f3f3f3")

        # Calculator state
        self.current = "0"        # number currently shown on screen
        self.first = None         # first operand
        self.operator = None      # pending operator
        self.new_number = True    # next digit starts a fresh number

        self.display_var = tk.StringVar(value="0")
        self.create_widgets()

    # ---------------------------------------------------------- GUI
    def create_widgets(self):
        display = tk.Entry(
            self.root, textvariable=self.display_var, font=("Segoe UI", 16),
            justify="right", bd=1, relief="solid", state="readonly",
            readonlybackground="white"
        )
        display.grid(row=0, column=0, columnspan=5, padx=8, pady=8,
                     ipady=8, sticky="nsew")

        # (text, row, column, rowspan, columnspan, command)
        buttons = [
            ("7", 1, 0, 1, 1, lambda: self.press_digit("7")),
            ("8", 1, 1, 1, 1, lambda: self.press_digit("8")),
            ("9", 1, 2, 1, 1, lambda: self.press_digit("9")),
            ("/", 1, 3, 1, 1, lambda: self.press_operator("/")),
            ("CE", 1, 4, 1, 1, self.clear_entry),

            ("4", 2, 0, 1, 1, lambda: self.press_digit("4")),
            ("5", 2, 1, 1, 1, lambda: self.press_digit("5")),
            ("6", 2, 2, 1, 1, lambda: self.press_digit("6")),
            ("*", 2, 3, 1, 1, lambda: self.press_operator("*")),
            ("C", 2, 4, 1, 1, self.clear_all),

            ("1", 3, 0, 1, 1, lambda: self.press_digit("1")),
            ("2", 3, 1, 1, 1, lambda: self.press_digit("2")),
            ("3", 3, 2, 1, 1, lambda: self.press_digit("3")),
            ("-", 3, 3, 1, 1, lambda: self.press_operator("-")),
            ("=", 3, 4, 2, 1, self.calculate),

            ("0", 4, 0, 1, 2, lambda: self.press_digit("0")),
            (".", 4, 2, 1, 1, self.press_dot),
            ("+", 4, 3, 1, 1, lambda: self.press_operator("+")),
        ]

        for text, r, c, rs, cs, cmd in buttons:
            tk.Button(
                self.root, text=text, font=("Segoe UI", 12), width=4, height=2,
                bg="#fbfbfb", activebackground="#e5e5e5", relief="groove",
                command=cmd
            ).grid(row=r, column=c, rowspan=rs, columnspan=cs,
                   padx=3, pady=3, sticky="nsew")

        for i in range(5):
            self.root.grid_columnconfigure(i, weight=1)

    # ---------------------------------------------------------- Logic
    def update_display(self):
        self.display_var.set(self.current)

    def press_digit(self, digit):
        if self.current == "Error":
            self.clear_all()
        if self.new_number or self.current == "0":
            self.current = digit
            self.new_number = False
        else:
            self.current += digit
        self.update_display()

    def press_dot(self):
        if self.current == "Error":
            self.clear_all()
        if self.new_number:
            self.current = "0."
            self.new_number = False
        elif "." not in self.current:
            self.current += "."
        self.update_display()

    def press_operator(self, op):
        if self.current == "Error":
            return
        # chain operations: 5 + 3 + ... evaluates 5 + 3 first
        if self.operator and not self.new_number:
            self.calculate()
            if self.current == "Error":
                return
        self.first = float(self.current)
        self.operator = op
        self.new_number = True

    def calculate(self):
        if self.operator is None or self.first is None:
            return
        second = float(self.current)
        try:
            if self.operator == "+":
                result = self.first + second
            elif self.operator == "-":
                result = self.first - second
            elif self.operator == "*":
                result = self.first * second
            else:
                result = self.first / second
            self.current = self.format_number(result)
        except ZeroDivisionError:
            self.current = "Error"
        self.first = None
        self.operator = None
        self.new_number = True
        self.update_display()

    @staticmethod
    def format_number(value):
        if value == int(value):
            return str(int(value))
        return f"{value:.10g}"

    def clear_entry(self):
        """CE - clears only the number currently being typed."""
        self.current = "0"
        self.new_number = True
        self.update_display()

    def clear_all(self):
        """C - resets the whole calculator."""
        self.current = "0"
        self.first = None
        self.operator = None
        self.new_number = True
        self.update_display()


if __name__ == "__main__":
    root = tk.Tk()
    Calculator(root)
    root.mainloop()
