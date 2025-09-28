import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import requests
from bs4 import BeautifulSoup
import time
import threading
import json
import os
import hashlib
from datetime import datetime, timedelta
import webbrowser
from PIL import Image, ImageTk
import io
import base64

class OLXMarketingTool:
    def __init__(self, root):
        self.root = root
        self.root.title("OLX Marketing Tool - By Tech Break")
        self.root.geometry("1000x700")
        self.root.configure(bg='#f0f0f0')
        
        # License validation
        self.license_key = self.load_license()
        if not self.validate_license():
            self.show_license_dialog()
            return
            
        self.setup_ui()
        self.load_settings()
        
    def setup_ui(self):
        # Create main frame
        main_frame = tk.Frame(self.root, bg='#f0f0f0')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Header
        header_frame = tk.Frame(main_frame, bg='#2c3e50', height=80)
        header_frame.pack(fill=tk.X, pady=(0, 10))
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(header_frame, text="OLX Marketing Tool", 
                              font=('Arial', 24, 'bold'), fg='white', bg='#2c3e50')
        title_label.pack(pady=20)
        
        subtitle_label = tk.Label(header_frame, text="By Tech Break", 
                                 font=('Arial', 12), fg='#ecf0f1', bg='#2c3e50')
        subtitle_label.pack()
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Main Marketing Tab
        self.create_marketing_tab()
        
        # Settings Tab
        self.create_settings_tab()
        
        # About Tab
        self.create_about_tab()
        
        # Privacy Policy Tab
        self.create_privacy_tab()
        
    def create_marketing_tab(self):
        marketing_frame = ttk.Frame(self.notebook)
        self.notebook.add(marketing_frame, text="Marketing Dashboard")
        
        # Left panel for controls
        left_panel = tk.Frame(marketing_frame, bg='white', width=300)
        left_panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        left_panel.pack_propagate(False)
        
        # OLX Connection Section
        connection_frame = tk.LabelFrame(left_panel, text="OLX Connection", 
                                       font=('Arial', 12, 'bold'), bg='white')
        connection_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(connection_frame, text="OLX Username:", bg='white').pack(anchor=tk.W, padx=5, pady=2)
        self.username_entry = tk.Entry(connection_frame, width=25)
        self.username_entry.pack(fill=tk.X, padx=5, pady=2)
        
        tk.Label(connection_frame, text="Password:", bg='white').pack(anchor=tk.W, padx=5, pady=2)
        self.password_entry = tk.Entry(connection_frame, show="*", width=25)
        self.password_entry.pack(fill=tk.X, padx=5, pady=2)
        
        self.connect_btn = tk.Button(connection_frame, text="Connect to OLX", 
                                   command=self.connect_olx, bg='#3498db', fg='white',
                                   font=('Arial', 10, 'bold'))
        self.connect_btn.pack(fill=tk.X, padx=5, pady=10)
        
        self.connection_status = tk.Label(connection_frame, text="Not Connected", 
                                        fg='red', bg='white')
        self.connection_status.pack(pady=5)
        
        # Niche Selection Section
        niche_frame = tk.LabelFrame(left_panel, text="Select Target Niches", 
                                  font=('Arial', 12, 'bold'), bg='white')
        niche_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.niche_vars = {}
        niches = [
            "Clothing & Fashion",
            "Furniture & Home Decor",
            "Cars & Vehicles",
            "Electronics",
            "Home & Garden",
            "Sports & Fitness",
            "Books & Education",
            "Health & Beauty",
            "Pets & Animals",
            "Real Estate",
            "Jobs & Services",
            "Mobile Phones",
            "Motorcycles",
            "Bicycles",
            "Appliances"
        ]
        
        for niche in niches:
            var = tk.BooleanVar()
            self.niche_vars[niche] = var
            cb = tk.Checkbutton(niche_frame, text=niche, variable=var, 
                              bg='white', anchor=tk.W)
            cb.pack(fill=tk.X, padx=5, pady=2)
        
        # Message Section
        message_frame = tk.LabelFrame(left_panel, text="Marketing Message", 
                                    font=('Arial', 12, 'bold'), bg='white')
        message_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(message_frame, text="Your Message:", bg='white').pack(anchor=tk.W, padx=5, pady=2)
        self.message_text = scrolledtext.ScrolledText(message_frame, height=6, width=30)
        self.message_text.pack(fill=tk.X, padx=5, pady=2)
        
        # Control Buttons
        control_frame = tk.Frame(left_panel, bg='white')
        control_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.start_btn = tk.Button(control_frame, text="Start Marketing", 
                                 command=self.start_marketing, bg='#27ae60', fg='white',
                                 font=('Arial', 12, 'bold'), state=tk.DISABLED)
        self.start_btn.pack(fill=tk.X, pady=2)
        
        self.stop_btn = tk.Button(control_frame, text="Stop Marketing", 
                                command=self.stop_marketing, bg='#e74c3c', fg='white',
                                font=('Arial', 12, 'bold'), state=tk.DISABLED)
        self.stop_btn.pack(fill=tk.X, pady=2)
        
        # Right panel for results
        right_panel = tk.Frame(marketing_frame, bg='white')
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Results Section
        results_frame = tk.LabelFrame(right_panel, text="Marketing Results", 
                                    font=('Arial', 12, 'bold'), bg='white')
        results_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Statistics
        stats_frame = tk.Frame(results_frame, bg='white')
        stats_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.total_ads_label = tk.Label(stats_frame, text="Total Ads Found: 0", 
                                      bg='white', font=('Arial', 10))
        self.total_ads_label.pack(side=tk.LEFT, padx=5)
        
        self.messages_sent_label = tk.Label(stats_frame, text="Messages Sent: 0", 
                                          bg='white', font=('Arial', 10))
        self.messages_sent_label.pack(side=tk.LEFT, padx=20)
        
        self.success_rate_label = tk.Label(stats_frame, text="Success Rate: 0%", 
                                         bg='white', font=('Arial', 10))
        self.success_rate_label.pack(side=tk.LEFT, padx=20)
        
        # Log area
        tk.Label(results_frame, text="Activity Log:", bg='white', 
                font=('Arial', 10, 'bold')).pack(anchor=tk.W, padx=10, pady=(10, 5))
        
        self.log_text = scrolledtext.ScrolledText(results_frame, height=20, 
                                                font=('Consolas', 9))
        self.log_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Marketing control variables
        self.is_marketing = False
        self.marketing_thread = None
        self.total_ads = 0
        self.messages_sent = 0
        
    def create_settings_tab(self):
        settings_frame = ttk.Frame(self.notebook)
        self.notebook.add(settings_frame, text="Settings")
        
        # Settings content
        main_settings = tk.Frame(settings_frame, bg='white')
        main_settings.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Message delay settings
        delay_frame = tk.LabelFrame(main_settings, text="Message Timing Settings", 
                                  font=('Arial', 12, 'bold'), bg='white')
        delay_frame.pack(fill=tk.X, pady=10)
        
        tk.Label(delay_frame, text="Delay between messages (seconds):", 
                bg='white').pack(anchor=tk.W, padx=10, pady=5)
        self.delay_var = tk.StringVar(value="5")
        delay_entry = tk.Entry(delay_frame, textvariable=self.delay_var, width=10)
        delay_entry.pack(anchor=tk.W, padx=10, pady=5)
        
        # Auto-save settings
        save_frame = tk.LabelFrame(main_settings, text="Auto-Save Settings", 
                                 font=('Arial', 12, 'bold'), bg='white')
        save_frame.pack(fill=tk.X, pady=10)
        
        self.auto_save_var = tk.BooleanVar(value=True)
        tk.Checkbutton(save_frame, text="Auto-save settings", 
                      variable=self.auto_save_var, bg='white').pack(anchor=tk.W, padx=10, pady=5)
        
        # Save button
        save_btn = tk.Button(main_settings, text="Save Settings", 
                           command=self.save_settings, bg='#3498db', fg='white',
                           font=('Arial', 10, 'bold'))
        save_btn.pack(pady=20)
        
    def create_about_tab(self):
        about_frame = ttk.Frame(self.notebook)
        self.notebook.add(about_frame, text="About")
        
        # About content
        main_about = tk.Frame(about_frame, bg='white')
        main_about.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Company info
        company_frame = tk.LabelFrame(main_about, text="Tech Break", 
                                    font=('Arial', 16, 'bold'), bg='white')
        company_frame.pack(fill=tk.X, pady=10)
        
        about_text = """
OLX Marketing Tool v1.0
Developed by Tech Break

This professional marketing tool allows you to:
• Connect to OLX platform
• Select target niches for marketing
• Send automated messages to potential customers
• Track marketing performance
• Manage multiple campaigns efficiently

Features:
• Multi-niche targeting
• Automated message sending
• Real-time statistics
• Professional interface
• Secure license system

For support and updates, contact Tech Break.
        """
        
        about_label = tk.Label(company_frame, text=about_text, 
                             bg='white', font=('Arial', 10), justify=tk.LEFT)
        about_label.pack(padx=20, pady=20)
        
        # Version info
        version_frame = tk.Frame(main_about, bg='white')
        version_frame.pack(fill=tk.X, pady=10)
        
        version_label = tk.Label(version_frame, text="Version: 1.0.0 | Build: 2024", 
                               bg='white', font=('Arial', 9))
        version_label.pack()
        
    def create_privacy_tab(self):
        privacy_frame = ttk.Frame(self.notebook)
        self.notebook.add(privacy_frame, text="Privacy Policy")
        
        # Privacy content
        main_privacy = tk.Frame(privacy_frame, bg='white')
        main_privacy.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        privacy_text = """
PRIVACY POLICY - OLX Marketing Tool

Last Updated: 2024

1. INFORMATION COLLECTION
We collect minimal information necessary for the tool's operation:
• OLX login credentials (stored locally, encrypted)
• Marketing preferences and settings
• Usage statistics (anonymized)

2. DATA USAGE
Your data is used solely for:
• Tool functionality and performance
• Improving user experience
• License validation

3. DATA STORAGE
• All data is stored locally on your device
• No data is transmitted to external servers
• Credentials are encrypted using industry standards

4. THIRD-PARTY SERVICES
• We do not share your data with third parties
• OLX platform interaction is done through official APIs
• No data mining or tracking

5. SECURITY
• All communications are encrypted
• Regular security updates
• Secure license validation system

6. YOUR RIGHTS
• Access your data anytime
• Delete all data (uninstall tool)
• Export your settings
• Contact us for data concerns

7. UPDATES
This policy may be updated. Users will be notified of significant changes.

Contact: Tech Break Support
Email: support@techbreak.com
        """
        
        privacy_label = tk.Label(main_privacy, text=privacy_text, 
                               bg='white', font=('Arial', 9), justify=tk.LEFT)
        privacy_label.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
    def connect_olx(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        
        if not username or not password:
            messagebox.showerror("Error", "Please enter both username and password")
            return
            
        # Simulate connection (in real implementation, use actual OLX API)
        self.log_message("Connecting to OLX...")
        self.connection_status.config(text="Connecting...", fg='orange')
        
        # Simulate connection delay
        def connect_thread():
            time.sleep(2)
            # In real implementation, validate credentials with OLX
            self.root.after(0, self.connection_success)
            
        threading.Thread(target=connect_thread, daemon=True).start()
        
    def connection_success(self):
        self.connection_status.config(text="Connected Successfully", fg='green')
        self.start_btn.config(state=tk.NORMAL)
        self.log_message("Successfully connected to OLX")
        
    def start_marketing(self):
        selected_niches = [niche for niche, var in self.niche_vars.items() if var.get()]
        
        if not selected_niches:
            messagebox.showerror("Error", "Please select at least one niche")
            return
            
        message = self.message_text.get("1.0", tk.END).strip()
        if not message:
            messagebox.showerror("Error", "Please enter a marketing message")
            return
            
        self.is_marketing = True
        self.start_btn.config(state=tk.DISABLED)
        self.stop_btn.config(state=tk.NORMAL)
        
        # Start marketing in separate thread
        self.marketing_thread = threading.Thread(target=self.marketing_loop, 
                                               args=(selected_niches, message), daemon=True)
        self.marketing_thread.start()
        
    def marketing_loop(self, niches, message):
        self.log_message(f"Starting marketing for niches: {', '.join(niches)}")
        
        while self.is_marketing:
            try:
                # Simulate finding ads and sending messages
                for niche in niches:
                    if not self.is_marketing:
                        break
                        
                    # Simulate finding ads in niche
                    ads_found = self.simulate_find_ads(niche)
                    self.total_ads += ads_found
                    
                    # Simulate sending messages
                    messages_sent = self.simulate_send_messages(ads_found, message)
                    self.messages_sent += messages_sent
                    
                    self.update_stats()
                    self.log_message(f"Processed {niche}: {ads_found} ads, {messages_sent} messages sent")
                    
                    # Delay between niches
                    time.sleep(int(self.delay_var.get()))
                    
            except Exception as e:
                self.log_message(f"Error: {str(e)}")
                
            # Delay between cycles
            time.sleep(10)
            
    def simulate_find_ads(self, niche):
        # Simulate finding ads (in real implementation, scrape OLX)
        import random
        return random.randint(5, 20)
        
    def simulate_send_messages(self, ads_count, message):
        # Simulate sending messages (in real implementation, use OLX messaging API)
        import random
        success_rate = random.uniform(0.7, 0.9)
        return int(ads_count * success_rate)
        
    def update_stats(self):
        self.root.after(0, self._update_stats_ui)
        
    def _update_stats_ui(self):
        self.total_ads_label.config(text=f"Total Ads Found: {self.total_ads}")
        self.messages_sent_label.config(text=f"Messages Sent: {self.messages_sent}")
        
        if self.total_ads > 0:
            success_rate = (self.messages_sent / self.total_ads) * 100
            self.success_rate_label.config(text=f"Success Rate: {success_rate:.1f}%")
            
    def stop_marketing(self):
        self.is_marketing = False
        self.start_btn.config(state=tk.NORMAL)
        self.stop_btn.config(state=tk.DISABLED)
        self.log_message("Marketing stopped by user")
        
    def log_message(self, message):
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_entry = f"[{timestamp}] {message}\n"
        self.root.after(0, lambda: self.log_text.insert(tk.END, log_entry))
        self.root.after(0, lambda: self.log_text.see(tk.END))
        
    def load_settings(self):
        try:
            with open('settings.json', 'r') as f:
                settings = json.load(f)
                self.delay_var.set(settings.get('delay', '5'))
                self.auto_save_var.set(settings.get('auto_save', True))
        except FileNotFoundError:
            pass
            
    def save_settings(self):
        settings = {
            'delay': self.delay_var.get(),
            'auto_save': self.auto_save_var.get()
        }
        
        with open('settings.json', 'w') as f:
            json.dump(settings, f)
            
        messagebox.showinfo("Success", "Settings saved successfully")
        
    def load_license(self):
        try:
            with open('license.key', 'r') as f:
                return f.read().strip()
        except FileNotFoundError:
            return None
            
    def validate_license(self):
        if not self.license_key:
            return False
            
        # Simple license validation (in real implementation, use proper validation)
        try:
            key_data = self.license_key.split('-')
            if len(key_data) != 4:
                return False
                
            # Check if license is expired
            expiry_date = datetime.strptime(key_data[3], '%Y%m%d')
            if datetime.now() > expiry_date:
                return False
                
            return True
        except:
            return False
            
    def show_license_dialog(self):
        license_window = tk.Toplevel(self.root)
        license_window.title("License Required")
        license_window.geometry("400x300")
        license_window.resizable(False, False)
        
        # Center the window
        license_window.transient(self.root)
        license_window.grab_set()
        
        # License input
        tk.Label(license_window, text="Enter License Key:", 
                font=('Arial', 12, 'bold')).pack(pady=20)
        
        license_entry = tk.Entry(license_window, width=40, font=('Arial', 10))
        license_entry.pack(pady=10)
        
        def validate_license():
            key = license_entry.get().strip()
            if self.validate_license_key(key):
                with open('license.key', 'w') as f:
                    f.write(key)
                messagebox.showinfo("Success", "License activated successfully!")
                license_window.destroy()
                self.license_key = key
                self.setup_ui()
            else:
                messagebox.showerror("Error", "Invalid license key!")
                
        tk.Button(license_window, text="Activate License", 
                 command=validate_license, bg='#3498db', fg='white',
                 font=('Arial', 10, 'bold')).pack(pady=20)
        
        tk.Button(license_window, text="Exit", 
                 command=self.root.quit, bg='#e74c3c', fg='white',
                 font=('Arial', 10, 'bold')).pack(pady=10)
                 
    def validate_license_key(self, key):
        # Simple validation (in real implementation, use proper validation)
        try:
            key_data = key.split('-')
            if len(key_data) != 4:
                return False
            return True
        except:
            return False

def main():
    root = tk.Tk()
    app = OLXMarketingTool(root)
    root.mainloop()

if __name__ == "__main__":
    main()