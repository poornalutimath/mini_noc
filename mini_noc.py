import subprocess
import logging
import time

# ----- Setup logging -----
logging.basicConfig(filename="monitor.log", level=logging.INFO, format='%(asctime)s - %(message)s')

# ----- Hosts to monitor -----
hosts = ["127.0.0.1", "8.8.8.8"]  # you can add more

# ----- Log file to monitor -----
log_file = "system.log"

# ----- Keep track of alerts to avoid duplicates -----
alerted_issues = set()

# ----- Helper functions -----
def create_ticket(issue):
    """Simulate ticket creation"""
    ticket_message = f"Ticket Created: {issue}"
    print(ticket_message)
    logging.info(ticket_message)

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
            if f"{host} is DOWN" not in alerted_issues:
                create_ticket(f"{host} is DOWN")
                alerted_issues.add(f"{host} is DOWN")
            return False
    except Exception as e:
        print(f"Error pinging {host}: {e}")
        logging.error(f"Error pinging {host}: {e}")
        return False

def monitor_logs():
    """Check the last few lines of system.log for ERROR or WARNING"""
    try:
        with open(log_file, "r") as f:
            lines = f.readlines()
        for line in lines[-10:]:
            issue = line.strip()
            if ("ERROR" in issue or "WARNING" in issue) and issue not in alerted_issues:
                create_ticket(issue)
                alerted_issues.add(issue)
    except FileNotFoundError:
        print(f"{log_file} not found")
        logging.warning(f"{log_file} not found")

# ----- Main monitoring loop -----
if __name__ == "__main__":
    print("Starting Mini NOC Monitoring... Press Ctrl+C to stop")
    while True:
        # 1️⃣ Ping hosts
        for host in hosts:
            ping_host(host)
        
        # 2️⃣ Monitor logs
        monitor_logs()
        
        # Wait 10 seconds before next check
        time.sleep(10)

