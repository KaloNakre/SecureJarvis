import tkinter as tk
from tkinter import scrolledtext
import threading
import time
import os

LOG_FILE = "logs/activity.log"


class LogDashboard:

    def __init__(self, root):
        self.root = root
        self.root.title("SecureJarvis - Real-Time Security Dashboard")
        self.root.geometry("800x550")
        self.root.configure(bg="#111")

        # 🔷 Header
        self.title = tk.Label(
            root,
            text="SECUREJARVIS LIVE SECURITY LOGS",
            font=("Arial", 16, "bold"),
            fg="white",
            bg="#111"
        )
        self.title.pack(pady=10)

        # 📜 Log display
        self.log_area = scrolledtext.ScrolledText(
            root,
            wrap=tk.WORD,
            width=95,
            height=25,
            font=("Consolas", 10)
        )
        self.log_area.pack(padx=10, pady=10)

        self.log_area.config(state='disabled')

        # 🎛️ Buttons
        btn_frame = tk.Frame(root, bg="#111")
        btn_frame.pack()

        clear_btn = tk.Button(
            btn_frame,
            text="Clear Logs",
            command=self.clear_logs,
            bg="red",
            fg="white",
            width=15
        )
        clear_btn.pack(side=tk.LEFT, padx=5)

        refresh_btn = tk.Button(
            btn_frame,
            text="Refresh",
            command=self.force_refresh,
            bg="green",
            fg="white",
            width=15
        )
        refresh_btn.pack(side=tk.LEFT, padx=5)

        # 🔄 log tracking
        self.running = True
        self.last_size = 0

        # 🚀 start thread
        thread = threading.Thread(target=self.update_logs)
        thread.daemon = True
        thread.start()

    # ----------------------------
    # 🔄 LIVE LOG READER
    # ----------------------------
    def update_logs(self):
        while self.running:
            try:
                if os.path.exists(LOG_FILE):
                    with open(LOG_FILE, "r") as f:
                        f.seek(self.last_size)
                        new_data = f.read()
                        self.last_size = f.tell()

                        if new_data:
                            self.append_log(new_data)

                time.sleep(1)

            except Exception as e:
                self.append_log(f"[ERROR] {str(e)}\n")

    # ----------------------------
    # 📌 ADD LOGS WITH COLORS
    # ----------------------------
    def append_log(self, text):
        self.log_area.config(state='normal')

        for line in text.splitlines():
            tag = self.get_tag(line)

            self.log_area.insert(tk.END, line + "\n", tag)

        self.apply_colors()

        self.log_area.yview(tk.END)
        self.log_area.config(state='disabled')

    # ----------------------------
    # 🎨 LOG COLOR SYSTEM
    # ----------------------------
    def apply_colors(self):
        self.log_area.tag_config("INFO", foreground="white")
        self.log_area.tag_config("WARNING", foreground="orange")
        self.log_area.tag_config("ALERT", foreground="red")
        self.log_area.tag_config("ERROR", foreground="purple")

    def get_tag(self, line):
        if "[ALERT]" in line:
            return "ALERT"
        elif "[WARNING]" in line:
            return "WARNING"
        elif "[ERROR]" in line:
            return "ERROR"
        else:
            return "INFO"

    # ----------------------------
    # 🧹 CLEAR LOGS
    # ----------------------------
    def clear_logs(self):
        self.log_area.config(state='normal')
        self.log_area.delete(1.0, tk.END)
        self.log_area.config(state='disabled')

    # ----------------------------
    # 🔄 FORCE REFRESH
    # ----------------------------
    def force_refresh(self):
        self.last_size = 0
        self.append_log("\n[INFO] Manual refresh triggered\n")


# ----------------------------
# 🚀 RUN DASHBOARD
# ----------------------------
def start_dashboard():
    root = tk.Tk()
    app = LogDashboard(root)
    root.mainloop()


if __name__ == "__main__":
    start_dashboard()