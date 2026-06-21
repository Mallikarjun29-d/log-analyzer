from parser   import parse_log
from detector import detect_issues
from reporter import generate_report

def main():
    LOG_FILE = "sample.log"

    print(f"Analyzing: {LOG_FILE}...")
    entries = parse_log(LOG_FILE)
    print(f"Parsed {len(entries)} entries.")

    issues, status_counts, ip_counts, path_counts = detect_issues(entries)

    generate_report(entries, issues, status_counts, ip_counts, path_counts)

if __name__ == "__main__":
    main()