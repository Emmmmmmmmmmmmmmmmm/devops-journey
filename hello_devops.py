import datetime
# hello_devops.py
# 1.定义变量
name = "Dev Ops Engineer"
day = datetime.datetime.now().strftime("%A")
status = "Ready to automatel"

# 2.打印问候语（使用f-string）
print(f"Hello,{name}!")
print(f"Today is {day}.")
print(f"Status: {status}!")

# 3. 简单的计算（展示 Python的数学能力）
tasks_done = 1
total_tasks = 10
porgress = (tasks_done / total_tasks) * 100

print(f" Progrees: {porgress}% completed.")
