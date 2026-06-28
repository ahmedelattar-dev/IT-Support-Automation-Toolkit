from modules.health_checker import health_check
from modules.ticket_storage import save_ticket

def process_ticket():

    print("\n===== SUPPORT TICKET ENGINE =====\n")

    ticket_id = input(
        "Ticket ID: "
    )

    issue = input(
        "Describe issue: "
    ).lower()

    save_ticket(ticket_id, issue)

    print("\nAnalyzing ticket...\n")

    if "internet" in issue:

        print(
            f"Ticket #{ticket_id}"
        )

        print(
            "\nPossible cause:"
        )

        print(
            "Network / DNS issue"
        )

        print(
            "\nSuggested actions:"
        )

        print(
            "1. Run Network Diagnostics"
        )

        print(
            "2. Flush DNS"
        )

        print(
            "3. Check router"
        )


    elif "slow" in issue:

        print(
            f"Ticket #{ticket_id}"
        )

        print(
            "\nPossible cause:"
        )

        print(
            "System performance issue"
        )

        print(
            "\nRunning health analysis...\n"
        )

        warnings = health_check()

        if warnings:

            print(
                "\nDetected problems:"
            )

            for warning in warnings:

                print(warning)

        else:

            print(
                "\nNo obvious performance problems detected"
            )


    elif "storage" in issue:

        print(
            f"Ticket #{ticket_id}"
        )

        print(
            "\nPossible cause:"
        )

        print(
            "Low storage space"
        )

        print(
            "\nSuggested actions:"
        )

        print(
            "1. Delete temp files"
        )

        print(
            "2. Remove unused applications"
        )

        print(
            "3. Empty recycle bin"
        )


    else:

        print(
            f"Ticket #{ticket_id}"
        )

        print(
            "\nNo diagnosis available"
        )

        print(
            "Escalate to technician"
        )


if __name__ == "__main__":

    process_ticket()