# Lab Setup

A personal Kali Linux setup and cybersecurity learning repository. It contains workstation setup notes, cyber-themed desktop assets, Python practice work, small recon utilities, homework assignments, and controlled web security labs.

> **Legal and ethical use:** Use these tools and labs only on systems you own or have explicit permission to test. Follow applicable laws and organizational rules.

## Repository overview

```text
.
├── Kali Setup.txt                 # Kali workstation setup checklist and commands
├── LICENSE                        # MIT License
├── README.md
├── SECURITY.md                    # Security and vulnerability reporting guidance
├── assignments/python/            # Python homework exercises
├── html/                          # HTML practice files
├── projects/                      # Recon and experiment projects
├── python/                        # Python practice scripts and utilities
├── tools/                         # Small cybersecurity and network tools
│   ├── ip-check/                  # Domain-to-IP lookup utility
│   ├── recon-x/                   # Interactive recon tool
│   └── sourcepull/                # Source download utility placeholder
└── web-test/auth-session-lab/     # Local authentication and session security lab
```

## What is included

### Kali Linux setup

[`Kali Setup.txt`](Kali%20Setup.txt) contains notes and commands for setting up a Kali Linux workstation, including desktop customization and installing tools such as Chrome, Visual Studio Code, VirtualBox, zram-related utilities, and Free Download Manager.

Review commands before running them and adapt them to the current Kali Linux release and your system configuration.

### Python practice and assignments

The [`python/`](python/) directory contains small Python scripts for experimenting with modules and basic programming concepts. The [`assignments/python/`](assignments/python/) directory contains numbered homework exercises.

Examples can be run with:

```bash
python3 python/practice.py
python3 python/test.py
```

### Recon tools

The [`tools/`](tools/) directory contains beginner-friendly Python utilities:

- [`tools/ip-check/ipcheck.py`](tools/ip-check/ipcheck.py) resolves a domain name to an IP address.
- [`tools/recon-x/reconx.py`](tools/recon-x/reconx.py) provides an interactive menu for domain lookup and placeholder DNS/port-checking options.
- [`tools/sourcepull/sourcepull.py`](tools/sourcepull/sourcepull.py) is currently an empty placeholder.

Install the dependencies required by a script before running it. For example:

```bash
pip install pyfiglet termcolor
python3 tools/ip-check/ipcheck.py
python3 tools/recon-x/reconx.py
```

### Web authentication lab

[`web-test/auth-session-lab/`](web-test/auth-session-lab/) contains a local Python server and test scripts for learning about authentication and session behavior. The lab includes tests and notes related to invalid login handling, session rotation, logout, timeout, profile access, administrator access, and security headers.

Run this lab only in an isolated local environment. Inspect the server configuration, bind address, credentials, and test data before starting it:

```bash
cd web-test/auth-session-lab
python3 server.py
python3 run_all_tests.py
```

### HTML and projects

The [`html/`](html/) directory contains HTML practice content. The [`projects/`](projects/) directory contains separate experiments and project folders, including a Recon-X project area.

## Getting started

Requirements:

- Kali Linux or another Linux environment
- Python 3
- Python packages required by individual scripts

Clone the repository:

```bash
git clone https://github.com/rahibnahiyan-cyber/lab-setup.git
cd lab-setup
```

Python scripts are organized into separate folders, so run each script from the repository root or enter its directory according to its instructions.

## Responsible use

This repository is intended for learning, local practice, system setup, and authorized security testing. Do not use the scripts against third-party systems without permission. For security concerns or sensitive reports, see [`SECURITY.md`](SECURITY.md).

## License

This project is licensed under the [MIT License](LICENSE).
