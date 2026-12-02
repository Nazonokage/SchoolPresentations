# 13. SSH and Remote Administration

[Course index](README.md) · [Master command list](COMMANDS.md)

**Platform:** Ubuntu reference VM; Debian-family comparisons where stated.

**Lab status:** [TEST IN VM BEFORE CLASS] All procedures, expected behaviors, device/network assumptions and command examples in this lesson are untested on the intended classroom VM. Documentation review is not execution evidence.

## A. Lesson Preview

**In a nutshell:** An administrator must maintain the VM from another PC and prove which account performed the login.

### Learning targets

1. Reach the Ubuntu server VM from another approved PC.
2. Transfer files with SSH-based tools.
3. Install and verify a public key without disabling the recovery route.

## B. Main Lesson

Install openssh-server in the Ubuntu VM and inspect the ssh service. Use VirtualBox’s **Bridged Adapter** for the server VM, selecting the host’s actual active interface. Record the guest’s actual address. Bridging over wireless and obtaining a reachable address depend on the host and network.

School Wi-Fi may isolate clients even when both have internet access. Test reachability before class; an approved phone hotspot or small router may provide a controlled alternative. Do not promise these alternatives permit peer traffic. Keep the VM console open while configuring remote access.

Verify the server’s host-key fingerprint through the VM console before accepting a first connection. Password authentication and public-key authentication are different. Generate a key on the client, copy only the public key, and protect the private key with an appropriate passphrase. authorized_keys belongs to the server account. Test a second session before changing any authentication policy.

SCP and SFTP transfer through SSH; neither should be replaced with an exposed database connection. WSL can be a client, but the server project uses the VirtualBox guest.

If SSH uses socket activation on this image, inspect ssh.socket as well as ssh.service and verify the TCP listener. Do not disable socket activation just to make a status display match a screenshot.

## C. Analogy and Use Case

SSH is a protected remote doorway to another machine. The host fingerprint identifies the doorway; the account and its credential establish who may enter. A private key stays with its owner.

**Use case:** An administrator must maintain the VM from another PC and prove which account performed the login.

## D. Lesson Wrap-Up and FAQs

**Which key can go on the server?** The public key belongs in authorized_keys. Keep the private key on the client.

**What if both machines have Wi-Fi but cannot connect?** Check addresses, bridging and client isolation; test the approved alternate network.


**What if my environment differs?** Record the distribution, error and configuration. Use the stated VM route rather than assuming WSL, physical hardware and a VM behave identically.

**What evidence should I keep?** Save the actual command, relevant output and a short conclusion. Use invented data and redact credentials, private keys and unrelated personal information.

## E. Guided Drills and Evidence

[TEST IN VM BEFORE CLASS]

Server console:

```bash
sudo apt update
sudo apt install openssh-server
sudo systemctl enable --now ssh
ip a
ss -tuln
sudo ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub
```

From another approved Linux/WSL client, replacing the actual address:

```bash
mkdir -p "$HOME/sam-lab/ssh-client"
cd "$HOME/sam-lab/ssh-client"
echo 'SSH transfer practice' > notes.txt
ssh labava@SERVER_IP
exit
scp notes.txt labava@SERVER_IP:/home/labava/
sftp labava@SERVER_IP
# In sftp: ls, put notes.txt, get notes.txt, bye
ssh-keygen -t ed25519
ssh-copy-id labava@SERVER_IP
ssh labava@SERVER_IP
```

Server-account checks after login:

```bash
ls -ld ~/.ssh
ls -l ~/.ssh/authorized_keys
chmod 700 ~/.ssh
chmod 600 ~/.ssh/authorized_keys
```

Record client/server addresses, verified fingerprint, actual login and a file transfer. Keep private-key material out of screenshots. Test the bridged route and any hotspot/router alternative on the actual devices.

## F. Skill-Building Check

1. Which key stays private?
2. Why keep a console and test another session?
3. Why might shared Wi-Fi block SSH?

### Instructor answer guide

1. The client’s private key; do not copy it to the server.
2. To preserve recovery while changing access settings.
3. Client isolation can prevent peer traffic despite working internet access.

Check explanations, correct command order, actual observations and the learner’s ability to diagnose a changed input. Do not accept invented output as completed lab evidence.

## G. Command Cheatsheet

**Topic guide:** An administrator must maintain the VM from another PC and prove which account performed the login. Use the commands in workflow order to identify the relevant system state and check your conclusion. Use Section E for prerequisites and the complete practice procedure.

[TEST IN VM BEFORE CLASS] A `*` after a command marks its first introduction in this course. The star is a label, not part of the command. The master list distinguishes the 50 core command families from supporting commands/options.

| Step | Command | What it does | Example |
| --- | --- | --- | --- |
| 1 | `sudo apt install openssh-server` | Prepare the guest SSH server | `sudo apt install openssh-server` |
| 2 | `sudo systemctl enable --now ssh` | Start and enable SSH | `sudo systemctl enable --now ssh` |
| 3 | `ip a` | Read the actual guest address | `ip a` |
| 4 | `sudo ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub *` | Read the server host-key fingerprint | `sudo ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub` |
| 5 | `ssh labava@SERVER_IP *` | Open an encrypted remote session | `ssh labava@SERVER_IP` |
| 6 | `scp notes.txt labava@SERVER_IP:/home/labava/ *` | Copy a file over SSH | `scp notes.txt labava@SERVER_IP:/home/labava/` |
| 7 | `sftp labava@SERVER_IP *` | Open an interactive file-transfer session | `sftp labava@SERVER_IP` |
| 8 | `ssh-keygen -t ed25519` | Generate a client key pair interactively | `ssh-keygen -t ed25519` |
| 9 | `ssh-copy-id labava@SERVER_IP *` | Install the client public key | `ssh-copy-id labava@SERVER_IP` |
| 10 | `chmod 700 ~/.ssh` | Restrict the server account’s SSH directory | `chmod 700 ~/.ssh` |
| 11 | `chmod 600 ~/.ssh/authorized_keys` | Restrict its public-key authorization file | `chmod 600 ~/.ssh/authorized_keys` |

When you'd use this: An administrator must maintain the VM from another PC and prove which account performed the login.
