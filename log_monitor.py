import logging

# Setup logging for NOC
logging.basicConfig(filename="monitor.log", level=logging.INFO, format='%(asctime)s - %(message)s')

log_file = "system.log"

def create_ticket(issue):
    ticket_message = f"Ticket Created: {issue}"
    print(ticket_message)
    logging.info(ticket_message)

def monitor_logs():
    try:
        with open(log_file, "r") as f:
            lines = f.readlines()
        for line in lines[-10:]:  # check last 10 lines
            if "ERROR" in line or "WARNING" in line:
                create_ticket(line.strip())
    except FileNotFoundError:
        print(f"{log_file} not found")
        logging.warning(f"{log_file} not found")

if __name__ == "__main__":
    monitor_logs()
