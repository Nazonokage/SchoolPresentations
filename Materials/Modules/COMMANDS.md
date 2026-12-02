# Master Command List

This register combines every lesson’s Section G in lesson order. Repeated uses remain in sequence. A star marks the first introduction of a command family or supporting option. Do not type the star. The **Core** column identifies the 50 selected command families; apt subcommands and systemctl actions count under their family rather than being counted repeatedly. Supporting references remain available without inflating that target.

The course reaches 15 core families by Lesson 05, 32 by Lesson 11, and all 50 by Lesson 17. The approximate middle target is slightly exceeded to keep the required backup and scheduling workflow intact. This is a learning sequence, not a calendar schedule. Sign-off and date cells are intentionally blank.

[TEST IN VM BEFORE CLASS] Every operational command/example is untested on the classroom image. A teacher sign-off records a real demonstration, not a claim made by this document.

## 01. System Administration and Computer Networks

**Topic guide:** A shared classroom server cannot be reached. First identify which device and network are involved before changing settings.

| Step | Command | What it does | Example | Core | Recited / Teacher sign-off | Date |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `ip a *` | Show interface addresses | `ip a` | Yes | [ ] | |
| 2 | `ping -c 4 GATEWAY_IP *` | Request four ICMP replies | `ping -c 4 GATEWAY_IP` | Yes | [ ] | |

When you'd use this: A shared classroom server cannot be reached. First identify which device and network are involved before changing settings.

## 02. Linux Architecture and Operating-System Concepts

**Topic guide:** A support request says only “Linux.” Identify the distribution, release and role before choosing instructions.

| Step | Command | What it does | Example | Core | Recited / Teacher sign-off | Date |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `uname -a *` | Read kernel/system identification | `uname -a` | Yes | [ ] | |
| 2 | `cat /etc/os-release *` | Read distribution metadata | `cat /etc/os-release` | Yes | [ ] | |
| 3 | `whoami *` | Identify the effective account | `whoami` | Yes | [ ] | |

When you'd use this: A support request says only “Linux.” Identify the distribution, release and role before choosing instructions.

## 03. Ubuntu Setup and Essential Terminal Commands

**Topic guide:** A student needs a repeatable Linux practice environment without replacing the Windows installation.

| Step | Command | What it does | Example | Core | Recited / Teacher sign-off | Date |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `wsl --install -d Ubuntu *` | Install WSL Ubuntu from Windows | `wsl --install -d Ubuntu` | Supporting | [ ] | |
| 2 | `wsl --list --verbose` | Inspect WSL distributions | `wsl --list --verbose` | Supporting | [ ] | |
| 3 | `pwd *` | Locate the current directory | `pwd` | Yes | [ ] | |
| 4 | `ls -l *` | Inspect names and metadata | `ls -l` | Yes | [ ] | |
| 5 | `mkdir -p "$HOME/sam-lab/lesson03" *` | Create the practice path | `mkdir -p "$HOME/sam-lab/lesson03"` | Yes | [ ] | |
| 6 | `cd "$HOME/sam-lab/lesson03" *` | Enter the practice directory | `cd "$HOME/sam-lab/lesson03"` | Yes | [ ] | |
| 7 | `touch notes.txt *` | Create an empty practice file | `touch notes.txt` | Supporting | [ ] | |
| 8 | `echo 'note' > notes.txt *` | Write a short text value; > replaces file contents | `echo 'note' > notes.txt` | Supporting | [ ] | |
| 9 | `cat notes.txt` | Read the saved note | `cat notes.txt` | Yes | [ ] | |
| 10 | `cp notes.txt copy.txt *` | Copy the note | `cp notes.txt copy.txt` | Yes | [ ] | |
| 11 | `mv copy.txt renamed.txt *` | Rename a practice file | `mv copy.txt renamed.txt` | Supporting | [ ] | |
| 12 | `less notes.txt *` | Read a file page by page; q exits | `less notes.txt` | Supporting | [ ] | |
| 13 | `head -n 1 notes.txt *` | Read the beginning | `head -n 1 notes.txt` | Supporting | [ ] | |
| 14 | `tail -n 1 notes.txt *` | Read the end | `tail -n 1 notes.txt` | Supporting | [ ] | |
| 15 | `grep 'note' notes.txt *` | Find matching lines | `grep 'note' notes.txt` | Supporting | [ ] | |
| 16 | `find . -name 'notes.txt' *` | Locate files under a bounded path | `find . -name 'notes.txt'` | Supporting | [ ] | |
| 17 | `which nano *` | Locate an executable on PATH | `which nano` | Supporting | [ ] | |
| 18 | `nano notes.txt *` | Edit a practice file | `nano notes.txt` | Supporting | [ ] | |
| 19 | `man ls *` | Open the local manual | `man ls` | Supporting | [ ] | |
| 20 | `ls --help *` | Ask a command for usage; --help is an option | `ls --help` | Supporting | [ ] | |
| 21 | `history *` | Inspect shell command history | `history` | Supporting | [ ] | |
| 22 | `clear *` | Clear the terminal display | `clear` | Supporting | [ ] | |
| 23 | `rm renamed.txt *` | Remove only the inspected disposable file | `rm renamed.txt` | Supporting | [ ] | |
| 24 | `sudo -l *` | Inspect permitted elevated actions | `sudo -l` | Yes | [ ] | |
| 25 | `sudo apt update *` | Refresh package metadata | `sudo apt update` | Yes | [ ] | |
| 26 | `sudo apt install tree` | Install a named package | `sudo apt install tree` | Yes | [ ] | |
| 27 | `lsb_release -a *` | Record distribution evidence | `lsb_release -a` | Supporting | [ ] | |
| 28 | `whoami` | Record the Linux account used for the evidence | `whoami` | Yes | [ ] | |
| 29 | `lsblk *` | Record the environment's actual disk inventory | `lsblk` | Yes | [ ] | |
| 30 | `ip a` | Record its interface addresses | `ip a` | Yes | [ ] | |

