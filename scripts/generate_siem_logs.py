#!/usr/bin/env python3
import argparse, json, random
from datetime import datetime, timedelta, timezone

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--count", type=int, default=500)
    p.add_argument("--output", required=True)
    args = p.parse_args()

    rng = random.Random(args.seed)
    base = datetime(2025, 1, 1, tzinfo=timezone.utc)
    users = ["alice", "bob", "charlie", "dave", "eve"]
    normal_ips = [f"10.0.1.{i}" for i in range(1, 50)]
    bad_ips = [f"203.0.113.{i}" for i in range(1, 20)]

    with open(args.output, "w") as f:
        for i in range(args.count):
            ts = (base + timedelta(seconds=i * rng.randint(1, 5))).isoformat()
            r = rng.random()
            if r < 0.70:
                ev = {"timestamp": ts, "event_type": "auth_success", "user": rng.choice(users), "source_ip": rng.choice(normal_ips), "endpoint": "/api/v1/profile", "status_code": 200, "request_id": f"req-{args.seed}-{i:06d}"}
            elif r < 0.85:
                ev = {"timestamp": ts, "event_type": "auth_failure", "user": rng.choice(users), "source_ip": rng.choice(bad_ips), "endpoint": "/api/v1/login", "status_code": 401, "request_id": f"req-{args.seed}-{i:06d}", "reason": rng.choice(["invalid_password", "invalid_token"])}
            else:
                target = rng.choice(users)
                ev = {"timestamp": ts, "event_type": "idor_probe", "user": "attacker", "source_ip": rng.choice(bad_ips), "endpoint": f"/api/v1/users/{target}/documents", "status_code": rng.choice([200, 403, 404]), "request_id": f"req-{args.seed}-{i:06d}", "probe_target": target}
            f.write(json.dumps(ev) + "\n")

if __name__ == "__main__":
    main()
