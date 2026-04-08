with open("scan_results_raw.txt", "r") as file:
    lines = file.readlines()

output_lines = []
output_lines.append("Sanitized Device List:\n")

for line in lines:
    line = line.strip()

    if not line:
        continue

    if "10.0.2" in line:
        parts = line.split()

        if len(parts) >= 2 and parts[0].count(".") == 3:
            ip = parts[0]
            mac = parts[1]

            formatted_line = f"IP: {ip} | MAC: {mac}"
            print(formatted_line)
            output_lines.append(formatted_line + "\n")

# Save to file
with open("scan_report.txt", "w") as report:
    report.writelines(output_lines)

print("\nReport saved to scan_report.txt")
