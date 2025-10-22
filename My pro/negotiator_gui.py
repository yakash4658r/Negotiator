import tkinter as tk
from tkinter import messagebox, ttk
from PIL import Image, ImageTk
import os

products = {
    "phone": {"price": 100000, "min_price": 90000, "stock": 10, "image": "images/phone.png"},
    "laptop": {"price": 150000, "min_price": 125000, "stock": 5, "image": "images/laptop.png"},
    "watch": {"price": 3000, "min_price": 2500, "stock": 20, "image": "images/watch.png"},
    "headphones": {"price": 5000, "min_price": 3000, "stock": 15, "image": "images/headphones.png"},
    "tablet": {"price": 25000, "min_price": 24000, "stock": 8, "image": "images/tablet.png"},
    "camera": {"price": 18000, "min_price": 16000, "stock": 12, "image": "images/camera.png"},
    "smarttv": {"price": 40000, "min_price": 36000, "stock": 7, "image": "images/smarttv.png"},
    "speaker": {"price": 2500, "min_price": 2000, "stock": 25, "image": "images/speaker.png"},
    "router": {"price": 3500, "min_price": 3000, "stock": 18, "image": "images/router.png"},
    "printer": {"price": 80000, "min_price": 70000, "stock": 10, "image": "images/printer.png"},
    "microwave": {"price": 12000, "min_price": 10000, "stock": 15, "image": "images/microwave.png"},
    "refrigerator": {"price": 350000, "min_price": 320000, "stock": 6, "image": "images/refrigerator.png"},
    "washingmachine": {"price": 22000, "min_price": 20000, "stock": 9, "image": "images/washingmachine.png"},
    "airconditioner": {"price": 45000, "min_price": 40000, "stock": 4, "image": "images/airconditioner.png"},
    "vacuumcleaner": {"price": 8500, "min_price": 7500, "stock": 11, "image": "images/vacuumcleaner.png"},
    "blender": {"price": 4000, "min_price": 3500, "stock": 22, "image": "images/blender.png"},
    "iron": {"price": 1800, "min_price": 1500, "stock": 30, "image": "images/iron.png"},
    "kettle": {"price": 2200, "min_price": 1900, "stock": 28, "image": "images/kettle.png"},
    "toaster": {"price": 2800, "min_price": 2400, "stock": 20, "image": "images/toaster.png"},
    "juicer": {"price": 5000, "min_price": 4500, "stock": 16, "image": "images/juicer.png"},
    "drone": {"price": 350000, "min_price": 30000, "stock": 5, "image": "images/drone.png"},
    "gamingconsole": {"price": 45000, "min_price": 42000, "stock": 3, "image": "images/gamingconsole.png"},
    "fitnessband": {"price": 4500, "min_price": 4000, "stock": 25, "image": "images/fitnessband.png"},
    "projector": {"price": 28000, "min_price": 25000, "stock": 7, "image": "images/projector.png"},
    "ebookreader": {"price": 8000, "min_price": 7000, "stock": 14, "image": "images/ebookreader.png"},
    "robotvacuum": {"price": 25000, "min_price": 22000, "stock": 8, "image": "images/robotvacuum.png"},
    "electricbike": {"price": 80000, "min_price": 75000, "stock": 2, "image": "images/electricbike.png"},
    "smartmirror": {"price": 22000, "min_price": 20000, "stock": 6, "image": "images/smartmirror.png"},
    "coffee maker": {"price": 6000, "min_price": 5000, "stock": 18, "image": "images/coffeemaker.png"},
    "airpurifier": {"price": 15000, "min_price": 13000, "stock": 12, "image": "images/airpurifier.png"},
}

# Create placeholder images if not exists
IMAGE_DIR = "images"
if not os.path.exists(IMAGE_DIR):
    os.makedirs(IMAGE_DIR)
    # Create dummy images for missing ones
    from PIL import Image, ImageDraw
    for product in products:
        img_path = os.path.join(IMAGE_DIR, products[product]["image"].split("/")[-1])
        if not os.path.exists(img_path):
            img = Image.new("RGB", (120, 120), color=(220, 220, 255))
            draw = ImageDraw.Draw(img)
            draw.text((10, 50), product.title(), fill=(0, 0, 0))
            img.save(img_path)

# ---------------------------
# NEGOTIATION LOGIC
# ---------------------------
def negotiate(item, offer):
    base_price = products[item]["price"]
    min_price = products[item]["min_price"]

    if offer >= base_price:
        return f"🎉 Deal accepted at ₹{base_price}!"
    elif offer >= min_price:
        counter = (offer + base_price) // 2
        return f"💡 Counter-offer: ₹{counter}. Deal?"
    else:
        return f"❌ Minimum price: ₹{min_price}. Try higher!"

