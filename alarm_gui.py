import tkinter as tk
from tkinter import messagebox
import datetime
import time
import threading
import os

try:
    from playsound import playsound
except ImportError:
    print("⚠️ Install playsound with: pip install playsound==1.2.2")
    playsound = None


class AlarmClock:
    def __init__(self, root):
        self.root = root
        self.root.title("⏰ Alarm Clock")
        self.root.geometry("350x250")

        self.alarm_time = None
        self.ringtone = tk.StringVar(value="beep")
        self.snooze_minutes = 5
        self.max_snoozes = 3
        self.snoozes_used = 0
        self.alarm_active = False

        # --- UI Elements ---
        tk.Label(root, text="Set Alarm (HH:MM)", font=("Arial", 12)).pack(pady=5)
        self.time_entry = tk.Entry(root, font=("Arial", 12))
        self.time_entry.pack(pady=5)

        tk.Label(root, text="Choose Ringtone:", font=("Arial", 12)).pack(pady=5)
        self.ringtone_menu = tk.OptionMenu(root, self.ringtone, "beep", "song1.mp3", "song2.mp3")
        self.ringtone_menu.pack(pady=5)

        self.set_btn = tk.Button(root, text="Set Alarm", command=self.set_alarm, bg="green", fg="white")
        self.set_btn.pack(pady=5)

        self.stop_btn = tk.Button(root, text="Stop", command=self.stop_alarm, state="disabled", bg="red", fg="white")
        self.stop_btn.pack(pady=5)

        self.snooze_btn = tk.Button(root, text="Snooze", command=self.snooze_alarm, state="disabled", bg="orange")
        self.snooze_btn.pack(pady=5)

        self.status_label = tk.Label(root, text="No alarm set.", font=("Arial", 10))
        self.status_label.pack(pady=10)

        # Start checking alarms in background
        threading.Thread(target=self.check_alarm, daemon=True).start()

    def set_alarm(self):
        self.alarm_time = self.time_entry.get()
        self.snoozes_used = 0
        self.alarm_active = True
        self.status_label.config(text=f"✅ Alarm set for {self.alarm_time}")
        messagebox.showinfo("Alarm Set", f"Alarm is set for {self.alarm_time}")

    def play_ringtone(self):
        if self.ringtone.get() == "beep":
            for _ in range(5):
                print("\a 🔔 Alarm 🔔")
                time.sleep(1)
        else:
            if playsound:
                try:
                    playsound(self.ringtone.get())
                except Exception as e:
                    print(f"⚠️ Could not play sound: {e}")
            else:
                print("\a 🔔 Beep 🔔")

    def check_alarm(self):
        while True:
            if self.alarm_active and self.alarm_time == datetime.datetime.now().strftime("%H:%M"):
                self.trigger_alarm()
            time.sleep(30)

    def trigger_alarm(self):
        self.status_label.config(text="🚨 Alarm Ringing! 🚨")
        self.stop_btn.config(state="normal")
        self.snooze_btn.config(state="normal")
        threading.Thread(target=self.play_ringtone, daemon=True).start()
        messagebox.showwarning("Alarm", "⏰ Wake up! Your alarm is ringing!")

    def stop_alarm(self):
        self.alarm_active = False
        self.stop_btn.config(state="disabled")
        self.snooze_btn.config(state="disabled")
        self.status_label.config(text="✅ Alarm stopped.")
        messagebox.showinfo("Stopped", "Alarm stopped successfully.")

    def snooze_alarm(self):
        if self.snoozes_used < self.max_snoozes:
            self.snoozes_used += 1
            next_alarm = datetime.datetime.now() + datetime.timedelta(minutes=self.snooze_minutes)
            self.alarm_time = next_alarm.strftime("%H:%M")
            self.status_label.config(text=f"😴 Snoozed! Next alarm at {self.alarm_time}")
            self.stop_btn.config(state="disabled")
            self.snooze_btn.config(state="disabled")
            messagebox.showinfo("Snoozed", f"Snoozed for {self.snooze_minutes} minutes")
        else:
            messagebox.showwarning("Limit Reached", "⚠️ Max snoozes used! Alarm stopped.")
            self.stop_alarm()


if __name__ == "__main__":
    root = tk.Tk()
    app = AlarmClock(root)
    root.mainloop()
