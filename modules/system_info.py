import platform
import socket
import getpass
import psutil

from modules.report_generator import generate_report

def get_system_info():

    hostname = socket.gethostname()

    username = getpass.getuser()

    operating_system = (
        f"{platform.system()} "
        f"{platform.release()}"
    )
    cpu_name = platform.processor()
    cpu_usage = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    total_ram = round(memory.total / (1024**3), 2)
    used_ram = round(memory.used / (1024**3), 2)
    ram_percentage = memory.percent
    disk = psutil.disk_usage('C:\\')
    total_disk = round(disk.total / (1024**3),2)
    used_disk = round(disk.used / (1024**3),2)
    free_disk = round(disk.free / (1024**3),2)
    disk_percentage = disk.percent
    try:
        ip_address = socket.gethostbyname(
        socket.gethostname())
    except:
        ip_address = "Unable to retrieve IP"

    system_data = {

        "Hostname": hostname,

        "Current User": username,

        "Operating System": operating_system,

        "CPU": cpu_name,

        "CPU Usage": f"{cpu_usage}%",

        "Total RAM": f"{total_ram} GB",

        "Used RAM": f"{used_ram} GB",

        "RAM Usage": f"{ram_percentage}%",

        "Total Storage": f"{total_disk} GB",

        "Used Storage": f"{used_disk} GB",

        "Free Storage": f"{free_disk} GB",

        "Disk Usage": f"{disk_percentage}%",

        "IP Address": ip_address

    }

    
    print("\n===== SYSTEM INFORMATION =====\n")

    for key, value in system_data.items():

        print(f"{key}: {value}")

    generate_report(system_data)
    return(system_data)

if __name__ == "__main__":
    get_system_info()