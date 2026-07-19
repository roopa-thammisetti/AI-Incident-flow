import logging

logging.basicConfig(
    filename="logs/incident_agent.log",
    level=logging.INFO
)

def write_log(message):

    logging.info(message)

#if we write "application checks are good" at message it will create a log folder 
#under logs/incident_agent.log
