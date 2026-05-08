from src.analyzer import analyze_logs

def main():
    file_path = "logs/sample_logs.txt"
    result = analyze_logs(file_path)

    print("\n=== CYBER SECURITY REPORT ===")

    if result:
        for ip, count in result.items():
            print(f"Suspicious IP: {ip} ({count} failed attempts)")
    else:
        print("No suspicious activity detected.")

if __name__ == "__main__":
    main()