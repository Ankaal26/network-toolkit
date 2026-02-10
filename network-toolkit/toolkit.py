import subprocess
import socket
from datetime import datetime
import os
import sys


def show_menu():
    print("\n=== Cross-Platform Network Toolkit ===")
    print("1. Ping sweep (scan IP range)")
    print("2. Port scanner")
    print("3. Check single port")
    print("4. DNS lookup")
    print("5. Traceroute")
    print("6. Exit")


# -------------------------
# OPTION 1 - PING SWEEP
# -------------------------
def ping_sweep():
    print("\n--- Ping Sweep ---")

    base_ip = input("Enter base IP (example: 192.168.0): ").strip()
    start = input("Start host number (default 1): ").strip()
    end = input("End host number (default 254): ").strip()

    start = int(start) if start else 1
    end = int(end) if end else 254

    ping_cmd = ["ping", "-c", "1", "-W", "1"]
    if os.name == "nt":
        ping_cmd = ["ping", "-n", "1", "-w", "500"]

    active = []
    inactive = []

    print("\nScanning...\n")

    for i in range(start, end + 1):
        ip = f"{base_ip}.{i}"
        result = subprocess.run(
            ping_cmd + [ip],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )

        if result.returncode == 0:
            print(f"[+] {ip} ACTIVE")
            active.append(ip)
        else:
            print(f"[-] {ip} INACTIVE")
            inactive.append(ip)

    print("\n--- Summary ---")
    print(f"Total scanned : {len(active) + len(inactive)}")
    print(f"Active hosts  : {len(active)}")
    print(f"Inactive hosts: {len(inactive)}")

    save = input("\nSave results to TXT file? (y/N): ").lower()
    if save == "y":
        filename = f"ping_sweep_{base_ip.replace('.', '_')}.txt"
        with open(filename, "w") as f:
            f.write("Ping Sweep Results\n")
            f.write(f"Base IP: {base_ip}\n")
            f.write(f"Range: {start}-{end}\n\n")

            f.write("ACTIVE HOSTS:\n")
            for ip in active:
                f.write(ip + "\n")

            f.write("\nINACTIVE HOSTS:\n")
            for ip in inactive:
                f.write(ip + "\n")

        print(f"\nResults saved to {filename}")


# -------------------------
# OPTION 2 - PORT SCANNER
# -------------------------
def parse_ports(port_input):
    ports = set()

    for part in port_input.split(","):
        part = part.strip()
        if "-" in part:
            a, b = part.split("-")
            ports.update(range(int(a), int(b) + 1))
        else:
            ports.add(int(part))

    return sorted(ports)


def port_scanner():
    print("\n--- Port Scanner ---")

    host = input("Enter target host (default localhost): ").strip()
    ports_input = input("Enter ports (default 21,22,80,443,3389,8080): ").strip()

    host = host if host else "localhost"
    ports_input = ports_input if ports_input else "21,22,80,443,3389,8080"

    ports = parse_ports(ports_input)

    open_ports = []
    closed_ports = []

    print(f"\nScanning {host}...\n")

    for port in ports:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)

        try:
            result = sock.connect_ex((host, port))
        finally:
            sock.close()

        if result == 0:
            print(f"[+] Port {port} OPEN")
            open_ports.append(port)
        else:
            print(f"[-] Port {port} CLOSED")
            closed_ports.append(port)

    print("\n--- Summary ---")
    print(f"Total scanned: {len(ports)}")
    print(f"Open ports   : {len(open_ports)}")
    print(f"Closed ports : {len(closed_ports)}")

    save = input("\nSave results to TXT file? (y/N): ").lower()
    if save == "y":
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"port_scan_{host}_{ts}.txt"

        with open(filename, "w") as f:
            f.write("Port Scan Results\n")
            f.write(f"Target: {host}\n")
            f.write(f"Ports: {ports_input}\n\n")

            f.write("OPEN PORTS:\n")
            for p in open_ports:
                f.write(str(p) + "\n")

            f.write("\nCLOSED PORTS:\n")
            for p in closed_ports:
                f.write(str(p) + "\n")

        print(f"\nResults saved to {filename}")


# -------------------------
# OPTION 3 - SINGLE PORT CHECK
# -------------------------
def check_single_port():
    print("\n--- Single Port Check ---")

    host = input("Enter target host: ").strip()
    port = int(input("Enter port number: ").strip())

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)

    try:
        result = sock.connect_ex((host, port))
    finally:
        sock.close()

    if result == 0:
        print(f"\n[+] {host}:{port} is OPEN")
    else:
        print(f"\n[-] {host}:{port} is CLOSED")


# -------------------------
# OPTION 4 - DNS LOOKUP
# -------------------------
def dns_lookup():
    print("\n--- DNS Lookup ---")
    target = input("Enter domain or IP: ").strip()

    try:
        ip = socket.gethostbyname(target)
        print(f"\nIP Address: {ip}")

        try:
            hostname = socket.gethostbyaddr(ip)[0]
            print(f"Hostname : {hostname}")
        except:
            pass

    except socket.gaierror:
        print("\nUnable to resolve target")


# -------------------------
# OPTION 5 - TRACEROUTE
# -------------------------
def traceroute():
    print("\n--- Traceroute ---")
    target = input("Enter target host: ").strip()

    if os.name == "nt":
        cmd = ["tracert", target]
    else:
        cmd = ["traceroute", target]

    subprocess.run(cmd)


# -------------------------
# MAIN LOOP
# -------------------------
def main():
    while True:
        show_menu()
        choice = input("\nSelect an option (1-6): ").strip()

        if choice == "1":
            ping_sweep()
        elif choice == "2":
            port_scanner()
        elif choice == "3":
            check_single_port()
        elif choice == "4":
            dns_lookup()
        elif choice == "5":
            traceroute()
        elif choice == "6":
            print("\nBye 👋")
            sys.exit()
        else:
            print("\nInvalid option")


if __name__ == "__main__":
    main()
