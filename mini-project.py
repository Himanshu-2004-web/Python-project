import tkinter as tk
from tkinter import messagebox
import numpy as np
import matplotlib.pyplot as plt


class FoodDeliverySystem:
    def __init__(self, root):
        self.root = root
        self.root.title("🍴 Food Delivery System")
        self.root.geometry("600x650")
        self.root.config(bg="#F8F9FA")  # light background

        # --- Data ---
        self.food_items = {
            "Pizza": 250,
            "Burger": 150,
            "Pasta": 200,
            "Fries": 100,
            "Coke": 50
        }

        self.quantities = {}

        # --- GUI Setup ---
        self.create_widgets()

    def create_widgets(self):
        # Header
        tk.Label(self.root, text="🍕 Food Delivery System 🍟",
                 font=("Segoe UI", 22, "bold"),
                 bg="#1B263B", fg="white", pady=10).pack(fill="x")

        # User Details Frame
        frame_user = tk.LabelFrame(self.root, text="Customer Details",
                                   bg="#caf0f8", fg="#1B263B",
                                   font=("Segoe UI", 12, "bold"),
                                   padx=15, pady=10)
        frame_user.pack(pady=15, padx=20, fill="x")

        tk.Label(frame_user, text="Name:", font=("Segoe UI", 11, "bold"),
                 bg="#caf0f8", fg="#1B263B").grid(row=0, column=0, padx=5, sticky="e")
        self.name_entry = tk.Entry(frame_user, font=("Segoe UI", 11), width=25)
        self.name_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(frame_user, text="Phone:", font=("Segoe UI", 11, "bold"),
                 bg="#caf0f8", fg="#1B263B").grid(row=1, column=0, padx=5, sticky="e")
        self.phone_entry = tk.Entry(frame_user, font=("Segoe UI", 11), width=25)
        self.phone_entry.grid(row=1, column=1, padx=5, pady=5)

        # Food selection
        tk.Label(self.root, text="Enter Quantities for Food Items",
                 font=("Segoe UI", 14, "bold"),
                 bg="#f7f9fb", fg="#1B263B").pack(pady=5)

        self.frame_food = tk.LabelFrame(self.root, bg="#e3f2fd",
                                        padx=15, pady=10, fg="#1B263B",
                                        font=("Segoe UI", 11, "bold"))
        self.frame_food.pack(pady=5, padx=20, fill="x")

        self.qty_entries = {}

        for i, (item, price) in enumerate(self.food_items.items()):
            tk.Label(self.frame_food, text=f"{item} (₹{price})",
                     font=("Segoe UI", 11, "bold"),
                     bg="#e3f2fd", fg="#1B263B").grid(row=i, column=0, sticky="w", pady=3)

            tk.Label(self.frame_food, text="Qty:",
                     font=("Segoe UI", 10, "bold"),
                     bg="#e3f2fd", fg="#1B263B").grid(row=i, column=1, padx=5)

            qty_entry = tk.Entry(self.frame_food, width=5, font=("Segoe UI", 11))
            qty_entry.grid(row=i, column=2, padx=5)
            qty_entry.insert(0, "0")
            self.qty_entries[item] = qty_entry

        # Buttons
        tk.Button(self.root, text="Place Order", font=("Segoe UI", 12, "bold"),
                  bg="#1B263B", fg="white", activebackground="#0077b6",
                  width=20, pady=6, bd=0,
                  command=self.place_order).pack(pady=15)

        # Result label
        self.result_label = tk.Label(self.root, text="", font=("Segoe UI", 12),
                                     bg="#f7f9fb", fg="#1B263B", justify="left")
        self.result_label.pack(pady=10)

    def place_order(self):
        name = self.name_entry.get().strip()
        phone = self.phone_entry.get().strip()

        if not name or not phone:
            messagebox.showwarning("Input Error", "Please enter your name and phone number.")
            return

        order_items = []
        total_prices = []

        for item, price in self.food_items.items():
            try:
                qty = int(self.qty_entries[item].get())
            except ValueError:
                messagebox.showerror("Error", "Please enter valid quantities (numbers only).")
                return

            if qty > 0:
                total = np.multiply(price, qty)
                order_items.append((item, qty, total))
                total_prices.append(total)

        if not order_items:
            messagebox.showinfo("No Items", "Please enter quantity for at least one food item.")
            return

        total_amount = np.sum(total_prices)

        summary = f"👤 Name: {name}\n📞 Phone: {phone}\n\n🧾 Your Order:\n"
        for item, qty, total in order_items:
            summary += f"• {item} × {qty} = ₹{total}\n"

        summary += f"\n💰 Total Bill: ₹{total_amount}"
        self.result_label.config(text=summary, fg="#1B263B")

        # Show charts automatically
        self.show_charts(order_items)

    def show_charts(self, order_items):
        items = [i[0] for i in order_items]
        quantities = np.array([i[1] for i in order_items])
        totals = np.array([i[2] for i in order_items])

        plt.style.use("seaborn-v0_8-pastel")

        plt.figure(figsize=(13, 4))

        # PIE CHART
        plt.subplot(1, 3, 1)
        plt.pie(quantities, labels=items, autopct='%1.1f%%',
                startangle=90, shadow=True)
        plt.title("Order Distribution (Pie Chart)", fontsize=11, color="#1B263B")

        # BAR CHART
        plt.subplot(1, 3, 2)
        bars = plt.bar(items, totals, color=["black", "blue", "red", "green", "yellow"])
        plt.bar_label(bars, labels=[f"₹{t}" for t in totals], padding=3)
        plt.title("Cost per Item (Bar Chart)", fontsize=11, color="#1B263B")
        plt.ylabel("₹ Total Price")

        # LINE PLOT
        plt.subplot(1, 3, 3)
        plt.plot(items, quantities, marker='o', color="purple", linewidth=2)
        for i, q in enumerate(quantities):
            plt.text(i, q + 0.2, str(q), ha="center", fontsize=9)
        plt.title("Quantity Trend (Line Plot)", fontsize=11, color="#1B263B")
        plt.ylabel("Quantity Ordered")

        plt.tight_layout()
        plt.show()


if __name__ == "__main__":
    root = tk.Tk()
    app = FoodDeliverySystem(root)
    root.mainloop()
