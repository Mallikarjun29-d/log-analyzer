from collections import Counter

def detect_issues(entries):
    issues = []
    total  = len(entries)

    if total == 0:
        return ["No log entries found"], {}, {}, {}

    status_counts = Counter(e.status for e in entries)
    ip_counts     = Counter(e.ip     for e in entries)
    path_counts   = Counter(e.path   for e in entries)

    rate_404 = status_counts.get(404, 0) / total * 100
    if rate_404 > 5:
        issues.append(f"HIGH 404 RATE: {rate_404:.1f}% of requests return 404")

    server_errors = sum(v for k, v in status_counts.items() if k >= 500)
    if server_errors > 0:
        issues.append(f"SERVER ERRORS: {server_errors} requests returned 5xx status")

    for ip, count in ip_counts.most_common(3):
        if count > total * 0.20:
            pct = count / total * 100
            issues.append(f"SUSPICIOUS IP: {ip} made {count} requests ({pct:.1f}% of traffic)")

    return issues, status_counts, ip_counts, path_counts