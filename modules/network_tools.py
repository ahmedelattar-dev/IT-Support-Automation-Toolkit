import socket
import subprocess


def network_diagnostics():

    print("\n===== NETWORK DIAGNOSTICS =====\n")

    # Local info
    hostname = socket.gethostname()
    ip = socket.gethostbyname(hostname)

    print(f"Hostname: {hostname}")
    print(f"Local IP: {ip}")

    # Gateway test (simple simulation)
    print("\nPinging Google DNS (8.8.8.8)...")

    ping_result = subprocess.run(
        ["ping", "8.8.8.8", "-n", "2"],
        capture_output=True,
        text=True
    )

    if "TTL=" in ping_result.stdout:

        print("✓ Internet connection is ACTIVE")

    else:

        print("⚠ Internet connection FAILED")

    # DNS test
    try:

        socket.gethostbyname("google.com")

        print("✓ DNS resolution working")

    except:

        print("⚠ DNS issue detected")