# System Administration and Maintenance

The active course contains 18 Ubuntu/Debian-focused lessons. Use apt for package management, systemctl for services and UFW for the main firewall workflow. Ubuntu is the reference guest; package availability and defaults must be checked before teaching.

[Master command list](COMMANDS.md) · [Source mapping](MAPPING.md) · [Change log and VM test register](CHANGELOG.md)

[TEST IN VM BEFORE CLASS] No Linux VM, physical-device, network or printer lab was executed while authoring these files. Every lesson separates expected behavior from measured results.

| Lesson | Topic | In a nutshell |
| --- | --- | --- |
| 01 | [System Administration and Computer Networks](01_networks.md) | A shared classroom server cannot be reached. First identify which device and network are involved before changing settings. |
| 02 | [Linux Architecture and Operating-System Concepts](02_linux_theory.md) | A support request says only “Linux.” Identify the distribution, release and role before choosing instructions. |
| 03 | [Ubuntu Setup and Essential Terminal Commands](03_setup_and_terminal.md) | A student needs a repeatable Linux practice environment without replacing the Windows installation. |
| 04 | [Separate Data Storage and Safe Virtual-Disk Practice](04_storage_and_mounts.md) | A server needs an OS reinstall while its separately mounted data should remain intact. |
| 05 | [Virtual Filesystems, Devices and Mount Evidence](05_vfs_and_devices.md) | Save a simple HTML file on a mounted drive, read it back and identify the filesystem that holds it. |
| 06 | [Processes and Log Analysis](06_processes_and_logs.md) | A machine feels slow. Identify the active process and relevant messages before restarting anything. |
| 07 | [Startup, Configuration and System Information](07_startup_and_configuration.md) | A service works after manual startup but not after a reboot. Compare current state with enablement and inspect its journal. |
| 08 | [Packages and Service Management](08_packages_and_services.md) | A web service is installed but unreachable. Check installation, process state and its listening socket separately. |
| 09 | [Accounts, Groups and File Permissions](09_accounts_and_permissions.md) | Two collaborators need to edit a shared folder while an unrelated account must receive Permission denied. |
| 10 | [Print Queues with CUPS and a PDF Destination](10_printing_with_pdf.md) | Three users submit jobs. Pause the destination so the queue can be observed without needing physical paper. |
| 11 | [Verified Backups and Scheduled Maintenance](11_backup_and_scheduling.md) | A saved directory was damaged. Restore a known backup and prove the restored content matches before relying on automation. |
| 12 | [IP Configuration and Network Troubleshooting](12_ip_troubleshooting.md) | A browser reports that a name cannot be reached. Identify whether the cause is local addressing, routing, DNS or the service. |
| 13 | [SSH and Remote Administration](13_ssh_remote_admin.md) | An administrator must maintain the VM from another PC and prove which account performed the login. |
| 14 | [Server Roles and Firewall Rules](14_firewall_roles.md) | A server should expose only its two intended services while remaining remotely maintainable. |
| 15 | [DNS Fundamentals and Client Resolution](15_dns_and_resolvers.md) | One client resolves a name differently. Compare local overrides, resolver configuration, cache behavior and direct server answers. |
| 16 | [Web Server and Shared Page Access](16_web_server_and_files.md) | Two members publish separate pages through a shared Ubuntu server and verify each other’s pages from another PC. |
| 17 | [SSH and HTTP Traffic Diagnosis](17_traffic_diagnosis.md) | An SSH timeout and a missing web page can have different causes. Use the packet and log timeline to narrow the explanation. |
| 18 | [Configured Server Project and Maintenance Plan](18_server_project.md) | Another administrator receives the VM and plan, repeats the SSH/page workflow and can restore a damaged sample page. |

Original files are preserved in archive/. Archived numbering and outdated terminology do not describe the active course. Use VirtualBox for disk, printing and server-project work; WSL supplies a separate terminal/client practice route.
