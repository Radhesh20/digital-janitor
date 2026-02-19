import customtkinter as ctk
import os
import shutil
import threading
import time
import webbrowser
from tkinter import filedialog

# --- CONFIGURATION ---
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class DigitalJanitor(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Window Setup
        self.title("Digital Janitor v1.0")
        self.geometry("700x500")
        self.resizable(False, False)

        # Title
        self.label_title = ctk.CTkLabel(self, text="DIGITAL JANITOR", font=("Roboto Medium", 24))
        self.label_title.pack(pady=20)

        # Folder Selection Frame
        self.frame_controls = ctk.CTkFrame(self)
        self.frame_controls.pack(pady=10, padx=20, fill="x")

        self.entry_path = ctk.CTkEntry(self.frame_controls, placeholder_text="Select folder to clean...")
        self.entry_path.pack(side="left", fill="x", expand=True, padx=10, pady=10)
        
        # Default to Downloads
        default_path = os.path.join(os.path.expanduser("~"), "Downloads")
        self.entry_path.insert(0, default_path)

        self.btn_browse = ctk.CTkButton(self.frame_controls, text="Browse", width=80, command=self.browse_folder)
        self.btn_browse.pack(side="right", padx=10)

        # Big Clean Button
        self.btn_clean = ctk.CTkButton(self, text="CLEAN NOW", font=("Roboto Medium", 16), height=50, fg_color="#e63946", hover_color="#d62828", command=self.start_cleaning_thread)
        self.btn_clean.pack(pady=20, padx=20, fill="x")

        # Progress Bar
        self.progress = ctk.CTkProgressBar(self)
        self.progress.pack(pady=10, padx=20, fill="x")
        self.progress.set(0)

        # Log Window
        self.textbox_log = ctk.CTkTextbox(self, height=200)
        self.textbox_log.pack(pady=10, padx=20, fill="x")
        self.textbox_log.insert("0.0", "Ready to clean...\n")

        
        # --- FOOTER FRAME ---
        self.frame_footer = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_footer.pack(side="bottom", fill="x", pady=5, padx=20)

        # Left: Branding
        self.label_credits = ctk.CTkLabel(
            self.frame_footer, 
            text="Built by Radhesh Kumar | SCAPLET", 
            font=("Roboto", 12), 
            text_color="#888888"
        )
        self.label_credits.pack(side="left")

        # Right: Contact Button (Looks like a link)
        self.btn_contact = ctk.CTkButton(
            self.frame_footer,
            text="Contact Developer",
            font=("Roboto", 12, "underline"),
            fg_color="transparent",    # No background color
            text_color="#3B8ED0",      # Link Blue
            hover_color="#1F2229",     # Subtle hover effect
            width=100,
            height=20,
            command=self.open_email
        )
        self.btn_contact.pack(side="right")

    def browse_folder(self):
        folder_selected = filedialog.askdirectory()
        if folder_selected:
            self.entry_path.delete(0, "end")
            self.entry_path.insert(0, folder_selected)

    def log(self, message):
        self.textbox_log.insert("end", message + "\n")
        self.textbox_log.see("end")

    def open_email(self):
            email = "radheshkumar2004@gmail.com"
            
            # 1. Copy to Clipboard (The fail-safe)
            self.clipboard_clear()
            self.clipboard_append(email)
            self.update() # Required to finalize the clipboard action
            
            # 2. Visual Feedback (Change button text temporarily)
            original_text = self.btn_contact.cget("text")
            self.btn_contact.configure(text="Email Copied!", text_color="#2CC985") # Green color
            self.after(10000, lambda: self.btn_contact.configure(text=original_text, text_color="#3B8ED0")) # Reset after 20s
            
            # 3. Try to open the default mailto handler (Browser or App)
            import webbrowser
            try:
                webbrowser.open(f"mailto:{email}?subject=Digital Janitor Feedback")
            except:
                pass # If it fails, we don't care because we already copied the email.

    def start_cleaning_thread(self):
        # Run in a separate thread so the GUI doesn't freeze
        threading.Thread(target=self.clean_folder).start()

    def clean_folder(self):
        target_dir = self.entry_path.get()
        if not os.path.exists(target_dir):
            self.log("❌ Error: Folder not found!")
            return

        self.btn_clean.configure(state="disabled", text="CLEANING...")
        self.progress.set(0)
        
        # --- YOUR CUSTOM MAP ---
        EXTENSION_MAP = {
            "Images":       [".jpg", ".jpeg", ".png", ".gif", ".svg", ".webp", ".bmp"],
            "Presentations":[".ppt", ".pptx"],
            "Words":        [".doc", ".docx", ".txt"],
            "PDFs":         [".pdf"],
            "ebooks":        [".epub", ".mobi"],
            "Spreadsheets": [".xls", ".xlsx", ".ods", ".csv"],
            "Installers":   [".exe", ".msi", ".dmg", ".pkg", ".deb", ".iso"],
            "Archives":     [".zip", ".rar", ".7z", ".tar", ".gz"],
            "Video":        [".mp4", ".mkv", ".avi", ".mov", ".flv"],
            "Audio":        [".mp3", ".wav", ".flac", ".m4a"],
            "Code":         [".py", ".js", ".html", ".css", ".java", ".cpp", ".json"],
            "Photoshop":    [".psd", ".ai"]
        }

        files = [f for f in os.listdir(target_dir) if os.path.isfile(os.path.join(target_dir, f))]
        total_files = len(files)
        
        if total_files == 0:
            self.log("⚠️ No files found to clean.")
            self.btn_clean.configure(state="normal", text="CLEAN NOW")
            return

        moved_count = 0

        for index, filename in enumerate(files):
            file_path = os.path.join(target_dir, filename)
            _, extension = os.path.splitext(filename)
            extension = extension.lower()

            # Update progress bar
            self.progress.set((index + 1) / total_files)
            time.sleep(0.02) # Small delay for visual effect

            matched = False
            for folder_name, extensions in EXTENSION_MAP.items():
                if extension in extensions:
                    dest_folder = os.path.join(target_dir, folder_name)
                    if not os.path.exists(dest_folder):
                        os.makedirs(dest_folder)
                    
                    dest_path = os.path.join(dest_folder, filename)
                    
                    # Handle Duplicates
                    base, ext = os.path.splitext(filename)
                    counter = 1
                    while os.path.exists(dest_path):
                        dest_path = os.path.join(dest_folder, f"{base}_{counter}{ext}")
                        counter += 1

                    try:
                        shutil.move(file_path, dest_path)
                        self.log(f"✅ Moved: {filename} -> {folder_name}")
                        moved_count += 1
                        matched = True
                    except Exception as e:
                        self.log(f"❌ Error: {e}")
                    break
            
            # (Optional) Log skipped files if you want
            # if not matched:
            #     self.log(f"⚪ Skipped: {filename}")
        
        self.log(f"\n COMPLETED! Moved {moved_count} files.")
        self.btn_clean.configure(state="normal", text="CLEAN NOW")

if __name__ == "__main__":
    app = DigitalJanitor()
    app.mainloop()