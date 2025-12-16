from datetime import datetime, date

now = datetime.now()

print("Date & Time: ", now)
print("Date: ", now.date())
print("Year: ", now.year)
print("month: ", now.month)
print("day: ", now.day)
print("hr: ", now.hour)
print("min: ", now.minute)

print(now.weekday())


myday=date(2023,12,25)
print(f"Specific Date: {myday}")


print("Default Date and Time:", now)
print(f"Format Time: {now.strftime('%d-%m-%Y %H:%M:%S')}")


date_str= "2024-04-15"
date_ob=datetime.strptime(date_str,"%Y-%m-%d")
print(date_ob)