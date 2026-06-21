import re
from dataclasses import dataclass
from datetime import datetime

@dataclass
class LogEntry:
    ip:        str
    timestamp: datetime
    method:    str
    path:      str
    status:    int
    size:      int

LOG_PATTERN = re.compile(
    r'(?P<ip>\S+) \S+ \S+ \[(?P<time>[^\]]+)\] '
    r'"(?P<method>\S+) (?P<path>\S+) \S+" '
    r'(?P<status>\d{3}) (?P<size>\d+|-)'
)

def parse_log(filepath):
    entries = []
    with open(filepath) as f:
        for line in f:
            match = LOG_PATTERN.match(line)
            if not match:
                continue
            entries.append(LogEntry(
                ip        = match.group("ip"),
                timestamp = datetime.strptime(match.group("time"), "%d/%b/%Y:%H:%M:%S %z"),
                method    = match.group("method"),
                path      = match.group("path"),
                status    = int(match.group("status")),
                size      = int(match.group("size")) if match.group("size") != "-" else 0
            ))
    return entries