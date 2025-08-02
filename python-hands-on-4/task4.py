"""
Task 4: Tech Conference Registration
The Jos Tech Conference registered participants under ticket categories:

participants = {"VIP": "Alice", "Regular": "Bob", "Student": "Charlie"}

During the first day:
- A "Guest" participant named "Daisy" joined.
- The "Student" participant canceled their registration.
- The organizers created a record for the day before removing the most recently added participant from the live system.
"""

# print(participants_snapshot)
# print(participants)

participants = {"VIP":"Alice", "Regular":"Bob", "Student":"charlie"}
print(participants)
daisy = {"Guest":"Daisy"}
participants.update(daisy) 
print(participants)
dailyRecord = participants.copy()
participants.pop("Student")
print(participants)
participants.popitem()
print("Daily Record:", dailyRecord)
print("Live System After Removal:", participants)
