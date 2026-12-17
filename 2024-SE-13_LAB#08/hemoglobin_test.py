import tkinter as tk
from tkinter import messagebox

# Normal hemoglobin ranges in g/dL: (minimum, maximum)
NORMAL_RANGES = {
    "Man": (13.5, 17.5),
    "Woman": (12.0, 15.5),
    "Child": (11.5, 15.5),
}


class HemoglobinException(Exception):
    """Base class for hemoglobin exceptions."""


class LowHemoglobinException(HemoglobinException):
    """Raised when the Hb level is below the normal range."""
    def __init__(self, group, level, low, high):
        super().__init__(f"Low Hemoglobin exception! {level} g/dL is below the "
                         f"normal range for a {group.lower()} ({low} - {high} g/dL).")


class HighHemoglobinException(HemoglobinException):
    """Raised when the Hb level is above the normal range."""
    def __init__(self, group, level, low, high):
        super().__init__(f"High Hemoglobin exception! {level} g/dL is above the "
                         f"normal range for a {group.lower()} ({low} - {high} g/dL).")


def check_hemoglobin(group, level):
    """Raise an exception if the Hb level is outside the normal range."""
    low, high = NORMAL_RANGES[group]
    if level < low:
        raise LowHemoglobinException(group, level, low, high)
    if level > high:
        raise HighHemoglobinException(group, level, low, high)
    return (f"Hemoglobin level {level} g/dL is NORMAL for a {group.lower()} "
            f"({low} - {high} g/dL).")


class HemoglobinApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Hemoglobin Test")
        self.root.resizable(False, False)
        self.root.configure(bg="#fdf2f2")

        self.name_var = tk.StringVar()
        self.group_var = tk.StringVar(value="Man")
        self.hb_var = tk.StringVar()
        self.create_widgets()

    def create_widgets(self):
        tk.Label(self.root, text="HEMOGLOBIN (Hb) TEST", font=("Segoe UI", 16, "bold"),
                 bg="#B71C1C", fg="white", pady=10).grid(row=0, column=0,
                                                       columnspan=2, sticky="ew")

        form = tk.LabelFrame(self.root, text=" Patient Details ",
                             font=("Segoe UI", 10, "bold"), bg="#fdf2f2",
                             padx=12, pady=10)
        form.grid(row=1, column=0, columnspan=2, padx=12, pady=10, sticky="ew")

        tk.Label(form, text="Patient Name:", bg="#fdf2f2",
                 font=("Segoe UI", 10)).grid(row=0, column=0, sticky="w", pady=5)
        tk.Entry(form, textvariable=self.name_var, width=24,
                 font=("Segoe UI", 10)).grid(row=0, column=1, padx=8)

        tk.Label(form, text="Patient Type:", bg="#fdf2f2",
                 font=("Segoe UI", 10)).grid(row=1, column=0, sticky="w", pady=5)
        radios = tk.Frame(form, bg="#fdf2f2")
        radios.grid(row=1, column=1, sticky="w", padx=8)
        for group in NORMAL_RANGES:
            tk.Radiobutton(radios, text=group, variable=self.group_var, value=group,
                           bg="#fdf2f2", font=("Segoe UI", 10)).pack(side="left")

        tk.Label(form, text="Hb Level (g/dL):", bg="#fdf2f2",
                 font=("Segoe UI", 10)).grid(row=2, column=0, sticky="w", pady=5)
        tk.Entry(form, textvariable=self.hb_var, width=24,
                 font=("Segoe UI", 10)).grid(row=2, column=1, padx=8)

        btns = tk.Frame(self.root, bg="#fdf2f2")
        btns.grid(row=2, column=0, columnspan=2, pady=4)
        tk.Button(btns, text="Check Result", command=self.check_result,
                  bg="#B71C1C", fg="white", font=("Segoe UI", 10, "bold"),
                  width=14, relief="flat").pack(side="left", padx=6)
        tk.Button(btns, text="Reset", command=self.reset, bg="#C55A11",
                  fg="white", font=("Segoe UI", 10, "bold"), width=10,
                  relief="flat").pack(side="left", padx=6)

        self.result_label = tk.Label(self.root, text="", font=("Segoe UI", 10, "bold"),
                                     bg="white", width=46, height=4, wraplength=340,
                                     relief="solid", bd=1)
        self.result_label.grid(row=3, column=0, columnspan=2, padx=12, pady=12)

    def check_result(self):
        name = self.name_var.get().strip()
        if not name:
            messagebox.showwarning("Missing Data", "Please enter the patient name.")
            return
        try:
            level = float(self.hb_var.get())
            if level <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid Input",
                                 "Hb level must be a number greater than 0.")
            return

        group = self.group_var.get()
        try:
            message = check_hemoglobin(group, level)
            self.result_label.config(text=f"Patient: {name}\n{message}", fg="#2E7D32")
        except LowHemoglobinException as e:
            print(e)
            self.result_label.config(text=f"Patient: {name}\n{e}", fg="#C62828")
        except HighHemoglobinException as e:
            print(e)
            self.result_label.config(text=f"Patient: {name}\n{e}", fg="#E65100")

    def reset(self):
        self.name_var.set("")
        self.group_var.set("Man")
        self.hb_var.set("")
        self.result_label.config(text="")


if __name__ == "__main__":
    root = tk.Tk()
    HemoglobinApp(root)
    root.mainloop()
