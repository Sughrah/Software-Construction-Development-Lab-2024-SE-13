import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime

# Predetermined price (Rs. per square foot) for each carpet type
CARPET_PRICES = {
    "Nylon Carpet": 150,
    "Polyester Carpet": 200,
    "Shaggy Carpet": 300,
    "Wool Carpet": 350,
    "Persian Carpet": 600,
}

TAX_LIMIT = 30000    # cost below this gets the lower tax
LOW_TAX = 0.10       # 10% tax if cost < Rs. 30000
HIGH_TAX = 0.15      # 15% tax otherwise
INVOICE_WIDTH = 56


def calculate_cost(length, width, carpet_type):
    """Return area, rate, subtotal, tax and final total."""
    area = length * width
    rate = CARPET_PRICES[carpet_type]
    subtotal = area * rate
    tax_rate = LOW_TAX if subtotal < TAX_LIMIT else HIGH_TAX
    tax = subtotal * tax_rate
    return {
        "area": area,
        "rate": rate,
        "subtotal": subtotal,
        "tax_rate": tax_rate,
        "tax": tax,
        "total": subtotal + tax,
    }


def money(value):
    return f"Rs. {value:,.2f}"


def build_invoice(customer, length, width, carpet_type, r, invoice_no, when):
    w = INVOICE_WIDTH

    def row(label, value):
        return f"{label:<16}{value:>{w - 16}}"

    bar = "=" * w
    thin = "-" * w
    lines = [
        bar,
        "ROYAL CARPET HOUSE".center(w),
        "Main Bazaar, Muzaffarabad, AJK".center(w),
        bar,
        "SALES INVOICE".center(w),
        thin,
        row("Invoice No:", f"INV-{invoice_no}"),
        row("Date:", when.strftime("%d-%m-%Y  %I:%M %p")),
        row("Customer:", customer),
        thin,
        "ITEM DETAILS".center(w),
        thin,
        row("Carpet Type:", carpet_type),
        row("Room Size:", f"{length:g} ft x {width:g} ft"),
        row("Area:", f"{r['area']:.2f} sq ft"),
        row("Rate:", f"{money(r['rate'])} / sq ft"),
        thin,
        row("Sub Total:", money(r["subtotal"])),
        row(f"Tax ({r['tax_rate'] * 100:.0f}%):", money(r["tax"])),
        bar,
        row("TOTAL:", money(r["total"])),
        bar,
        "Thank you for shopping with us!".center(w),
        bar,
    ]
    return "\n".join(lines)


