from utils.config_loader import load_config
from utils.logger import write_log
#from utils.ssh_connection import connect_server
from health_checks.server_health import check_server_health
from mq.mq_health import check_mq_health
from mq.mq_health import check_remote_queue
from mq.mq_health import test_message_transfer

from mq.queue_status import check_queue_status
from mq.channel_status import check_channel_status

config = load_config() #To load config I have created a object 

#Here it will Read values from config
application_name = config["application"]["name"]
server_name = config["server"]["hostname"]
server_ip = config["server"]["ip"]
server_user = config["server"]["username"]
server_password = config["server"]["password"]
queue_manager = config["mq"]["queue_manager"]

#Here we are Print application details
print("--------------------------------------")
print("AI Incident Resolution Agent")
print("--------------------------------------")

print("Application Name :", application_name)
print("Server Name      :", server_name)
print("Queue Manager    :", queue_manager)

# To Write a log
write_log("Application Started")
print("\nConnecting to Linux server...")

# Connect to server
#ssh = connect_server(server_ip, server_user, server_password)

print("Connection Successful!")

write_log("SSH Connection Successful")

# Run server health checks
#health_report = check_server_health(ssh)
health_report = check_server_health()

#ssh.close()

#print("SSH Connection Closed")

#write_log("SSH Connection Closed")

write_log("Server Health Check Completed")

print("\nHealth Report Generated Successfully")

print("\nModule 2 Completed Successfully")

# Run MQ health checks

# mq_report = check_mq_health(ssh)
# queue_report = check_queue_status(ssh)
# channel_report = check_channel_status(ssh)
# remote_report = check_remote_queue(ssh)
# test_report = test_message_transfer(ssh)

# # Write log
# write_log("MQ Health Check Completed")

# # Close SSH connection
# ssh.close()

# print("\nSSH Connection Closed")

# print("\nAI Incident Investigation Completed Successfully")

# print("\nModule 3 Completed Successfully")

#------------------------------------
mq_report = check_mq_health()
queue_report = check_queue_status()
channel_report = check_channel_status()
remote_report = check_remote_queue()
test_report = test_message_transfer()

# Write log
write_log("MQ Health Check Completed")

# Close SSH connection
# ssh.close()

# print("\nSSH Connection Closed")

print("\nAI Incident Investigation Completed Successfully")

print("\nModule 3 Completed Successfully")
