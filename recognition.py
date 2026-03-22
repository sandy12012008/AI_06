from attendance import AttendanceSystem

attendance = AttendanceSystem()

# Simulated recognized names
names = ["Dharshini", "Arun", "Dharshini", "Unknown"]

for name in names:
    result = attendance.mark_attendance(name)
    print(result)