class CarpetEstimator:
    invoice_counter = 1000

    def __init__(self, root):
        self.root = root
        self.root.title("Carpet Cost Estimator")
        self.root.resizable(False, False)
        self.root.configure(bg="#f0f0f0")

        self.name_var = tk.StringVar()
        self.length_var = tk.StringVar()
        self.width_var = tk.StringVar()
        self.type_var = tk.StringVar(value=list(CARPET_PRICES)[0])
        self.result_vars = {k: tk.StringVar(value="-") for k in
                            ("area", "rate", "subtotal", "tax", "total")}
        self.create_widgets()

    # ---------------------------------------------------------- GUI
    def create_widgets(self):
        tk.Label(self.root, text="CARPET COST ESTIMATOR",
                 font=("Segoe UI", 16, "bold"), bg="#1F3864", fg="white",
                 pady=10).grid(row=0, column=0, columnspan=2, sticky="ew")

        form = tk.LabelFrame(self.root, text=" Customer & Room Details ",
                             font=("Segoe UI", 10, "bold"), bg="#f0f0f0",
                             padx=12, pady=10)
        form.grid(row=1, column=0, columnspan=2, padx=12, pady=10, sticky="ew")

        fields = [("Customer Name:", self.name_var),
                  ("Room Length (ft):", self.length_var),
                  ("Room Width (ft):", self.width_var)]
        for i, (text, var) in enumerate(fields):
            tk.Label(form, text=text, bg="#f0f0f0",
                     font=("Segoe UI", 10)).grid(row=i, column=0, sticky="w", pady=4)
            tk.Entry(form, textvariable=var, width=26,
                     font=("Segoe UI", 10)).grid(row=i, column=1, pady=4, padx=8)

        tk.Label(form, text="Carpet Type:", bg="#f0f0f0",
                 font=("Segoe UI", 10)).grid(row=3, column=0, sticky="w", pady=4)
        combo = ttk.Combobox(form, textvariable=self.type_var, width=24,
                             values=list(CARPET_PRICES), state="readonly",
                             font=("Segoe UI", 10))
        combo.grid(row=3, column=1, pady=4, padx=8)
        combo.bind("<<ComboboxSelected>>", self.show_rate)

        self.rate_label = tk.Label(form, text="", bg="#f0f0f0", fg="#555555",
                                   font=("Segoe UI", 9, "italic"))
        self.rate_label.grid(row=4, column=1, sticky="w", padx=8)
        self.show_rate()

        btns = tk.Frame(self.root, bg="#f0f0f0")
        btns.grid(row=2, column=0, columnspan=2, pady=4)
        for text, cmd, color in [("Calculate", self.calculate, "#2E75B6"),
                                 ("Generate Invoice", self.generate_invoice, "#548235"),
                                 ("Reset", self.reset, "#C55A11")]:
            tk.Button(btns, text=text, command=cmd, bg=color, fg="white",
                      font=("Segoe UI", 10, "bold"), width=15,
                      relief="flat", pady=4).pack(side="left", padx=5)

        res = tk.LabelFrame(self.root, text=" Cost Estimate ",
                            font=("Segoe UI", 10, "bold"), bg="#f0f0f0",
                            padx=12, pady=10)
        res.grid(row=3, column=0, columnspan=2, padx=12, pady=10, sticky="ew")
        labels = [("Area (sq ft):", "area"), ("Rate (Rs./sq ft):", "rate"),
                  ("Sub Total:", "subtotal"), ("Tax:", "tax"),
                  ("Final Cost:", "total")]
        for i, (text, key) in enumerate(labels):
            bold = ("Segoe UI", 11, "bold") if key == "total" else ("Segoe UI", 10)
            tk.Label(res, text=text, bg="#f0f0f0", font=bold).grid(row=i, column=0, sticky="w", pady=2)
            tk.Label(res, textvariable=self.result_vars[key], bg="#f0f0f0",
                     font=bold, anchor="e", width=24).grid(row=i, column=1, sticky="e")

    # ---------------------------------------------------------- Logic
    def show_rate(self, event=None):
        rate = CARPET_PRICES[self.type_var.get()]
        self.rate_label.config(text=f"Price: Rs. {rate} per sq ft")

    def read_inputs(self):
        """Validate the form and return (length, width) or None."""
        if not self.name_var.get().strip():
            messagebox.showwarning("Missing Data", "Please enter the customer name.")
            return None
        try:
            length = float(self.length_var.get())
            width = float(self.width_var.get())
        except ValueError:
            messagebox.showerror("Invalid Input", "Length and width must be numbers.")
            return None
        if length <= 0 or width <= 0:
            messagebox.showerror("Invalid Input", "Length and width must be greater than 0.")
            return None
        return length, width

    def calculate(self):
        values = self.read_inputs()
        if values is None:
            return False
        length, width = values
        r = calculate_cost(length, width, self.type_var.get())
        self.result = r
        self.result_vars["area"].set(f"{r['area']:.2f}")
        self.result_vars["rate"].set(f"{r['rate']:.2f}")
        self.result_vars["subtotal"].set(money(r["subtotal"]))
        self.result_vars["tax"].set(f"{money(r['tax'])}  ({r['tax_rate'] * 100:.0f}%)")
        self.result_vars["total"].set(money(r["total"]))
        return True

    def generate_invoice(self):
        if not self.calculate():
            return
        CarpetEstimator.invoice_counter += 1
        text = build_invoice(self.name_var.get().strip(),
                             float(self.length_var.get()), float(self.width_var.get()),
                             self.type_var.get(), self.result,
                             CarpetEstimator.invoice_counter, datetime.now())
        self.show_invoice(text)

    def show_invoice(self, text):
        win = tk.Toplevel(self.root)
        win.title("Invoice")
        win.resizable(False, False)
        box = tk.Text(win, font=("Courier New", 10), width=INVOICE_WIDTH,
                      height=text.count("\n") + 2, bg="white", padx=8, pady=8)
        box.insert("1.0", text)
        box.config(state="disabled")
        box.pack(padx=10, pady=10)

        def save():
            path = filedialog.asksaveasfilename(defaultextension=".txt",
                                                filetypes=[("Text file", "*.txt")],
                                                initialfile="invoice.txt")
            if path:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(text)
                messagebox.showinfo("Saved", "Invoice saved successfully.")

        tk.Button(win, text="Save Invoice", command=save, bg="#548235",
                  fg="white", relief="flat", width=15).pack(pady=(0, 10))

    def reset(self):
        self.name_var.set("")
        self.length_var.set("")
        self.width_var.set("")
        self.type_var.set(list(CARPET_PRICES)[0])
        self.show_rate()
        for var in self.result_vars.values():
            var.set("-")


if __name__ == "__main__":
    root = tk.Tk()
    CarpetEstimator(root)
    root.mainloop()
