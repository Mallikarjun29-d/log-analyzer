def generate_report(entries, issues, status_counts, ip_counts, path_counts):
    total   = len(entries)
    err_pct = sum(v for k, v in status_counts.items() if k >= 400) / total * 100

    print("=" * 52)
    print("     WEB SERVER LOG ANALYSIS REPORT")
    print("=" * 52)
    print(f"  Total requests  : {total:,}")
    print(f"  Unique IPs      : {len(ip_counts)}")
    print(f"  Error rate      : {err_pct:.1f}%")
    print()

    print("── Status Code Breakdown ──────────────────")
    for code, count in sorted(status_counts.items()):
        bar   = "█" * (count * 25 // total)
        label = {200: "OK", 301: "Redirect", 404: "Not Found", 500: "Server Error"}.get(code, "")
        print(f"  {code} {label:<13} {bar:<25} {count}")

    print()
    print("── Top 5 Requested Paths ──────────────────")
    for path, count in path_counts.most_common(5):
        print(f"  {count:>6}  {path}")

    print()
    print("── Top 3 IP Addresses ─────────────────────")
    for ip, count in ip_counts.most_common(3):
        print(f"  {count:>6}  {ip}")

    print()
    print("── Issues Detected ────────────────────────")
    if issues:
        for issue in issues:
            print(f"  [!] {issue}")
    else:
        print("  [OK] No issues detected")