When you'd use this: A student needs a repeatable Linux practice environment without replacing the Windows installation.

## 04. Separate Data Storage and Safe Virtual-Disk Practice

**Topic guide:** A server needs an OS reinstall while its separately mounted data should remain intact.

| Step | Command | What it does | Example | Core | Recited / Teacher sign-off | Date |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `lsblk -f` | Identify disks and existing filesystems | `lsblk -f` | Yes | [ ] | |
| 2 | `sudo fdisk "$DISK" *` | Interactively partition only the verified empty virtual disk | `sudo fdisk "$DISK"` | Supporting | [ ] | |
| 3 | `sudo mkfs.ext4 "$PART" *` | Create ext4 on the verified new partition; destructive | `sudo mkfs.ext4 "$PART"` | Supporting | [ ] | |
| 4 | `sudo mkdir -p /mnt/sam-data` | Create a mount point | `sudo mkdir -p /mnt/sam-data` | Yes | [ ] | |
| 5 | `sudo mount "$PART" /mnt/sam-data *` | Attach the new filesystem | `sudo mount "$PART" /mnt/sam-data` | Yes | [ ] | |
| 6 | `sudo blkid "$PART" *` | Read its UUID | `sudo blkid "$PART"` | Supporting | [ ] | |
| 7 | `sudo cp /etc/fstab /etc/fstab.sam-before` | Save the existing mount configuration | `sudo cp /etc/fstab /etc/fstab.sam-before` | Yes | [ ] | |
| 8 | `sudo nano /etc/fstab` | Edit the reviewed UUID mount entry | `sudo nano /etc/fstab` | Supporting | [ ] | |
| 9 | `sudo mount -a` | Attempt configured mounts; inspect errors | `sudo mount -a` | Yes | [ ] | |
| 10 | `lsblk -f` | Verify the resulting layout | `lsblk -f` | Yes | [ ] | |
| 11 | `sudo umount /mnt/sam-data *` | Detach the lab filesystem before a remount test | `sudo umount /mnt/sam-data` | Supporting | [ ] | |

When you'd use this: A server needs an OS reinstall while its separately mounted data should remain intact.

## 05. Virtual Filesystems, Devices and Mount Evidence

**Topic guide:** Save a simple HTML file on a mounted drive, read it back and identify the filesystem that holds it.

