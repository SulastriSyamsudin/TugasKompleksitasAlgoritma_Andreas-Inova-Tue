# Data aktivitas
activities = [
    ("A", 1, 4),
    ("B", 3, 5),
    ("C", 0, 6),
    ("D", 5, 7),
    ("E", 8, 9),
    ("F", 5, 9)
]

print("\n=== Versi 1: Berdasarkan Waktu Selesai ===")
# Sort berdasarkan waktu selesai
v1 = sorted(activities, key=lambda x: x[2])

selected_v1 = []
finish_time = 0
for act in v1:
    if act[1] >= finish_time:
        selected_v1.append(act[0])
        finish_time = act[2]

print("Aktivitas terpilih:", selected_v1)
print("Total:", len(selected_v1))

print("\n=== Versi 2: Berdasarkan Durasi ===")
# Sort berdasarkan durasi aktivitas
v2 = sorted(activities, key=lambda x: x[2]-x[1])

selected_v2 = []
finish_time = 0
for act in v2:
    if act[1] >= finish_time:
        selected_v2.append(act[0])
        finish_time = act[2]

print("Aktivitas terpilih:", selected_v2)
print("Total:", len(selected_v2))