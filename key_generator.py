import tkinter as tk
from tkinter import ttk, messagebox
import hashlib
import random
import string
from datetime import datetime, timedelta
import os

class KeyGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("OLX Marketing Tool - Key Generator")
        self.root.geometry("500x400")
        self.root.configure(bg='#f0f0f0')
        self.root.resizable(False, False)
        
        self.setup_ui()
        
    def setup_ui(self):
        # Header
        header_frame = tk.Frame(self.root, bg='#2c3e50', height=80)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(header_frame, text="Key Generator", 
                              font=('Arial', 20, 'bold'), fg='white', bg='#2c3e50')
        title_label.pack(pady=15)
        
        subtitle_label = tk.Label(header_frame, text="OLX Marketing Tool - By Tech Break", 
                                 font=('Arial', 10), fg='#ecf0f1', bg='#2c3e50')
        subtitle_label.pack()
        
        # Main content
        main_frame = tk.Frame(self.root, bg='#f0f0f0')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # License duration selection
        duration_frame = tk.LabelFrame(main_frame, text="Select License Duration", 
                                     font=('Arial', 12, 'bold'), bg='white')
        duration_frame.pack(fill=tk.X, pady=10)
        
        self.duration_var = tk.StringVar(value="1_month")
        
        durations = [
            ("1 Month", "1_month"),
            ("3 Months", "3_months"),
            ("6 Months", "6_months"),
            ("1 Year", "1_year")
        ]
        
        for text, value in durations:
            rb = tk.Radiobutton(duration_frame, text=text, variable=self.duration_var, 
                              value=value, bg='white', font=('Arial', 10))
            rb.pack(anchor=tk.W, padx=20, pady=5)
        
        # Customer information
        customer_frame = tk.LabelFrame(main_frame, text="Customer Information", 
                                     font=('Arial', 12, 'bold'), bg='white')
        customer_frame.pack(fill=tk.X, pady=10)
        
        tk.Label(customer_frame, text="Customer Name:", bg='white').pack(anchor=tk.W, padx=10, pady=5)
        self.customer_name_entry = tk.Entry(customer_frame, width=40, font=('Arial', 10))
        self.customer_name_entry.pack(fill=tk.X, padx=10, pady=5)
        
        tk.Label(customer_frame, text="Customer Email:", bg='white').pack(anchor=tk.W, padx=10, pady=5)
        self.customer_email_entry = tk.Entry(customer_frame, width=40, font=('Arial', 10))
        self.customer_email_entry.pack(fill=tk.X, padx=10, pady=5)
        
        # Generate button
        generate_btn = tk.Button(main_frame, text="Generate License Key", 
                               command=self.generate_key, bg='#27ae60', fg='white',
                               font=('Arial', 12, 'bold'), height=2)
        generate_btn.pack(pady=20)
        
        # Generated key display
        key_frame = tk.LabelFrame(main_frame, text="Generated License Key", 
                                font=('Arial', 12, 'bold'), bg='white')
        key_frame.pack(fill=tk.X, pady=10)
        
        self.key_display = tk.Text(key_frame, height=4, font=('Consolas', 10), 
                                 bg='#f8f9fa', fg='#2c3e50')
        self.key_display.pack(fill=tk.X, padx=10, pady=10)
        
        # Copy button
        copy_btn = tk.Button(key_frame, text="Copy to Clipboard", 
                           command=self.copy_key, bg='#3498db', fg='white',
                           font=('Arial', 10, 'bold'))
        copy_btn.pack(pady=5)
        
        # Save button
        save_btn = tk.Button(key_frame, text="Save Key to File", 
                           command=self.save_key, bg='#e67e22', fg='white',
                           font=('Arial', 10, 'bold'))
        save_btn.pack(pady=5)
        
        # Status label
        self.status_label = tk.Label(main_frame, text="Ready to generate license key", 
                                   bg='#f0f0f0', fg='#27ae60', font=('Arial', 10))
        self.status_label.pack(pady=10)
        
    def generate_key(self):
        customer_name = self.customer_name_entry.get().strip()
        customer_email = self.customer_email_entry.get().strip()
        duration = self.duration_var.get()
        
        if not customer_name or not customer_email:
            messagebox.showerror("Error", "Please fill in all customer information")
            return
            
        if "@" not in customer_email:
            messagebox.showerror("Error", "Please enter a valid email address")
            return
            
        try:
            # Generate license key
            key = self.create_license_key(customer_name, customer_email, duration)
            
            # Display key
            self.key_display.delete(1.0, tk.END)
            self.key_display.insert(1.0, key)
            
            # Update status
            self.status_label.config(text="License key generated successfully!", fg='#27ae60')
            
            # Store key info for saving
            self.current_key = key
            self.current_customer = customer_name
            self.current_email = customer_email
            self.current_duration = duration
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate key: {str(e)}")
            self.status_label.config(text="Key generation failed", fg='#e74c3c')
            
    def create_license_key(self, customer_name, customer_email, duration):
        # Get expiry date based on duration
        duration_map = {
            "1_month": 30,
            "3_months": 90,
            "6_months": 180,
            "1_year": 365
        }
        
        days = duration_map.get(duration, 30)
        expiry_date = datetime.now() + timedelta(days=days)
        expiry_str = expiry_date.strftime('%Y%m%d')
        
        # Generate random key components
        key_part1 = self.generate_random_string(8)
        key_part2 = self.generate_random_string(8)
        key_part3 = self.generate_random_string(8)
        
        # Create license key
        license_key = f"{key_part1}-{key_part2}-{key_part3}-{expiry_str}"
        
        return license_key
        
    def generate_random_string(self, length):
        """Generate a random string of specified length"""
        characters = string.ascii_uppercase + string.digits
        return ''.join(random.choice(characters) for _ in range(length))
        
    def copy_key(self):
        if hasattr(self, 'current_key'):
            self.root.clipboard_clear()
            self.root.clipboard_append(self.current_key)
            self.status_label.config(text="License key copied to clipboard!", fg='#27ae60')
        else:
            messagebox.showwarning("Warning", "No key generated yet")
            
    def save_key(self):
        if not hasattr(self, 'current_key'):
            messagebox.showwarning("Warning", "No key generated yet")
            return
            
        try:
            # Create filename with customer name and date
            safe_name = "".join(c for c in self.current_customer if c.isalnum() or c in (' ', '-', '_')).rstrip()
            filename = f"license_{safe_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            
            # Save key with details
            with open(filename, 'w') as f:
                f.write("OLX Marketing Tool - License Key\n")
                f.write("=" * 40 + "\n\n")
                f.write(f"Customer Name: {self.current_customer}\n")
                f.write(f"Customer Email: {self.current_email}\n")
                f.write(f"License Duration: {self.current_duration.replace('_', ' ').title()}\n")
                f.write(f"Generated Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write(f"Expiry Date: {self.get_expiry_date()}\n\n")
                f.write("License Key:\n")
                f.write("-" * 20 + "\n")
                f.write(self.current_key + "\n\n")
                f.write("Instructions:\n")
                f.write("1. Copy the license key above\n")
                f.write("2. Run the OLX Marketing Tool\n")
                f.write("3. Enter the license key when prompted\n")
                f.write("4. Start using the software\n\n")
                f.write("For support, contact Tech Break\n")
                f.write("Email: support@techbreak.com\n")
            
            self.status_label.config(text=f"License key saved to {filename}", fg='#27ae60')
            messagebox.showinfo("Success", f"License key saved to {filename}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save key: {str(e)}")
            
    def get_expiry_date(self):
        if hasattr(self, 'current_duration'):
            duration_map = {
                "1_month": 30,
                "3_months": 90,
                "6_months": 180,
                "1_year": 365
            }
            days = duration_map.get(self.current_duration, 30)
            expiry_date = datetime.now() + timedelta(days=days)
            return expiry_date.strftime('%Y-%m-%d')
        return "Unknown"

def main():
    root = tk.Tk()
    app = KeyGenerator(root)
    root.mainloop()

if __name__ == "__main__":
    main()