| Step | Command | What it does | Example | Core | Recited / Teacher sign-off | Date |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `mount` | Inspect existing mounts before choosing a route | `mount` | Yes | [ ] | |
| 2 | `sudo mount -t drvfs E: /mnt/e` | WSL route only: mount a confirmed Windows drive if not already mounted | `sudo mount -t drvfs E: /mnt/e` | Yes | [ ] | |
| 3 | `mountpoint "$MOUNT_POINT" *` | Confirm the chosen mount root before writing | `mountpoint "$MOUNT_POINT"` | Supporting | [ ] | |
| 4 | `mkdir "$LAB_DIR"` | Create a fresh student folder on the confirmed writable drive | `mkdir "$LAB_DIR"` | Yes | [ ] | |
| 5 | `nano "$LAB_DIR/index.html"` | Create and save the small HTML file | `nano "$LAB_DIR/index.html"` | Supporting | [ ] | |
| 6 | `cat "$LAB_DIR/index.html"` | Read back the saved file | `cat "$LAB_DIR/index.html"` | Yes | [ ] | |
| 7 | `findmnt -T "$LAB_DIR/index.html" *` | Identify the filesystem actually serving this file | `findmnt -T "$LAB_DIR/index.html"` | Supporting | [ ] | |
| 8 | `df -hT "$LAB_DIR/index.html" *` | Check its filesystem type and space | `df -hT "$LAB_DIR/index.html"` | Yes | [ ] | |
| 9 | `ls -li "$LAB_DIR/index.html"` | Inspect the saved file and inode number | `ls -li "$LAB_DIR/index.html"` | Yes | [ ] | |
| 10 | `ls /proc` | Inspect the process/kernel information interface | `ls /proc` | Yes | [ ] | |
| 11 | `cat /proc/version` | Read kernel information | `cat /proc/version` | Yes | [ ] | |
| 12 | `ls /sys` | Inspect device/kernel interfaces | `ls /sys` | Yes | [ ] | |

When you'd use this: Save a simple HTML file on a mounted drive, read it back and identify the filesystem that holds it.

## 06. Processes and Log Analysis

**Topic guide:** A machine feels slow. Identify the active process and relevant messages before restarting anything.

| Step | Command | What it does | Example | Core | Recited / Teacher sign-off | Date |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `ps -ef *` | Inspect process snapshots | `ps -ef` | Yes | [ ] | |
| 2 | `top *` | Watch resource usage; q exits | `top` | Yes | [ ] | |
| 3 | `sleep 300 & *` | Start a harmless owned process | `sleep 300 &` | Supporting | [ ] | |
| 4 | `kill "$LAB_PID" *` | Request termination of the verified owned PID | `kill "$LAB_PID"` | Yes | [ ] | |
| 5 | `ps -p "$LAB_PID" -o pid,comm,args` | Check the effect | `ps -p "$LAB_PID" -o pid,comm,args` | Yes | [ ] | |
| 6 | `journalctl -b -n 20 --no-pager *` | Read recent entries from the current boot | `journalctl -b -n 20 --no-pager` | Yes | [ ] | |

When you'd use this: A machine feels slow. Identify the active process and relevant messages before restarting anything.

## 07. Startup, Configuration and System Information

**Topic guide:** A service works after manual startup but not after a reboot. Compare current state with enablement and inspect its journal.

| Step | Command | What it does | Example | Core | Recited / Teacher sign-off | Date |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `ps -p 1 -o comm=` | Inspect the init/service-manager process | `ps -p 1 -o comm=` | Yes | [ ] | |
| 2 | `ip a` | Inspect current interface addresses | `ip a` | Yes | [ ] | |
| 3 | `systemctl status ssh --no-pager *` | Inspect an installed service | `systemctl status ssh --no-pager` | Yes | [ ] | |
| 4 | `journalctl -u ssh -n 20 --no-pager` | Read a service-specific journal | `journalctl -u ssh -n 20 --no-pager` | Yes | [ ] | |
| 5 | `nmcli device wifi list *` | Guide only: scan with a real supported Wi-Fi interface | `nmcli device wifi list` | Supporting | [ ] | |
| 6 | `nmcli device wifi connect "SSID" password "REPLACE_WITH_PASSWORD"` | Guide only: connect using approved credentials | `nmcli device wifi connect "SSID" password "REPLACE_WITH_PASSWORD"` | Supporting | [ ] | |
| 7 | `netsh wlan connect name="SSID" *` | Windows guide only: connect an existing profile | `netsh wlan connect name="SSID"` | Supporting | [ ] | |

When you'd use this: A service works after manual startup but not after a reboot. Compare current state with enablement and inspect its journal.

## 08. Packages and Service Management

**Topic guide:** A web service is installed but unreachable. Check installation, process state and its listening socket separately.

