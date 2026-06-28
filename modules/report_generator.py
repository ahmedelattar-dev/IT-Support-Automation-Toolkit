from datetime import datetime

def generate_report(system_data):
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = (f"reports/system_report_{timestamp}.txt")

    with open(filename,"w") as report:
        report.write("===== SYSTEM INFORMATION REPORT =====\n\n")
        for key,value in system_data.items():
            report.write(f"{key}: {value}\n")
    print(f"\nReport saved successfully:\n{filename}")
