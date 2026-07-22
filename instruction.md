The file /app/access.log contains an Apache-style access log. Each non-empty line is one request in the common format: the client IP address is the first whitespace-separated field, and the request line (e.g. "GET /index.html HTTP/1.1") appears in double quotes, with the request path as its second token.

Analyze the log and write a summary report as JSON to the absolute path /app/report.json. The report must be a single JSON object with exactly these three keys:

- "total_requests": the number of non-empty lines in the log (integer)
- "unique_ips": the number of distinct client IP addresses (integer)
- "top_path": the request path that appears most often (string; this log has a single unique most-requested path, so no tie-breaking is needed)

Success criteria:

1. /app/report.json exists and parses as a JSON object containing exactly the keys "total_requests", "unique_ips", and "top_path".
2. "total_requests" equals the number of non-empty lines in /app/access.log.
3. "unique_ips" equals the number of distinct client IP addresses in /app/access.log.
4. "top_path" equals the most frequently requested path in /app/access.log.