| Step | Command | What it does | Example | Core | Recited / Teacher sign-off | Date |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `sudo apt update` | Refresh package metadata | `sudo apt update` | Yes | [ ] | |
| 2 | `apt search '^tree$'` | Find a package | `apt search '^tree$'` | Yes | [ ] | |
| 3 | `apt show tree` | Inspect package information | `apt show tree` | Yes | [ ] | |
| 4 | `sudo apt install tree` | Install a small utility | `sudo apt install tree` | Yes | [ ] | |
| 5 | `tree --version *` | Check the installed utility | `tree --version` | Supporting | [ ] | |
| 6 | `dpkg -l tree *` | Inspect package state | `dpkg -l tree` | Yes | [ ] | |
| 7 | `sudo apt remove tree` | Remove the utility | `sudo apt remove tree` | Yes | [ ] | |
| 8 | `sudo apt upgrade` | Review and apply installed-package upgrades | `sudo apt upgrade` | Yes | [ ] | |
| 9 | `sudo apt install openssh-server nginx` | Prepare the native services | `sudo apt install openssh-server nginx` | Yes | [ ] | |
| 10 | `systemctl status ssh nginx --no-pager` | Inspect service states | `systemctl status ssh nginx --no-pager` | Yes | [ ] | |
| 11 | `systemctl status ssh.socket ssh.service --no-pager` | Inspect SSH socket activation where installed | `systemctl status ssh.socket ssh.service --no-pager` | Yes | [ ] | |
| 12 | `ss -tuln *` | Inspect listening sockets | `ss -tuln` | Yes | [ ] | |
| 13 | `sudo systemctl stop nginx` | Stop a service from the VM console | `sudo systemctl stop nginx` | Yes | [ ] | |
| 14 | `sudo systemctl start nginx` | Start it | `sudo systemctl start nginx` | Yes | [ ] | |
| 15 | `sudo systemctl restart nginx` | Restart it | `sudo systemctl restart nginx` | Yes | [ ] | |
| 16 | `sudo systemctl enable nginx` | Enable later startup | `sudo systemctl enable nginx` | Yes | [ ] | |
| 17 | `sudo systemctl disable nginx` | Disable later startup | `sudo systemctl disable nginx` | Yes | [ ] | |
| 18 | `journalctl -u nginx -n 20 --no-pager` | Investigate messages after a change | `journalctl -u nginx -n 20 --no-pager` | Yes | [ ] | |

When you'd use this: A web service is installed but unreachable. Check installation, process state and its listening socket separately.

## 09. Accounts, Groups and File Permissions

**Topic guide:** Two collaborators need to edit a shared folder while an unrelated account must receive Permission denied.

| Step | Command | What it does | Example | Core | Recited / Teacher sign-off | Date |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `whoami` | Identify the effective account | `whoami` | Yes | [ ] | |
| 2 | `id *` | Inspect groups | `id` | Yes | [ ] | |
| 3 | `ls -l` | Read ownership and access bits | `ls -l` | Yes | [ ] | |
| 4 | `getent group webteam *` | Inspect an existing group | `getent group webteam` | Supporting | [ ] | |
| 5 | `sudo groupadd webteam *` | Create the dedicated shared group | `sudo groupadd webteam` | Supporting | [ ] | |
| 6 | `sudo useradd -m -s /bin/bash labava *` | Create a dedicated lab account | `sudo useradd -m -s /bin/bash labava` | Supporting | [ ] | |
| 7 | `sudo passwd labava *` | Set its password interactively | `sudo passwd labava` | Yes | [ ] | |
| 8 | `sudo usermod -aG webteam labava *` | Append shared-group membership | `sudo usermod -aG webteam labava` | Supporting | [ ] | |
| 9 | `sudo chown root:webteam /srv/webteam *` | Set directory ownership | `sudo chown root:webteam /srv/webteam` | Yes | [ ] | |
| 10 | `sudo chmod ug+rwx,o-rwx,g+s /srv/webteam *` | Give only the group/owner shared-directory access | `sudo chmod ug+rwx,o-rwx,g+s /srv/webteam` | Yes | [ ] | |
| 11 | `sudo chmod 600 /srv/webteam/private.txt` | Make the private test file owner-only | `sudo chmod 600 /srv/webteam/private.txt` | Yes | [ ] | |
| 12 | `sudo -u labben cat /srv/webteam/private.txt` | Test denied access as another account | `sudo -u labben cat /srv/webteam/private.txt` | Yes | [ ] | |
| 13 | `umask *` | Read the creation mask | `umask` | Supporting | [ ] | |
| 14 | `sudo visudo *` | Validate edits to sudoers; instructor demo | `sudo visudo` | Supporting | [ ] | |

When you'd use this: Two collaborators need to edit a shared folder while an unrelated account must receive Permission denied.

## 10. Print Queues with CUPS and a PDF Destination

**Topic guide:** Three users submit jobs. Pause the destination so the queue can be observed without needing physical paper.

