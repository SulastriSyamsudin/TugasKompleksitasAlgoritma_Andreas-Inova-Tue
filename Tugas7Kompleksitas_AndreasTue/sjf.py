schedule = [5, 10, 3, 8, 2]

# Urutkan dari yang paling singkat
schedule.sort()

total_waiting_time = 0
waiting_time_list = []
current_wait = 0

for time in schedule:
    waiting_time_list.append(current_wait)
    current_wait += time

total_waiting_time = sum(waiting_time_list)
avg_wait = total_waiting_time / len(schedule)

print("Urutan eksekusi:", schedule)
print("Waktu tunggu masing-masing:", waiting_time_list)
print("Total waktu tunggu:", total_waiting_time)
print("Rata-rata waktu tunggu:", avg_wait)