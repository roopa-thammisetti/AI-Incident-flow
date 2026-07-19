# from utils.ssh_connection import run_command

# def check_mq_health(ssh):

#     print("\n========== IBM MQ HEALTH CHECK ==========")
#     qm_command = "dspmq"
#     listener_command = 'echo "DISPLAY LSSTATUS(*)" | runmqsc QM1'
#     queue_manager_output = run_command(ssh, qm_command) #executing commands
#     listener_output = run_command(ssh, listener_command)
#     print("\nQueue Manager Status:")
#     print(queue_manager_output)

#     print("\nListener Status:")
#     print(listener_output)

#     print("=========================================")
#     mq_report = {
#         "Queue Manager": queue_manager_output,
#         "Listener": listener_output
#     } #storing results

#     return mq_report

# # To check remote queue properties
# def check_remote_queue(ssh):
#     print("\n========== REMOTE QUEUE CHECK ==========")
#     remote_command = 'echo "DISPLAY QREMOTE(*)" | runmqsc QM1'
#     remote_output = run_command(ssh, remote_command)
#     print(remote_output)
#     print("========================================")
#     return remote_output


# # To send internal test message
# def test_message_transfer(ssh):
#     print("\n========== INTERNAL MESSAGE TEST ==========")
#     test_queue = "PPTM.REQUEST.IN" # Queue variable
#     test_message = "TEST_MESSAGE_001" # Message variable
#     put_command = f'echo "{test_message}" | /opt/mqm/samp/bin/amqsputc {test_queue} QM1' # PUT command
#     put_output = run_command(ssh, put_command)
#     print("\nPUT Result:")
#     print(put_output)

#     # GET command
#     get_command = f'/opt/mqm/samp/bin/amqsgetc {test_queue} QM1'
#     get_output = run_command(ssh, get_command)
#     print("\nGET Result:")
#     print(get_output)
#     print("===========================================")

#     test_report = {
#         "Queue": test_queue,
#         "Message": test_message,
#         "PUT": put_output,
#         "GET": get_output
#     }  # Store results

#     return test_report
#------------------------

#proof of concept:
# Proof of Concept - IBM MQ Health Module

# Check Queue Manager and Listener
def check_mq_health():

    print("\n========== IBM MQ HEALTH CHECK ==========")
    qm_command = "dspmq"
    listener_command = 'echo "DISPLAY LSSTATUS(*)" | runmqsc QM1'
    print("\nExecuting Command:")
    print(qm_command)
    queue_manager_output = """
QMNAME(QM1) STATUS(Running)
"""
    print("\nQueue Manager Status:")
    print(queue_manager_output)

    print("\nExecuting Command:")
    print(listener_command)

    listener_output = """
LISTENER(LISTENER.TCP) STATUS(RUNNING)
"""
    print("\nListener Status:")
    print(listener_output)

    print("=========================================")

    mq_report = {
        "Queue Manager": queue_manager_output,
        "Listener": listener_output
    } #storing values

    return mq_report


# Check remote queue properties
def check_remote_queue():
    print("\n========== REMOTE QUEUE CHECK ==========")
    remote_command = 'echo "DISPLAY QREMOTE(*)" | runmqsc QM1'
    print("\nExecuting Command:")
    print(remote_command)
    remote_output = """
QUEUE(PPTM.REMOTE)
RNAME(PPTM.REQUEST.IN)
RQMNAME(DRQM1)
"""

    print("\nRemote Queue Output:")
    print(remote_output)

    print("========================================")

    return remote_output


# To send internal test message
def test_message_transfer():
    print("\n========== INTERNAL MESSAGE TEST ==========")
    test_queue = "PPTM.REQUEST.IN"
    test_message = "TEST_MESSAGE_001"
    put_command = f'echo "{test_message}" | /opt/mqm/samp/bin/amqsputc {test_queue} QM1'
    get_command = f'/opt/mqm/samp/bin/amqsgetc {test_queue} QM1'

    print("\nExecuting PUT Command:")
    print(put_command)

    put_output = """
Sample put start
target queue is PPTM.REQUEST.IN
Sample put end
"""

    print("\nPUT Result:")
    print(put_output)

    print("\nExecuting GET Command:")
    print(get_command)

    get_output = """
message <HELLO ROOPA>
"""
    print("\nGET Result:")
    print(get_output)

    print("===========================================")
    test_report = {
        "Queue": test_queue,
        "Message": test_message,
        "PUT": put_output,
        "GET": get_output
    }

    return test_report