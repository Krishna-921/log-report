Analyze the Apache access log located at /app/access.log and produce a JSON report at /app/report.json.

1. Read every non-empty line from /app/access.log.
2. Count the total number of requests and store the value in the field "total_requests".
3. Count the number of unique client IP addresses and store the value in the field "unique_ips".
4. Determine the most frequently requested path and store the value in the field "top_path".
5. Write a valid JSON object to /app/report.json containing exactly these fields:
   - total_requests (integer)
   - unique_ips (integer)
   - top_path (string)

Do not modify /app/access.log.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
