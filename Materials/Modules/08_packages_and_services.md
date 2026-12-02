# 08. Packages and Service Management

[Course index](README.md) · [Master command list](COMMANDS.md)

**Platform:** Ubuntu reference VM; Debian-family comparisons where stated.

**Lab status:** [TEST IN VM BEFORE CLASS] All procedures, expected behaviors, device/network assumptions and command examples in this lesson are untested on the intended classroom VM. Documentation review is not execution evidence.

## A. Lesson Preview

**In a nutshell:** A web service is installed but unreachable. Check installation, process state and its listening socket separately.

### Learning targets

1. Manage packages with apt and inspect installed-package records.
2. Change service state and startup enablement deliberately.
3. Verify every change with an appropriate independent check.

## B. Main Lesson

`apt update` refreshes repository metadata. `apt upgrade` upgrades installed packages; inspect the proposed transaction before accepting it. `apt install`, `remove`, `search` and `show` serve different purposes. Removing a package does not necessarily erase its configuration or unrelated data. `dpkg -l` reports installed-package records.

Install a small utility first, then SSH and nginx in the disposable guest. Installing a service may start or enable it automatically; observe rather than assume. `start` and `stop` affect the current process. `enable` and `disable` affect startup and do not by themselves guarantee an immediate start/stop. `restart` interrupts the service.

Check package/version evidence, service status, logs and listening sockets. For Ubuntu OpenSSH the service is normally `ssh`; inspect the installed units if naming differs. Use a console when experimenting with stopping SSH so that you do not lock out your only connection.

On Ubuntu installations using SSH socket activation, ssh.socket can hold the listener before ssh.service is started. Inspect `systemctl status ssh.socket ssh.service --no-pager` and `ss -tuln`, then test a real connection. Do not label an idle service as broken from its state alone. Use nginx for the stop/start exercise.

Reference: [Ubuntu SSH socket activation](https://discourse.ubuntu.com/t/sshd-now-uses-socket-based-activation-ubuntu-22-10-and-later/30189).

## C. Analogy and Use Case

Installing a service is like delivering equipment. Starting it switches it on; enabling it adds it to the startup plan. Check the equipment, power state and usable connection separately.

**Use case:** A web service is installed but unreachable. Check installation, process state and its listening socket separately.

## D. Lesson Wrap-Up and FAQs

**Does apt remove always erase configuration?** No. Inspect the package state and retained configuration.

**Why can SSH be reachable while its service appears idle?** A socket-activated installation may hold the listening socket separately. Inspect the socket and test a connection.


**What if my environment differs?** Record the distribution, error and configuration. Use the stated VM route rather than assuming WSL, physical hardware and a VM behave identically.

**What evidence should I keep?** Save the actual command, relevant output and a short conclusion. Use invented data and redact credentials, private keys and unrelated personal information.

## E. Guided Drills and Evidence

[TEST IN VM BEFORE CLASS]

```bash
sudo apt update
apt search '^tree$'
apt show tree
sudo apt install tree
tree --version
dpkg -l tree
sudo apt remove tree
dpkg -l tree
sudo apt install openssh-server nginx
systemctl status ssh nginx --no-pager
ss -tuln
sudo systemctl stop nginx
systemctl is-active nginx
sudo systemctl start nginx
sudo systemctl restart nginx
sudo systemctl enable nginx
systemctl is-enabled nginx
sudo systemctl disable nginx
systemctl is-enabled nginx
sudo systemctl enable --now nginx
journalctl -u nginx -n 20 --no-pager
```

Explain the expected nonzero status of an inactive/disabled check rather than treating every nonzero status as a broken lesson. Restore the intended running/enabled state. Discuss `sudo apt upgrade` only after reviewing pending changes and having a recovery snapshot.

## F. Skill-Building Check

1. Does apt update upgrade packages?
2. Does disable necessarily stop a running service?
3. What verifies a service change?

### Instructor answer guide

1. No. It refreshes metadata.
2. No. Stop is a separate action unless explicitly requested together.
3. Status, relevant logs and a functional/socket check, not just a successful command invocation.

Check explanations, correct command order, actual observations and the learner’s ability to diagnose a changed input. Do not accept invented output as completed lab evidence.

## G. Command Cheatsheet

**Topic guide:** A web service is installed but unreachable. Check installation, process state and its listening socket separately. Use the commands in workflow order to identify the relevant system state and check your conclusion. Use Section E for prerequisites and the complete practice procedure.

[TEST IN VM BEFORE CLASS] A `*` after a command marks its first introduction in this course. The star is a label, not part of the command. The master list distinguishes the 50 core command families from supporting commands/options.

| Step | Command | What it does | Example |
| --- | --- | --- | --- |
| 1 | `sudo apt update` | Refresh package metadata | `sudo apt update` |
| 2 | `apt search '^tree$'` | Find a package | `apt search '^tree$'` |
| 3 | `apt show tree` | Inspect package information | `apt show tree` |
| 4 | `sudo apt install tree` | Install a small utility | `sudo apt install tree` |
| 5 | `tree --version *` | Check the installed utility | `tree --version` |
| 6 | `dpkg -l tree *` | Inspect package state | `dpkg -l tree` |
| 7 | `sudo apt remove tree` | Remove the utility | `sudo apt remove tree` |
| 8 | `sudo apt upgrade` | Review and apply installed-package upgrades | `sudo apt upgrade` |
| 9 | `sudo apt install openssh-server nginx` | Prepare the native services | `sudo apt install openssh-server nginx` |
| 10 | `systemctl status ssh nginx --no-pager` | Inspect service states | `systemctl status ssh nginx --no-pager` |
| 11 | `systemctl status ssh.socket ssh.service --no-pager` | Inspect SSH socket activation where installed | `systemctl status ssh.socket ssh.service --no-pager` |
| 12 | `ss -tuln *` | Inspect listening sockets | `ss -tuln` |
| 13 | `sudo systemctl stop nginx` | Stop a service from the VM console | `sudo systemctl stop nginx` |
| 14 | `sudo systemctl start nginx` | Start it | `sudo systemctl start nginx` |
| 15 | `sudo systemctl restart nginx` | Restart it | `sudo systemctl restart nginx` |
| 16 | `sudo systemctl enable nginx` | Enable later startup | `sudo systemctl enable nginx` |
| 17 | `sudo systemctl disable nginx` | Disable later startup | `sudo systemctl disable nginx` |
| 18 | `journalctl -u nginx -n 20 --no-pager` | Investigate messages after a change | `journalctl -u nginx -n 20 --no-pager` |

When you'd use this: A web service is installed but unreachable. Check installation, process state and its listening socket separately.