| Step | Command | What it does | Example | Core | Recited / Teacher sign-off | Date |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `sudo apt install cups cups-client cups-bsd printer-driver-cups-pdf` | Install the local PDF printing stack | `sudo apt install cups cups-client cups-bsd printer-driver-cups-pdf` | Yes | [ ] | |
| 2 | `sudo systemctl enable --now cups` | Start and enable CUPS | `sudo systemctl enable --now cups` | Yes | [ ] | |
| 3 | `lpstat -t *` | Inspect destinations and jobs | `lpstat -t` | Yes | [ ] | |
| 4 | `sudo cupsdisable PDF *` | Pause processing on the confirmed queue | `sudo cupsdisable PDF` | Supporting | [ ] | |
| 5 | `lp -d PDF "$HOME/sam-print-1.txt" *` | Submit one job to the destination | `lp -d PDF "$HOME/sam-print-1.txt"` | Yes | [ ] | |
| 6 | `lpq -P PDF *` | Inspect pending jobs for that queue | `lpq -P PDF` | Supporting | [ ] | |
| 7 | `cancel REPLACE_WITH_PENDING_JOB_ID *` | Cancel one recorded pending job | `cancel REPLACE_WITH_PENDING_JOB_ID` | Supporting | [ ] | |
| 8 | `sudo cupsenable PDF *` | Resume processing | `sudo cupsenable PDF` | Supporting | [ ] | |
| 9 | `ls -l "$HOME/PDF"` | Check the configured output location | `ls -l "$HOME/PDF"` | Yes | [ ] | |

When you'd use this: Three users submit jobs. Pause the destination so the queue can be observed without needing physical paper.

## 11. Verified Backups and Scheduled Maintenance

**Topic guide:** A saved directory was damaged. Restore a known backup and prove the restored content matches before relying on automation.

| Step | Command | What it does | Example | Core | Recited / Teacher sign-off | Date |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `tar -czf "$HOME/sam-lab/backups/sam-demo.tar.gz" -C "$HOME/sam-lab" source *` | Create an archive outside the source | `tar -czf "$HOME/sam-lab/backups/sam-demo.tar.gz" -C "$HOME/sam-lab" source` | Yes | [ ] | |
| 2 | `tar -tzf "$HOME/sam-lab/backups/sam-demo.tar.gz"` | List the archive before extraction | `tar -tzf "$HOME/sam-lab/backups/sam-demo.tar.gz"` | Yes | [ ] | |
| 3 | `tar -xzf "$HOME/sam-lab/backups/sam-demo.tar.gz" -C "$HOME/sam-lab/restore"` | Restore into a different location | `tar -xzf "$HOME/sam-lab/backups/sam-demo.tar.gz" -C "$HOME/sam-lab/restore"` | Yes | [ ] | |
| 4 | `diff -r "$HOME/sam-lab/source" "$HOME/sam-lab/restore/source" *` | Compare original and recovered contents | `diff -r "$HOME/sam-lab/source" "$HOME/sam-lab/restore/source"` | Yes | [ ] | |
| 5 | `rsync -av "$HOME/sam-lab/source/" "$HOME/sam-lab/rsync-copy/" *` | Copy the contents without deleting destination files | `rsync -av "$HOME/sam-lab/source/" "$HOME/sam-lab/rsync-copy/"` | Yes | [ ] | |
| 6 | `crontab -e *` | Edit the current user schedule | `crontab -e` | Yes | [ ] | |
| 7 | `crontab -l` | Inspect the installed user schedule | `crontab -l` | Yes | [ ] | |
| 8 | `date *` | Check current guest time and timezone | `date` | Supporting | [ ] | |
| 9 | `grep CRON /var/log/syslog` | Inspect cron records if syslog is available | `grep CRON /var/log/syslog` | Supporting | [ ] | |
| 10 | `journalctl -u cron -n 30 --no-pager` | Inspect cron’s service journal | `journalctl -u cron -n 30 --no-pager` | Yes | [ ] | |
| 11 | `find "$HOME/sam-lab/backups" -type f -name 'sam-*.tar.gz' -mtime +28 -print` | Preview bounded retention matches | `find "$HOME/sam-lab/backups" -type f -name 'sam-*.tar.gz' -mtime +28 -print` | Supporting | [ ] | |
| 12 | `at now + 2 minutes *` | Request one future job; finish input with Ctrl+D | `at now + 2 minutes` | Supporting | [ ] | |
| 13 | `atq *` | Inspect queued one-shot jobs | `atq` | Supporting | [ ] | |
| 14 | `man anacron` | Compare periodic catch-up behavior | `man anacron` | Supporting | [ ] | |
| 15 | `systemctl --user list-timers` | Inspect prepared user timers | `systemctl --user list-timers` | Yes | [ ] | |

