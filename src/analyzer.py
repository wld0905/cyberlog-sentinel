from collections import defaultdict

def analyze_logs(file_path):
    failed_ips = defaultdict(int)

    with open(file_path, "r") as file:
        for line in file:
            if "failed login" in line:
                ip = line.split()[-1]
                failed_ips[ip] += 1

    suspicious = {ip: count for ip, count in failed_ips.items() if count >= 3}

    return suspicious