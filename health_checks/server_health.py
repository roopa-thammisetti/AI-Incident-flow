# from utils.ssh_connection import execute_command
# def check_server_health(ssh): # created server health checks
#     print("\n========== SERVER HEALTH CHECK ==========")
#     health_report = {} #created dictionary to store the result
#     commands = {
#         "Hostname": "hostname",
#         "OS Version": "cat /etc/redhat-release",
#         "Uptime": "uptime",
#         "CPU": "lscpu | grep 'CPU(s)'",
#         "Memory": "free -m",
#         "Disk": "df -h"
#     }

   
#     for check_name, command in commands.items(): #To run each command using for loop for iteration
#         print("\n" + check_name + ":")
#         result = execute_command(ssh, command) #executing each cmd here
#         print(result)
#         health_report[check_name] = result #here saving the values in dict

#     print("=========================================\n")

#     return health_report

#============================================

# Proof of concept code:



def check_server_health():
    print("\n========== SERVER HEALTH CHECK ==========")
    hostname = "rhel-server" # Storing all health check results in variables
    os_version = "Red Hat Enterprise Linux release 9.3"
    uptime = "10:32:15 up 45 days, 3 users, load average: 0.25, 0.30, 0.28"
    cpu = "CPU(s): 8"
    memory = """
              total        used        free
Mem:           8192        3450        4742
Swap:          2048         120        1928
"""
    disk = """
Filesystem      Size  Used Avail Use%
/opt/mqm       100G   42G   58G  43%
/var/mqm         1G  200M  824M  20%
"""

    # I am going to print the results

    print("\nHostname:")
    print(hostname)

    print("\nOS Version:")
    print(os_version)

    print("\nUptime:")
    print(uptime)

    print("\nCPU:")
    print(cpu)

    print("\nMemory:")
    print(memory)

    print("\nDisk:")
    print(disk)

    print("=========================================")

    # Here we are returing all the results in dictionary

    health_report = {
        "Hostname": hostname,
        "OS Version": os_version,
        "Uptime": uptime,
        "CPU": cpu,
        "Memory": memory,
        "Disk": disk
    }

    return health_report