import tkinter as tk
from tkinter import messagebox

# Standard temperature range of a coffee cup (in degrees)
MIN_STANDARD = 66
MAX_STANDARD = 84


class CoffeeTemperatureException(Exception):
    """Base class for all coffee temperature exceptions."""


class TooHotCoffeeCupException(CoffeeTemperatureException):
    """Raised when the coffee temperature is 85 degrees or more."""
    def __init__(self, temperature):
        self.temperature = temperature
        super().__init__(f"Too Hot Coffee Cup exception! "
                         f"({temperature} degrees is 85 or above)")


class TooColdCoffeeCupException(CoffeeTemperatureException):
    """Raised when the coffee temperature is 65 degrees or less."""
    def __init__(self, temperature):
        self.temperature = temperature
        super().__init__(f"Too Cold Coffee Cup exception! "
                         f"({temperature} degrees is 65 or below)")


def check_coffee(temperature):
    """Raise an exception if the coffee is too hot or too cold."""
    if temperature >= 85:
        raise TooHotCoffeeCupException(temperature)
    if temperature <= 65:
        raise TooColdCoffeeCupException(temperature)
    return f"Coffee is served. Temperature {temperature} degrees is standard."


class CoffeeShopApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Coffee Shop")
        self.root.resizable(False, False)
        self.root.configure(bg="#f5efe6")

        self.temp_var = tk.StringVar()
        self.create_widgets()

    def create_widgets(self):
        tk.Label(self.root, text="COFFEE SHOP", font=("Segoe UI", 16, "bold"),
                 bg="#6F4E37", fg="white", pady=10).grid(row=0, column=0,
                                                       columnspan=2, sticky="ew")

        tk.Label(self.root, text="Coffee Temperature (degrees):", bg="#f5efe6",
                 font=("Segoe UI", 10)).grid(row=1, column=0, padx=12, pady=18)
        tk.Entry(self.root, textvariable=self.temp_var, width=12,
                 font=("Segoe UI", 11)).grid(row=1, column=1, padx=12)

        tk.Label(self.root, text="Standard temperature: 66 to 84 degrees",
                 bg="#f5efe6", fg="#555555",
                 font=("Segoe UI", 9, "italic")).grid(row=2, column=0, columnspan=2)

        btns = tk.Frame(self.root, bg="#f5efe6")
        btns.grid(row=3, column=0, columnspan=2, pady=12)
        tk.Button(btns, text="Serve Coffee", command=self.serve_coffee,
                  bg="#6F4E37", fg="white", font=("Segoe UI", 10, "bold"),
                  width=14, relief="flat").pack(side="left", padx=6)
        tk.Button(btns, text="Reset", command=self.reset, bg="#C55A11",
                  fg="white", font=("Segoe UI", 10, "bold"), width=10,
                  relief="flat").pack(side="left", padx=6)

        self.result_label = tk.Label(self.root, text="", font=("Segoe UI", 11, "bold"),
                                     bg="white", width=42, height=3, wraplength=330,
                                     relief="solid", bd=1)
        self.result_label.grid(row=4, column=0, columnspan=2, padx=12, pady=(0, 14))

    def serve_coffee(self):
        try:
            temperature = int(self.temp_var.get())
            message = check_coffee(temperature)
            self.result_label.config(text=message, fg="#2E7D32")
        except TooHotCoffeeCupException as e:
            print(e)
            self.result_label.config(text=str(e), fg="#C62828")
        except TooColdCoffeeCupException as e:
            print(e)
            self.result_label.config(text=str(e), fg="#1565C0")
        except ValueError:
            messagebox.showerror("Invalid Input",
                                 "Please enter the temperature as a whole number.")

    def reset(self):
        self.temp_var.set("")
        self.result_label.config(text="")


if __name__ == "__main__":
    root = tk.Tk()
    CoffeeShopApp(root)
    root.mainloop()
