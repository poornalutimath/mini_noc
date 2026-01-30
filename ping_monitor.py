import subprocess
import logging

# Setup logging
logging.basicConfig(filename="monitor.log", level=logging.INFO, format='%(asctime)s - %(message)s')

hosts = ["127.0.0.1", "8.8.8.8"]  # hosts to monitor

def ping_host(host):
    """Ping a host and return True if alive, False otherwise"""
    try:
        result = subprocess.run(["ping", "-c", "1", host], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if result.returncode == 0:
            print(f"{host} is UP ✅")
            logging.info(f"{host} is UP")
            return True
        else:
            print(f"{host} is DOWN ❌")
            logging.warning(f"{host} is DOWN")
            create_ticket(host)
            return False
    except Exception as e:
        print(f"Error pinging {host}: {e}")
        logging.error(f"Error pinging {host}: {e}")
        return False

def create_ticket(host):
    """Simulate ticket creation"""
    ticket_message = f"Ticket Created: {host} is DOWN!"
    print(ticket_message)
    logging.info(ticket_message)

# Ping all hosts
for host in hosts:
    ping_host(host)

