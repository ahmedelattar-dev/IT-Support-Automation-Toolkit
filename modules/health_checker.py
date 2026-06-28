from modules.system_info import get_system_info


def health_check():

    system_data = get_system_info()

    print("\n===== HEALTH CHECK =====\n")

    warnings = []

    # CPU Check
    cpu_usage = float(
        system_data["CPU Usage"].replace("%", "")
    )

    if cpu_usage > 80:
        warnings.append(
            "⚠ High CPU usage detected"
        )

    else:
        print("✓ CPU usage normal")


    # RAM Check
    ram_usage = float(
        system_data["RAM Usage"].replace("%", "")
    )

    if ram_usage > 90:
        warnings.append(
            "⚠ High RAM usage detected"
        )

    else:
        print("✓ RAM usage normal")


    # Disk Check
    disk_usage = float(
        system_data["Disk Usage"].replace("%", "")
    )

    if disk_usage > 85:
        warnings.append(
            "⚠ Disk usage critical"
        )

    else:
        print("✓ Disk usage normal")


    print("\n===== RESULTS =====\n")

    if warnings:

        for warning in warnings:

            print(warning)

    else:

        print("✓ No issues detected")


    return warnings


if __name__ == "__main__":

    health_check()