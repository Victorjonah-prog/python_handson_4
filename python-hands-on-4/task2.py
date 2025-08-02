"""
Task 2: Airport Luggage Tracker
At Jos Airport, the luggage department tracked passengers and their luggage weights:

luggage = [("Alice", 23),( "Bob", 18), ("Charlie", 25)]

- you need to map each user to its corresponding luggage weight value.

Before the flight took off:
- A late passenger "Daisy" checked in with 20kg of luggage.
- Bob’s luggage went missing.
- The staff prepared a daily report before resetting for the next flight.
"""


luggage = [("Alice", 23), ("Bob", 18), ("Charlie", 25)]
print(luggage)

luggage_dict = dict(luggage)
print(luggage_dict)
luggage_dict["Daisy"] = 20
print(luggage_dict)
luggage_dict.pop("Bob",)
print(luggage_dict)

print("Daily Luggage Report:")
print(f"Alice: {luggage_dict.get('Alice')}kg")
print(f"Charlie: {luggage_dict.get('Charlie')}kg")
print(f"Daisy: {luggage_dict.get('Daisy')}kg")



