import pandas as pd
from datetime import datetime
import os

class AttendanceSystem:

    def __init__(self):
        self.marked_names = set()

        # Create attendance folder if not exists
        if not os.path.exists("attendance"):
            os.makedirs("attendance")

        # Create file for today
        self.date_today = datetime.now().strftime("%Y-%m-%d")
        self.file_path = f"attendance/attendance_{self.date_today}.csv"

        # Create CSV if not exists
        if not os.path.isfile(self.file_path):
            df = pd.DataFrame(columns=["Name", "Date", "Time"])
            df.to_csv(self.file_path, index=False)

    def mark_attendance(self, name):

        # Ignore unknown faces
        if name == "Unknown":
            return "Unknown face - not recorded"

        # Prevent duplicate
        if name in self.marked_names:
            return f"{name} already marked"

        now = datetime.now()
        date = now.strftime("%Y-%m-%d")
        time = now.strftime("%H:%M:%S")

        # Add to set
        self.marked_names.add(name)

        # Save to CSV
        new_entry = pd.DataFrame([[name, date, time]],
                                 columns=["Name", "Date", "Time"])

        new_entry.to_csv(self.file_path, mode='a', header=False, index=False)

        return f"{name} marked present at {time}"

    def view_attendance(self):
        try:
            df = pd.read_csv(self.file_path)
            return df
        except:
            return "No attendance found"