When you'd use this: A saved directory was damaged. Restore a known backup and prove the restored content matches before relying on automation.

## 12. IP Configuration and Network Troubleshooting

**Topic guide:** A browser reports that a name cannot be reached. Identify whether the cause is local addressing, routing, DNS or the service.

| Step | Command | What it does | Example | Core | Recited / Teacher sign-off | Date |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `ip a` | Inspect interface addresses | `ip a` | Yes | [ ] | |
| 2 | `ip route` | Inspect subnet and default routes | `ip route` | Yes | [ ] | |
| 3 | `ping -c 4 GATEWAY_IP` | Test the actual next-hop path | `ping -c 4 GATEWAY_IP` | Yes | [ ] | |
| 4 | `ping -c 4 APPROVED_REMOTE_IP` | Test an approved remote IP | `ping -c 4 APPROVED_REMOTE_IP` | Yes | [ ] | |
| 5 | `resolvectl status *` | Inspect managed DNS configuration where available | `resolvectl status` | Yes | [ ] | |
| 6 | `ss -tuln` | Inspect listening addresses and ports | `ss -tuln` | Yes | [ ] | |
| 7 | `traceroute APPROVED_REMOTE_IP *` | Inspect responding route hops | `traceroute APPROVED_REMOTE_IP` | Yes | [ ] | |

When you'd use this: A browser reports that a name cannot be reached. Identify whether the cause is local addressing, routing, DNS or the service.

## 13. SSH and Remote Administration

**Topic guide:** An administrator must maintain the VM from another PC and prove which account performed the login.

| Step | Command | What it does | Example | Core | Recited / Teacher sign-off | Date |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `sudo apt install openssh-server` | Prepare the guest SSH server | `sudo apt install openssh-server` | Yes | [ ] | |
| 2 | `sudo systemctl enable --now ssh` | Start and enable SSH | `sudo systemctl enable --now ssh` | Yes | [ ] | |
| 3 | `ip a` | Read the actual guest address | `ip a` | Yes | [ ] | |
| 4 | `sudo ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub *` | Read the server host-key fingerprint | `sudo ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub` | Yes | [ ] | |
| 5 | `ssh labava@SERVER_IP *` | Open an encrypted remote session | `ssh labava@SERVER_IP` | Yes | [ ] | |
| 6 | `scp notes.txt labava@SERVER_IP:/home/labava/ *` | Copy a file over SSH | `scp notes.txt labava@SERVER_IP:/home/labava/` | Yes | [ ] | |
| 7 | `sftp labava@SERVER_IP *` | Open an interactive file-transfer session | `sftp labava@SERVER_IP` | Yes | [ ] | |
| 8 | `ssh-keygen -t ed25519` | Generate a client key pair interactively | `ssh-keygen -t ed25519` | Yes | [ ] | |
| 9 | `ssh-copy-id labava@SERVER_IP *` | Install the client public key | `ssh-copy-id labava@SERVER_IP` | Yes | [ ] | |
| 10 | `chmod 700 ~/.ssh` | Restrict the server account’s SSH directory | `chmod 700 ~/.ssh` | Yes | [ ] | |
| 11 | `chmod 600 ~/.ssh/authorized_keys` | Restrict its public-key authorization file | `chmod 600 ~/.ssh/authorized_keys` | Yes | [ ] | |

When you'd use this: An administrator must maintain the VM from another PC and prove which account performed the login.

## 14. Server Roles and Firewall Rules

**Topic guide:** A server should expose only its two intended services while remaining remotely maintainable.

