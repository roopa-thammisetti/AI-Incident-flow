import paramiko

# Connect to Linux server
def connect_server(ip, username, password):

    ssh = paramiko.SSHClient()

    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    ssh.connect(ip, username=username, password=password)

    return ssh


# Run Linux or MQ command
def run_command(ssh, command):

    stdin, stdout, stderr = ssh.exec_command(command)

    output = stdout.read().decode()

    error = stderr.read().decode()

    # Check for command error
    if error:
        return "ERROR: " + error

    return output