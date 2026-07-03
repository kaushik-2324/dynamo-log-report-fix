An Apache-style access log is at `/app/access.log`. Each non-empty line is one HTTP request; the client IP is the first whitespace-delimited field, and the request path appears inside the quoted request (e.g. `"GET /index.html HTTP/1.1"`).

Write a JSON summary report to `/app/report.json` with this shape:

```json
{
  "total_requests": <integer>,
  "unique_ips": <integer>,
  "top_path": "<string>"
}
```

Success criteria:

1. `/app/report.json` exists and is valid JSON containing exactly the keys `total_requests`, `unique_ips`, and `top_path` with integer/integer/string types respectively.
2. `total_requests` equals the number of non-empty lines in `/app/access.log`.
3. `unique_ips` equals the number of distinct client IP addresses in the log.
4. `top_path` is the HTTP request path (e.g. `/index.html`) that occurs most often; if tied, any of the tied paths is acceptable.
