import shutil

total,used,free=shutil.disk_usage('/')

print(f"TOTAL : {total//(2**30)}GB")
print(f"FREE : {free//(2**30)}GB")
print(f"USED : {used//(2**30)}GB")

percentage_used = (used/total) *100
print(f"Disk Usage {percentage_used: .2f}%")