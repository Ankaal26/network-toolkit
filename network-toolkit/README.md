# Windows Network Toolkit

A comprehensive cross-platform network tools suite for network diagnostics and analytics.

## 📋 Features

- **Ping Sweep**: Scans an IP address range to identify active hosts
- **Port Scanner**: Checks multiple ports on a host to detect active services
- **Single Port Check**: Verifies the status of a specific port
- **DNS Lookup**: Resolves domain names to IP addresses and vice versa
- **Traceroute**: Shows the route that packets take to a destination host

## 🔧 Requirements

- Python 3.6 or higher
- Terminal/PowerShell access
- Appropriate network permissions (some scans may require administrative privileges)

### Supported Operating Systems
- **Windows** (NT)
- **Linux/Mac** (Unix-based systems)

## 📦 Installation

1. Clone or download the project:
```bash
git clone https://github.com/akardoussan/windows-network-toolkit.git
cd windows-network-toolkit
```

2. Run the script:
```bash
python toolkit.py
```

## 🚀 Usage

Once executed, an interactive menu will be displayed with the available options:

```
=== Cross-Platform Network Toolkit ===
1. Ping sweep (scan IP range)
2. Port scanner
3. Check single port
4. DNS lookup
5. Traceroute
6. Exit
```

### Usage Examples

#### 1. Ping Sweep
Scans a range of IP addresses:
- **Base IP**: `192.168.1` (specify the first three octets)
- **Start**: `1` (starting host)
- **End**: `254` (ending host)
- **Result**: Lists active and inactive hosts, option to save to file

```
Enter base IP: 192.168.1
Start host number: 1
End host number: 50
```

#### 2. Port Scanner
Scans multiple ports on a host:
- **Host**: `example.com` or `192.168.1.1`
- **Ports**: `21,22,80,443,3389,8080` (format: single port or range `20-25`)
- **Result**: Shows open and closed ports

```
Enter target host: 192.168.1.1
Enter ports: 80,443,3389,8000-8010
```

#### 3. Single Port Check
Verifies if a specific port is open:
```
Enter target host: example.com
Enter port number: 80
```

#### 4. DNS Lookup
Resolves domain names or reverse IP addresses:
```
Enter domain or IP: google.com
```

#### 5. Traceroute
Shows the route to a destination host:
```
Enter target host: google.com
```

## 📊 Advanced Features

### Supported Port Formats
- Single port: `80`
- Multiple ports: `80,443,8080`
- Port range: `20-25`
- Combined: `21,22,80-85,443`

### Save Results
The ping sweep and port scanner scans offer the option to save results to text files (.txt) with timestamps for easy tracking.

## ⚠️ Security Considerations

- **Legal Use**: Use this tool only on networks you control or have explicit permission to scan
- **Privacy**: Respect the privacy of other network users
- **Firewalls**: Some scans may not work if restrictive firewalls are in place
- **Permissions**: Some systems require administrator privileges to run scans

## 📝 Project Structure

```
windows-network-toolkit/
├── toolkit.py          # Main script with all functions
└── README.md          # This documentation
```

## 🐛 Troubleshooting

| Problem | Solution |
|---------|----------|
| "Host not found" | Verify network connectivity |
| Slow scanning | Reduce the IP range or number of ports |
| Access denied | Run as administrator if required |
| Hostname not resolved | Check your DNS configuration |

## 📄 License

This project is provided as-is for educational and network diagnostic purposes.

## 👨‍💻 Author

akardoussan

## 💬 Feedback and Improvements

Suggestions and bug reports are welcome!

---

**Last updated**: February 2026
