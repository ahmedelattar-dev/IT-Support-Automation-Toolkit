import csv
from datetime import datetime
import os


def save_ticket(ticket_id, issue):

    os.makedirs("tickets", exist_ok=True)

    file_path = "tickets/tickets.csv"

    file_exists = os.path.isfile(file_path)

    with open(file_path, "a", newline="") as file:

        writer = csv.writer(file)

        if not file_exists:

            writer.writerow(
                ["Timestamp", "Ticket ID", "Issue"]
            )

        writer.writerow(
            [
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                ticket_id,
                issue
            ]
        )