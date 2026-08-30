import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import threading
import queue
import os
import csv
from pathlib import Path
import sys
import re

if getattr(sys, 'frozen', False):
    ROOT_DIR = Path(sys.executable).parent
else:
    ROOT_DIR = Path(__file__).resolve().parent.parent

class CSVGeneratorApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Hukam Metadata CSV Generator Pro")
        self.geometry("600x500")
        self.configure(bg="#2c3e50")

        self.ui_queue = queue.Queue()
        self.cancel_event = threading.Event()
        self.running = False

        self._setup_ui()
        self._pump_ui_queue()

    def _setup_ui(self):
        main_frame = tk.Frame(self, bg="#2c3e50", padx=20, pady=20)
        main_frame.pack(fill="both", expand=True)

        lbl_title = tk.Label(main_frame, text="Hukam Bulk Metadata CSV Generator", font=("Segoe UI", 16, "bold"), bg="#2c3e50", fg="white")
        lbl_title.pack(pady=(0, 20))

        # Input Folder
        frame_in = tk.Frame(main_frame, bg="#2c3e50")
        frame_in.pack(fill="x", pady=10)
        lbl_in = tk.Label(frame_in, text="Assets Directory:", bg="#2c3e50", fg="white", font=("Segoe UI", 10))
        lbl_in.pack(side="left")
        self.str_in = tk.StringVar(value="")
        entry_in = tk.Entry(frame_in, textvariable=self.str_in, font=("Segoe UI", 10), state="readonly", width=38)
        entry_in.pack(side="left", padx=10)
        btn_browse_in = tk.Button(frame_in, text="Browse", command=self.browse_in)
        btn_browse_in.pack(side="left")

        # Global Title & Tags
        frame_meta = tk.Frame(main_frame, bg="#2c3e50")
        frame_meta.pack(fill="x", pady=5)
        
        lbl_t = tk.Label(frame_meta, text="Base Title:", bg="#2c3e50", fg="white", font=("Segoe UI", 10))
        lbl_t.grid(row=0, column=0, sticky="w", pady=5)
        self.str_title = tk.StringVar(value="Stock Asset")
        entry_t = tk.Entry(frame_meta, textvariable=self.str_title, font=("Segoe UI", 10), width=45)
        entry_t.grid(row=0, column=1, pady=5)

        lbl_tags = tk.Label(frame_meta, text="Default Tags (comma separated):", bg="#2c3e50", fg="white", font=("Segoe UI", 10))
        lbl_tags.grid(row=1, column=0, sticky="w", pady=5)
        self.str_tags = tk.StringVar(value="illustration, design, vector, graphic, artwork")
        entry_tags = tk.Entry(frame_meta, textvariable=self.str_tags, font=("Segoe UI", 10), width=45)
        entry_tags.grid(row=1, column=1, pady=5)

        # Controls
        frame_ctrl = tk.Frame(main_frame, bg="#2c3e50")
        frame_ctrl.pack(fill="x", pady=15)

        self.btn_start = tk.Button(frame_ctrl, text="📄 GENERATE CSV", font=("Segoe UI", 11, "bold"), bg="#27ae60", fg="white", command=self.start_gen)
        self.btn_start.pack(side="left", fill="x", expand=True, padx=(0, 5))

        self.btn_cancel = tk.Button(frame_ctrl, text="■ STOP", font=("Segoe UI", 11, "bold"), bg="#c0392b", fg="white", state="disabled", command=self.stop_gen)
        self.btn_cancel.pack(side="left", fill="x", expand=True, padx=(5, 0))

        # Progress and Log
        self.progress = ttk.Progressbar(main_frame, orient="horizontal", mode="determinate")
        self.progress.pack(fill="x", pady=(10, 5))

        self.log_box = tk.Text(main_frame, height=8, font=("Consolas", 9), bg="#1e272e", fg="#d2dae2")
        self.log_box.pack(fill="both", expand=True)

    def browse_in(self):
        folder = filedialog.askdirectory()
        if folder:
            self.str_in.set(folder)

    def log(self, message):
        self.ui_queue.put(("log", message))

    def _pump_ui_queue(self):
        try:
            while True:
                msg_type, data = self.ui_queue.get_nowait()
                if msg_type == "log":
                    self.log_box.insert(tk.END, data + "\n")
                    self.log_box.see(tk.END)
                elif msg_type == "progress":
                    self.progress["value"] = data
                elif msg_type == "progress_max":
                    self.progress["maximum"] = data
                elif msg_type == "finish":
                    self.btn_start.config(state="normal", text="📄 GENERATE CSV", bg="#27ae60")
                    self.btn_cancel.config(state="disabled")
                    self.running = False
        except queue.Empty:
            pass
        finally:
            self.after(100, self._pump_ui_queue)

    def start_gen(self):
        target_dir = self.str_in.get()
        if not target_dir or not os.path.isdir(target_dir):
            messagebox.showwarning("Warning", "Please select a valid assets directory.")
            return

        self.running = True
        self.cancel_event.clear()
        self.btn_start.config(state="disabled", text="Generating...", bg="#7f8c8d")
        self.btn_cancel.config(state="normal")
        self.log_box.delete("1.0", tk.END)
        self.progress["value"] = 0

        t_title = self.str_title.get().strip()
        t_tags = self.str_tags.get().strip()

        threading.Thread(target=self._gen_thread, args=(Path(target_dir), t_title, t_tags), daemon=True).start()

    def stop_gen(self):
        if self.running:
            self.cancel_event.set()
            self.log("[!] Stop requested...")
            self.btn_cancel.config(state="disabled", text="Stopping...")

    def _gen_thread(self, target_dir, base_title, base_tags):
        try:
            valid_exts = {".jpg", ".png", ".svg", ".eps", ".ai", ".jpeg"}
            files = []
            for p in target_dir.rglob("*"):
                if p.is_file() and p.suffix.lower() in valid_exts:
                    files.append(p)
            
            if not files:
                self.log("[-] No valid assets found (.jpg, .png, .svg, .eps, .ai).")
                return

            self.ui_queue.put(("progress_max", len(files)))
            self.log(f"[*] Found {len(files)} assets. Generating CSV...")

            out_csv = target_dir / "stock_metadata.csv"
            
            # Formats: Filename, Title, Keywords, Category
            rows = []
            for idx, f in enumerate(files, 1):
                if self.cancel_event.is_set():
                    self.log("[!] Aborted.")
                    break
                
                # Dynamic title generation
                title = f"{base_title} {idx:03d}"
                # Add file format as tag
                ext_tag = f.suffix.lower().replace(".", "")
                tags = f"{base_tags}, {ext_tag}"
                
                rows.append({
                    "Filename": f.name,
                    "Title": title,
                    "Keywords": tags,
                    "Category": "1" # default to some category
                })
                
                if idx % 10 == 0:
                    self.ui_queue.put(("progress", idx))
            
            if rows:
                with open(out_csv, "w", newline="", encoding="utf-8") as csvfile:
                    fieldnames = ["Filename", "Title", "Keywords", "Category"]
                    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                    writer.writeheader()
                    writer.writerows(rows)
                self.log(f"[+] Successfully wrote {len(rows)} entries to:")
                self.log(f"    {out_csv}")
                self.ui_queue.put(("progress", len(files)))
            
        except Exception as e:
            self.log(f"[-] Pipeline stopped: {e}")
        finally:
            self.ui_queue.put(("finish", None))
            self.log("[*] Task Completed.")

if __name__ == "__main__":
    app = CSVGeneratorApp()
    app.mainloop()
