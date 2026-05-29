import logging

# Configures the logger for the app
logging.basicConfig(
    filename='app.log',
    filemode='a', # Adds the last
    level=logging.DEBUG, # Registers from the debug level
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)