| Step | Command | What it does | Example | Core | Recited / Teacher sign-off | Date |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `sudo ufw status verbose *` | Inspect the existing policy | `sudo ufw status verbose` | Yes | [ ] | |
| 2 | `sudo ufw default deny incoming` | Set the intended inbound default before enabling | `sudo ufw default deny incoming` | Yes | [ ] | |
| 3 | `sudo ufw allow 22/tcp` | Permit SSH before activation | `sudo ufw allow 22/tcp` | Yes | [ ] | |
| 4 | `sudo ufw allow 80/tcp` | Permit the HTTP role | `sudo ufw allow 80/tcp` | Yes | [ ] | |
| 5 | `sudo ufw enable` | Activate from a recoverable console | `sudo ufw enable` | Yes | [ ] | |
| 6 | `sudo ufw delete allow 8080/tcp` | Remove the exact temporary rule | `sudo ufw delete allow 8080/tcp` | Yes | [ ] | |
| 7 | `ss -tuln` | Compare listeners with allowed ports | `ss -tuln` | Yes | [ ] | |
| 8 | `nc -vz SERVER_IP 22 *` | Test a connection from the approved client | `nc -vz SERVER_IP 22` | Yes | [ ] | |
| 9 | `curl --connect-timeout 5 http://SERVER_IP/ *` | Request the page from that client | `curl --connect-timeout 5 http://SERVER_IP/` | Yes | [ ] | |
| 10 | `sudo iptables -S *` | Inspect rules in the separate conceptual drill | `sudo iptables -S` | Yes | [ ] | |

When you'd use this: A server should expose only its two intended services while remaining remotely maintainable.

## 15. DNS Fundamentals and Client Resolution

**Topic guide:** One client resolves a name differently. Compare local overrides, resolver configuration, cache behavior and direct server answers.

| Step | Command | What it does | Example | Core | Recited / Teacher sign-off | Date |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `cat /etc/hosts` | Inspect local name overrides | `cat /etc/hosts` | Yes | [ ] | |
| 2 | `ls -l /etc/resolv.conf` | Inspect resolver-file ownership/linking | `ls -l /etc/resolv.conf` | Yes | [ ] | |
| 3 | `resolvectl status` | Inspect the managed resolver where applicable | `resolvectl status` | Yes | [ ] | |
| 4 | `dig APPROVED_NAME *` | Inspect DNS records | `dig APPROVED_NAME` | Yes | [ ] | |
| 5 | `nslookup APPROVED_NAME *` | Perform an alternate lookup | `nslookup APPROVED_NAME` | Yes | [ ] | |
| 6 | `sudo named-checkconf *` | Validate prepared BIND configuration; demo only | `sudo named-checkconf` | Supporting | [ ] | |
| 7 | `sudo named-checkzone lab.test /etc/bind/db.lab.test *` | Validate the single demonstration zone | `sudo named-checkzone lab.test /etc/bind/db.lab.test` | Supporting | [ ] | |
| 8 | `dig @127.0.0.1 www.lab.test A` | Ask the isolated demonstration server directly | `dig @127.0.0.1 www.lab.test A` | Yes | [ ] | |

When you'd use this: One client resolves a name differently. Compare local overrides, resolver configuration, cache behavior and direct server answers.

## 16. Web Server and Shared Page Access

**Topic guide:** Two members publish separate pages through a shared Ubuntu server and verify each other’s pages from another PC.

| Step | Command | What it does | Example | Core | Recited / Teacher sign-off | Date |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `sudo apt install nginx` | Prepare the chosen web server | `sudo apt install nginx` | Yes | [ ] | |
| 2 | `sudo systemctl enable --now nginx` | Start and enable it | `sudo systemctl enable --now nginx` | Yes | [ ] | |
| 3 | `sudo nginx -t *` | Validate its configuration | `sudo nginx -t` | Supporting | [ ] | |
| 4 | `sudo install -d -o root -g webteam /var/www/html/webteam *` | Create the dedicated group directory | `sudo install -d -o root -g webteam /var/www/html/webteam` | Yes | [ ] | |
| 5 | `sudo chmod u=rwx,g=rwx,o=rx,g+s /var/www/html/webteam` | Permit group editing and public traversal/read | `sudo chmod u=rwx,g=rwx,o=rx,g+s /var/www/html/webteam` | Yes | [ ] | |
| 6 | `sudo -u labava tee /var/www/html/webteam/labava.html *` | Write supplied member-page text from stdin | `sudo -u labava tee /var/www/html/webteam/labava.html` | Yes | [ ] | |
| 7 | `sudo chmod u=rw,g=rw,o=r /var/www/html/webteam/labava.html /var/www/html/webteam/labava.css` | Give the public sample files read access independently of umask | `sudo chmod u=rw,g=rw,o=r /var/www/html/webteam/labava.html /var/www/html/webteam/labava.css` | Yes | [ ] | |
| 8 | `stat /var/www/html/webteam/labava.html *` | Inspect actual metadata | `stat /var/www/html/webteam/labava.html` | Yes | [ ] | |
| 9 | `curl http://SERVER_IP/webteam/labava.html` | Verify content from a second machine | `curl http://SERVER_IP/webteam/labava.html` | Yes | [ ] | |

