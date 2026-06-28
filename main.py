from modules.system_info import get_system_info
from modules.network_tools import network_diagnostics
from modules.health_checker import health_check
from modules.ticket_engine import process_ticket
from modules.log_analyzer import analyze_logs
from modules.disk_cleanup import analyze_disk


def main():

    while True:

        print("\n===== IT SUPPORT AUTOMATION TOOLKIT =====\n")

        print("1. System Information")
        print("2. Network Diagnostics")
        print("3. Health Checker")
        print("4. Ticket Engine")
        print("5. Log Analyzer")
        print("6. Disk Cleanup Analyzer")
        print("7. Exit")

        choice = input("\nSelect option: ")

        if choice == "1":

            get_system_info()

        elif choice == "2":

            network_diagnostics()

        elif choice == "3":

            health_check()

        elif choice == "4":

            process_ticket()

        elif choice=="5":

            analyze_logs()

        elif choice=="6":

            analyze_disk()

        elif choice=="7":

            print("\nExiting Toolkit...")

            break

        else:

            print("\nInvalid option. Try again.")


if __name__ == "__main__":

    main()