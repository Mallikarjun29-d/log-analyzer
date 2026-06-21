import random, datetime

PATHS    = ["/", "/api/users", "/api/orders", "/login", "/admin"]
STATUSES = [200]*70 + [404]*15 + [500]*5 + [301]*10
IPS      = ["192.168.1.1", "10.0.0.5", "203.0.113.42", "198.51.100.7", "172.16.0.3"]

with open("sample.log", "w") as f:
    for _ in range(1000):
        ip     = random.choice(IPS)
        ts     = datetime.datetime(2026,6,21,10,0,0) + datetime.timedelta(seconds=random.randint(0,86400))
        path   = random.choice(PATHS)
        status = random.choice(STATUSES)
        size   = random.randint(200, 5000)
        line   = f'{ip} - - [{ts.strftime("%d/%b/%Y:%H:%M:%S +0000")}] "GET {path} HTTP/1.1" {status} {size}\n'
        f.write(line)

print("Created sample.log with 1000 lines")