When you'd use this: Two members publish separate pages through a shared Ubuntu server and verify each other’s pages from another PC.

## 17. SSH and HTTP Traffic Diagnosis

**Topic guide:** An SSH timeout and a missing web page can have different causes. Use the packet and log timeline to narrow the explanation.

| Step | Command | What it does | Example | Core | Recited / Teacher sign-off | Date |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `ip a` | Choose the actual capture interface | `ip a` | Yes | [ ] | |
| 2 | `tcpdump --version *` | Check the installed capture utility | `tcpdump --version` | Yes | [ ] | |
| 3 | `sudo timeout 30 tcpdump -i INTERFACE -nn -c 100 -w "$HOME/sam-traffic.pcap" 'host CLIENT_IP and tcp and (port 22 or port 80)' *` | Bound the approved capture to 30 seconds | `sudo timeout 30 tcpdump -i INTERFACE -nn -c 100 -w "$HOME/sam-traffic.pcap" 'host CLIENT_IP and tcp and (port 22 or port 80)'` | Yes | [ ] | |
| 4 | `ssh labava@SERVER_IP` | Generate the approved SSH test from the client | `ssh labava@SERVER_IP` | Yes | [ ] | |
| 5 | `curl http://SERVER_IP/webteam/labava.html` | Generate the approved HTTP test | `curl http://SERVER_IP/webteam/labava.html` | Yes | [ ] | |
| 6 | `sudo tcpdump -nn -r "$HOME/sam-traffic.pcap"` | Inspect the recorded traffic | `sudo tcpdump -nn -r "$HOME/sam-traffic.pcap"` | Yes | [ ] | |

When you'd use this: An SSH timeout and a missing web page can have different causes. Use the packet and log timeline to narrow the explanation.

## 18. Configured Server Project and Maintenance Plan

**Topic guide:** Another administrator receives the VM and plan, repeats the SSH/page workflow and can restore a damaged sample page.

| Step | Command | What it does | Example | Core | Recited / Teacher sign-off | Date |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `id labava` | Check a member’s groups | `id labava` | Yes | [ ] | |
| 2 | `ssh labava@SERVER_IP` | Demonstrate that member’s remote login | `ssh labava@SERVER_IP` | Yes | [ ] | |
| 3 | `curl http://SERVER_IP/webteam/labava.html` | Verify the member page from a client | `curl http://SERVER_IP/webteam/labava.html` | Yes | [ ] | |
| 4 | `sudo ufw status verbose` | Inspect the project policy | `sudo ufw status verbose` | Yes | [ ] | |
| 5 | `ss -tuln` | Compare policy with listeners | `ss -tuln` | Yes | [ ] | |
| 6 | `tar -tzf PATH_TO_PROJECT_BACKUP` | Inspect the submitted backup | `tar -tzf PATH_TO_PROJECT_BACKUP` | Yes | [ ] | |
| 7 | `diff -r ORIGINAL_DIR RESTORED_DIR` | Verify restored contents | `diff -r ORIGINAL_DIR RESTORED_DIR` | Yes | [ ] | |
| 8 | `crontab -l` | Inspect the user schedule | `crontab -l` | Yes | [ ] | |
| 9 | `sudo tail -n 30 /var/log/auth.log` | Read real authentication evidence when configured | `sudo tail -n 30 /var/log/auth.log` | Supporting | [ ] | |
| 10 | `sudo tail -n 30 /var/log/nginx/access.log` | Read real web-request evidence | `sudo tail -n 30 /var/log/nginx/access.log` | Supporting | [ ] | |

When you'd use this: Another administrator receives the VM and plan, repeats the SSH/page workflow and can restore a damaged sample page.

## The 50 core families in introduction order

`ip`, `ping`, `uname`, `cat`, `whoami`, `pwd`, `ls`, `mkdir`, `cd`, `cp`, `sudo`, `apt`, `lsblk`, `mount`, `df`, `ps`, `top`, `kill`, `journalctl`, `systemctl`, `dpkg`, `ss`, `id`, `passwd`, `chown`, `chmod`, `lpstat`, `lp`, `tar`, `diff`, `rsync`, `crontab`, `resolvectl`, `traceroute`, `ssh-keygen`, `ssh`, `scp`, `sftp`, `ssh-copy-id`, `ufw`, `nc`, `curl`, `iptables`, `dig`, `nslookup`, `install`, `tee`, `stat`, `tcpdump`, `timeout`.
