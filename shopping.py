import tkinter as tk
from tkinter import messagebox
import numpy as np

# Product details
products = np.array([
    "Laptop",
    "Mobile",
    "Headphones",
    "Keyboard",
    "Mouse"
])

prices = np.array([50000, 20000, 1500, 1000, 500])

# Shopping cart
cart_products = []
cart_prices = []
cart_quantities = []

# Add product to cart
def add_to_cart():

    product = product_var.get()

    try:
        qty = int(quantity_entry.get())

        if qty <= 0:
            messagebox.showerror("Error", "Enter valid quantity")
            return

    except ValueError:
        messagebox.showerror("Error", "Enter numbers only")
        return

    index = np.where(products == product)[0][0]

    price = prices[index]

    cart_products.append(product)
    cart_prices.append(price)
    cart_quantities.append(qty)

    messagebox.showinfo(
        "Success",
        product + " added to cart!"
    )

    quantity_entry.delete(0, tk.END)


# Generate bill
def generate_bill():

    if len(cart_products) == 0:
        messagebox.showwarning("Warning", "Cart is empty")
        return

    bill.delete("1.0", tk.END)

    p = np.array(cart_prices)
    q = np.array(cart_quantities)

    total = p * q

    subtotal = np.sum(total)

    discount = subtotal * 0.10

    gst = (subtotal - discount) * 0.18

    final_amount = subtotal - discount + gst

    bill.insert(tk.END, "========== SHOPPING BILL ==========\n\n")

    bill.insert(tk.END, "Product\tPrice\tQty\tTotal\n")
    bill.insert(tk.END, "-" * 40 + "\n")

    for i in range(len(cart_products)):

        bill.insert(
            tk.END,
            f"{cart_products[i]}\t{p[i]}\t{q[i]}\t{total[i]}\n"
        )

    bill.insert(tk.END, "\n----------------------------------\n")
    bill.insert(tk.END, f"Subtotal : Rs.{subtotal:.2f}\n")
    bill.insert(tk.END, f"Discount : Rs.{discount:.2f}\n")
    bill.insert(tk.END, f"GST 18%  : Rs.{gst:.2f}\n")
    bill.insert(tk.END, "----------------------------------\n")
    bill.insert(tk.END, f"FINAL BILL: Rs.{final_amount:.2f}\n")
    bill.insert(tk.END, "==================================")

# Clear cart
def clear_cart():

    cart_products.clear()
    cart_prices.clear()
    cart_quantities.clear()

    bill.delete("1.0", tk.END)

    messagebox.showinfo("Cart", "Cart cleared successfully")


# Main window
root = tk.Tk()

root.title("E-Commerce Shopping Cart")
root.geometry("650x600")
root.configure(bg="lightblue")

# Heading
heading = tk.Label(
    root,
    text="E-COMMERCE SHOPPING CART",
    font=("Arial", 20, "bold"),
    bg="lightblue"
)
heading.pack(pady=15)

# Product selection
tk.Label(
    root,
    text="Select Product",
    font=("Arial", 12),
    bg="lightblue"
).pack()

product_var = tk.StringVar()
product_var.set(products[0])

product_menu = tk.OptionMenu(
    root,
    product_var,
    *products
)
product_menu.pack(pady=5)

# Quantity
tk.Label(
    root,
    text="Enter Quantity",
    font=("Arial", 12),
    bg="lightblue"
).pack()

quantity_entry = tk.Entry(root)
quantity_entry.pack(pady=5)

# Buttons
tk.Button(
    root,
    text="Add to Cart",
    command=add_to_cart,
    bg="green",
    fg="white",
    width=20
).pack(pady=10)

tk.Button(
    root,
    text="Generate Bill",
    command=generate_bill,
    bg="blue",
    fg="white",
    width=20
).pack(pady=5)

tk.Button(
    root,
    text="Clear Cart",
    command=clear_cart,
    bg="red",
    fg="white",
    width=20
).pack(pady=5)

# Bill display
tk.Label(
    root,
    text="Shopping Bill",
    font=("Arial", 14, "bold"),
    bg="lightblue"
).pack(pady=10)

bill = tk.Text(root, height=15, width=70)
bill.pack(pady=5)

root.mainloop()