# ---------------------------
# SUBMIT OFFER
# ---------------------------
def submit_offer():
    item = product_var.get()
    if not item:
        messagebox.showwarning("Warning", "Select a product first!")
        return

    try:
        offer = int(offer_entry.get())
        if offer <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Error", "Enter a valid positive price!")
        return

    response = negotiate(item, offer)
    messagebox.showinfo("Response", response)

    if "accepted" in response or "Counter-offer" in response:
        if products[item]["stock"] > 0:
            with open("deals_history.txt", "a", encoding="utf-8") as f:
                f.write(f"{item},₹{offer},Confirmed\n")
            products[item]["stock"] -= 1
            update_product_display()  # Refresh UI
            messagebox.showinfo("Success", f"✅ Deal confirmed! {item} stock left: {products[item]['stock']}")
        else:
            messagebox.showwarning("Out of Stock", f"Sorry, {item} is sold out!")

# ---------------------------
# UPDATE PRODUCT DISPLAY (for stock changes)
# ---------------------------
def update_product_display():
    for widget in product_frame.winfo_children():
        widget.destroy()
    create_product_grid()

# ---------------------------
# CREATE PRODUCT GRID
# ---------------------------
def create_product_grid():
    row, col = 0, 0
    for name, details in products.items():
        if details["stock"] <= 0:
            continue  # Skip sold-out items

        # Frame for each product
        card = tk.Frame(product_frame, relief="raised", borderwidth=2, bg="white", padx=5, pady=5)
        card.grid(row=row, column=col, padx=10, pady=10)

        # Load image
        img_path = details["image"]
        try:
            img = Image.open(img_path)
            img = img.resize((100, 100), Image.Resampling.LANCZOS)
            photo = ImageTk.PhotoImage(img)
        except Exception:
            photo = None

        # Image label
        img_label = tk.Label(card, image=photo, bg="white")
        img_label.image = photo  # Keep reference!
        img_label.pack()

        # Product name
        name_label = tk.Label(card, text=name.title(), font=("Arial", 9, "bold"), bg="white")
        name_label.pack()

        # Price
        price_label = tk.Label(card, text=f"₹{details['price']}", font=("Arial", 10), fg="green", bg="white")
        price_label.pack()

        # Stock
        stock_label = tk.Label(card, text=f"Stock: {details['stock']}", font=("Arial", 8), fg="blue", bg="white")
        stock_label.pack()

        # Select button
        select_btn = tk.Button(card, text="Select", font=("Arial", 8),
                               command=lambda n=name: select_product(n),
                               bg="#4CAF50", fg="white", relief="flat", padx=5, pady=2)
        select_btn.pack(pady=5)

        col += 1
        if col > 4:  # 5 columns
            col = 0
            row += 1

# ---------------------------
# SELECT PRODUCT
# ---------------------------
def select_product(name):
    product_var.set(name)
    offer_entry.delete(0, tk.END)
    offer_entry.insert(0, str(products[name]["price"] - 1000))  # Suggest lower offer

# ---------------------------
# GUI SETUP
# ---------------------------
root = tk.Tk()
root.title("🤖 SmartDeals Bot — Negotiate & Buy!")
root.geometry("1000x800")
root.configure(bg="#f0f0f0")

# Title
title_label = tk.Label(root, text="🤖 SmartDeals Bot", font=("Arial", 20, "bold"), bg="#f0f0f0", fg="#2c3e50")
title_label.pack(pady=15)

# Product selection
tk.Label(root, text="Select Product:", font=("Arial", 12), bg="#f0f0f0").pack(pady=5)
product_var = tk.StringVar()
product_dropdown = tk.OptionMenu(root, product_var, *products.keys())
product_dropdown.config(font=("Arial", 11), width=20)
product_dropdown.pack(pady=5)

# Offer input
tk.Label(root, text="Your Offer (₹):", font=("Arial", 12), bg="#f0f0f0").pack(pady=5)
offer_entry = tk.Entry(root, font=("Arial", 12), width=20)
offer_entry.pack(pady=5)

# Submit button
submit_btn = tk.Button(root, text="💥 Submit Offer", command=submit_offer,
                       font=("Arial", 12, "bold"), bg="#3498db", fg="white", padx=15, pady=8, relief="flat")
submit_btn.pack(pady=15)

# Scrollable Frame for Products
main_frame = tk.Frame(root, bg="#f0f0f0")
main_frame.pack(fill="both", expand=True, padx=20, pady=10)

canvas = tk.Canvas(main_frame, bg="#f0f0f0")
scrollbar = ttk.Scrollbar(main_frame, orient="vertical", command=canvas.yview)
scrollable_frame = tk.Frame(canvas, bg="#f0f0f0")

scrollable_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
)

canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

product_frame = scrollable_frame  # Assign for later use

# Initial product grid
create_product_grid()

# Footer
footer = tk.Label(root, text="© 2025 SmartDeals Bot | Deals saved in deals_history.txt", 
                  font=("Arial", 9), bg="#f0f0f0", fg="#7f8c8d")
footer.pack(side="bottom", pady=10)

# Run
root.mainloop()