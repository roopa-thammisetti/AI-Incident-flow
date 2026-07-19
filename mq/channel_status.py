# from utils.ssh_connection import run_command
# #To check channel status
# def check_channel_status(ssh):
#     print("\n========== CHANNEL STATUS CHECK ==========")
#     channel_command = 'echo "DISPLAY CHSTATUS(*)" | runmqsc QM1'
#     channel_output = run_command(ssh, channel_command) #executing the command

#     print(channel_output)

#     print("==========================================")

#     return channel_output

#=====================

# Proof of Concept

# To check channel status
def check_channel_status():
    print("\n========== CHANNEL STATUS CHECK ==========")
    channel_command = 'echo "DISPLAY CHSTATUS(*)" | runmqsc QM1'

    print("Executing Command:")
    print(channel_command)
    channel_output = """
CHANNEL(PPTM.SENDER)    STATUS(RUNNING)
CHANNEL(PPTM.RECEIVER)  STATUS(RUNNING)
CHANNEL(PPTM.SVRCONN)   STATUS(RUNNING)
"""
    print("\nCommand Output:")
    print(channel_output)
    print("==========================================")
    return channel_output