import shutil

total,used,free=shutil.disk_usage('/')
print(f"Total: {total//(2**30)} GB")
print(f"used: {used//(2**30)} GB")
print(f"free: {free//(2**30)} GB")

#pedcentage Usage
Percentage_Usage = (used/total) *100
print(f"Disk Usage in percentage {Percentage_Usage:.2f}%")

