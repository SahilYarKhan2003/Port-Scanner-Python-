# Import socket module for network communication
import socket

# Import datetime module to record scan start and end time
from datetime import datetime

# Display project title
print("=" * 50)
print("ADVANCED PORT SCANNER")
print("=" * 50)

# Take target domain name or IP address from user
target = input("Enter Target IP Address or Domain: ")

try:
    # Convert domain name into IP address
    target_ip = socket.gethostbyname(target)

    # Display target information
    print(f"\nTarget: {target}")
    print(f"IP Address: {target_ip}")

    # Get starting and ending port numbers from user
    start_port = int(input("Enter Starting Port: "))
    end_port = int(input("Enter Ending Port: "))

    # Record scan start time
    start_time = datetime.now()

    # Create report file to store scan results
    report = open("scan_report.txt", "w")

    # Write target information into report file
    report.write("PORT SCAN REPORT\n")
    report.write(f"Target: {target}\n")
    report.write(f"IP Address: {target_ip}\n\n")

    # Scan all ports within the specified range
    for port in range(start_port, end_port + 1):

        # Create TCP socket
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        # Set connection timeout to 1 second
        socket.setdefaulttimeout(1)

        # Attempt connection to the current port
        result = sock.connect_ex((target_ip, port))

        # If result is 0, the port is open
        if result == 0:

            try:
                # Get service name associated with the port
                service = socket.getservbyport(port)
            except:
                # If service is unknown
                service = "Unknown"

            # Format output message
            output = f"Port {port} OPEN ({service})"

            # Display output on screen
            print(output)

            # Save result to report file
            report.write(output + "\n")

        # Close socket connection
        sock.close()

    # Record scan completion time
    end_time = datetime.now()

    # Display scan summary
    print("\nScan Completed")
    print("Start Time:", start_time)
    print("End Time:", end_time)

    # Close report file
    report.close()

except:
    # Handle invalid hostname or connection errors
    print("Invalid Target")