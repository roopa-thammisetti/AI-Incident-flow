# from utils.ssh_connection import run_command

# # To check local queues
# def check_queue_status(ssh):

#     print("\n========== QUEUE STATUS CHECK ==========")

#     queue_command = 'echo "DISPLAY QLOCAL(*) CURDEPTH MAXDEPTH" | runmqsc QM1'
#     queue_output = run_command(ssh, queue_command)

#     # Print result

#     print(queue_output)
#     print("========================================")
#     return queue_output

#-----------------------------

#Proof of concept:

def check_queue_status():
    print("\n========== QUEUE STATUS CHECK ==========")
    queue_command = 'echo "DISPLAY QLOCAL(*) CURDEPTH MAXDEPTH" | runmqsc QM1'
    print("\nExecuting Command:")
    print(queue_command)

    queue_output = """
QUEUE(PPTM.REQUEST.IN)   CURDEPTH(5)  MAXDEPTH(5000)
QUEUE(PPTM.RESPONSE.OUT) CURDEPTH(0)  MAXDEPTH(5000)

"""
    print("\nQueue Status Output:")
    print(queue_output)
    print("========================================")
    return queue_output