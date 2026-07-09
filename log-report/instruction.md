There is an Apache-style access log at /app/access.log in the working directory.
Analyze the traffic it records and write a summary report as a JSON object to the
absolute path /app/report.json.

The JSON object must contain exactly these keys:
- "total_requests": the total number of requests in the log (one per non-empty line), as an integer.
- "unique_ips": the number of distinct client IP addresses (the first field of each line), as an integer.
- "top_path": the request path that appears most often, as a string (e.g. "/index.html").

Success criteria:
1. /app/report.json exists and contains a single JSON object with the keys total_requests, unique_ips, and top_path.
2. total_requests equals the number of requests in the log.
3. unique_ips equals the number of distinct client IP addresses.
4. top_path equals the most frequently requested path.
