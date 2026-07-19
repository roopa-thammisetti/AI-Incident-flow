import paramiko
def connect_server(ip, username, password): # Connect to Linux server
    ssh = paramiko.SSHClient()  # Create SSH client
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy()) # Automatically accept server key
    ssh.connect(
        hostname=ip,
        username=username,
        password=password
    ) # Connect to server  
    return ssh #it will return the connection

# Executing Linux command
def execute_command(ssh, command):
    stdin, stdout, stderr = ssh.exec_command(command) # Run command
    result = stdout.read().decode() # Read output
    error = stderr.read().decode()  # Read error

    if error:
        return "ERROR: " + error # Check if command failed

    return result