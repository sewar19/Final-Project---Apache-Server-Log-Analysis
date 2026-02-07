import re
from collections import Counter
from datetime import datetime

# اسم ملف السجل
LOG_FILE = "access.log"
REPORT_FILE = "report_apache.txt"

# Regular Expression لتحليل سجل Apache
log_pattern = re.compile(
    r'(?P<ip>\d+\.\d+\.\d+\.\d+).*'
    r'\[(?P<datetime>[^\]]+)\]\s'
    r'"(?P<method>GET|POST)\s'
    r'(?P<resource>[^\s]+).*"\s'
    r'(?P<status>\d{3})'
)

# Counters
ip_counter = Counter()
status_counter = Counter()
resource_counter = Counter()
hour_counter = Counter()

# قراءة ملف السجل
with open(LOG_FILE, "r") as file:
    for line in file:
        match = log_pattern.search(line)
        if match:
            ip = match.group("ip")
            date_time = match.group("datetime")
            method = match.group("method")
            resource = match.group("resource")
            status = match.group("status")

            # استخراج الساعة
            hour = datetime.strptime(
                date_time.split()[0], "%d/%b/%Y:%H:%M:%S"
            ).hour

            # تحديث العدادات
            ip_counter[ip] += 1
            status_counter[status] += 1
            resource_counter[resource] += 1
            hour_counter[hour] += 1

# النتائج
most_common_ip = ip_counter.most_common(1)[0]
most_common_status = status_counter.most_common()
most_common_resource = resource_counter.most_common(1)[0]
peak_hour = hour_counter.most_common(1)[0]

# طباعة النتائج
print("Apache Log Analysis Report")
print("-" * 30)

print(f"Most frequent IP address: {most_common_ip[0]} ({most_common_ip[1]} times)")
print("HTTP Status Codes count:")
for status, count in most_common_status:
    print(f"  {status}: {count}")

print(f"Most requested resource: {most_common_resource[0]} ({most_common_resource[1]} times)")
print(f"Peak hour: {peak_hour[0]}:00 with {peak_hour[1]} requests")

# حفظ النتائج في ملف
with open(REPORT_FILE, "w") as report:
    report.write("Apache Log Analysis Report\n")
    report.write("-" * 30 + "\n")
    report.write(f"Most frequent IP address: {most_common_ip[0]} ({most_common_ip[1]} times)\n")
    report.write("HTTP Status Codes count:\n")
    for status, count in most_common_status:
        report.write(f"  {status}: {count}\n")
    report.write(f"Most requested resource: {most_common_resource[0]} ({most_common_resource[1]} times)\n")
    report.write(f"Peak hour: {peak_hour[0]}:00 with {peak_hour[1]} requests\n")
