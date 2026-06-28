import win32evtlog
from collections import Counter

def analyze_logs():

    print("\n===== WINDOWS LOG ANALYZER =====\n")

    server = "localhost"

    log_type = "System"

    hand = win32evtlog.OpenEventLog(server, log_type)

    flags = (
        win32evtlog.EVENTLOG_BACKWARDS_READ
        |
        win32evtlog.EVENTLOG_SEQUENTIAL_READ
    )

    events = []

    total_events = 50


    while len(events) < total_events:

        records = win32evtlog.ReadEventLog(
            hand,
            flags,
            0
        )

        if not records:

            break

        events.extend(
            records
        )


    errors = []


    for event in events:

        if event.EventType == 1:

            source = event.SourceName

            errors.append(
                source
            )


    error_count = Counter(
        errors
    )


    print(
        "===== TOP ERROR SOURCES =====\n"
    )


    if error_count:

        for error,count in error_count.most_common(5):

            print(
                f"{error}: {count}"
            )

    else:

        print(
            "No recent critical errors found"
        )


if __name__=="__main__":

    analyze_logs()