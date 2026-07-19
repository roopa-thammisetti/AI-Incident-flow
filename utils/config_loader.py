import yaml      #Imports the YAML library.

def load_config():  #I have created a fuction

    file = open("config/config.yaml", "r") #open the file in read mode

    config = yaml.safe_load(file) #It will read the yaml file and create a python directory

    file.close()  #closes the file

    return config  #Returns the dictionary.