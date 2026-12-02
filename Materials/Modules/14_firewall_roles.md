# 14. Server Roles and Firewall Rules

[Course index](README.md) · [Master command list](COMMANDS.md)

**Platform:** Ubuntu reference VM; Debian-family comparisons where stated.

**Lab status:** [TEST IN VM BEFORE CLASS] All procedures, expected behaviors, device/network assumptions and command examples in this lesson are untested on the intended classroom VM. Documentation review is not execution evidence.

## A. Lesson Preview

**In a nutshell:** A server should expose only its two intended services while remaining remotely maintainable.

### Learning targets

1. Link an allowed port to an intended server role.
2. Apply UFW rules without cutting off SSH.
3. Explain packet-filter rule order and persistence.

## B. Main Lesson

Define roles before rules: this project is an SSH administration server and an HTTP web server. Its intended inbound TCP ports are 22 and 80. DNS service demonstration is separate; it does not justify leaving port 53 open in the project. Minimize exposed roles and use invented data; packet logs and account information can contain private details.


Use UFW as the main Ubuntu workflow. Allow SSH **before** enabling a deny-incoming policy. Keep console access and inspect all existing rules; allowing 22 and 80 does not remove older exceptions. Check both IPv4 and IPv6 behavior where enabled. UFW’s saved configuration supports persistence, but verify it after a controlled reboot.

Iptables is a short conceptual comparison: filter/nat tables, INPUT/OUTPUT/FORWARD chains, and ACCEPT/DROP/REJECT decisions. A rule is not necessarily persistent across reboot. Do not mix manual rules into a UFW-managed policy during the main drill. On Ubuntu the iptables command may use the nft compatibility backend; it is not a separate guarantee about the kernel’s underlying ruleset.

For a separate disposable snapshot, the safe ordering principle is: accept loopback, established/related traffic and intended SSH/HTTP access before setting INPUT to DROP. Never set DROP first on a remote-only session. Use console recovery, review IPv6 separately and restore the snapshot after the comparison.

## C. Analogy and Use Case

A firewall is a gate policy. Write down the services the building offers, then permit the corresponding entrances. An open gate does not prove a service is listening behind it.

**Use case:** A server should expose only its two intended services while remaining remotely maintainable.

## D. Lesson Wrap-Up and FAQs

**Why permit SSH before enabling the policy?** So the intended remote administration route remains allowed; keep console recovery as well.

**Does a failed connection prove UFW blocked it?** No. Check the listener, address and network path too.



**What if my environment differs?** Record the distribution, error and configuration. Use the stated VM route rather than assuming WSL, physical hardware and a VM behave identically.

**What evidence should I keep?** Save the actual command, relevant output and a short conclusion. Use invented data and redact credentials, private keys and unrelated personal information.

## E. Guided Drills and Evidence

[TEST IN VM BEFORE CLASS]

Main UFW drill, from the VM console:

```bash
sudo apt install ufw netcat-openbsd curl
sudo ufw status verbose
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw allow 22/tcp
sudo ufw allow 80/tcp
sudo ufw enable
sudo ufw status verbose
sudo ufw status numbered
# Demonstrate a temporary lab rule, then remove that exact rule:
sudo ufw allow 8080/tcp
sudo ufw delete allow 8080/tcp
```

From the second approved machine:

```bash
nc -vz SERVER_IP 22
nc -vz SERVER_IP 80
curl --connect-timeout 5 http://SERVER_IP/
```

A closed port with no listener does not by itself prove a firewall blocked it. Compare server ss output and logs. Inspect persistence after a controlled reboot.

Separate **console-only, disposable-snapshot** comparison; do not apply over UFW:

```bash
sudo iptables -S
sudo iptables -A INPUT -i lo -j ACCEPT
sudo iptables -A INPUT -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT
sudo iptables -A INPUT -p tcp --dport 22 -j ACCEPT
sudo iptables -A INPUT -p tcp --dport 80 -j ACCEPT
sudo iptables -P INPUT DROP
sudo iptables -S
```

This is an ordering demonstration for a known clean VM ruleset, not a universal remote deployment script. Inspect preceding rules; an earlier DROP can still override appended accepts. Restore the snapshot afterward. Use UFW for the continuing project instead of assuming these manual rules persist.

## F. Skill-Building Check

1. What must precede enabling a deny-incoming firewall remotely?
2. Why allow port 80?
3. Do a few manual iptables commands prove reboot persistence?

### Instructor answer guide

1. An appropriate SSH allow rule and a working recovery route.
2. It matches the project’s HTTP server role.
3. No. Persistence requires an explicit mechanism and testing.

Check explanations, correct command order, actual observations and the learner’s ability to diagnose a changed input. Do not accept invented output as completed lab evidence.

## G. Command Cheatsheet

**Topic guide:** A server should expose only its two intended services while remaining remotely maintainable. Use the commands in workflow order to identify the relevant system state and check your conclusion. Use Section E for prerequisites and the complete practice procedure.

[TEST IN VM BEFORE CLASS] A `*` after a command marks its first introduction in this course. The star is a label, not part of the command. The master list distinguishes the 50 core command families from supporting commands/options.

| Step | Command | What it does | Example |
| --- | --- | --- | --- |
| 1 | `sudo ufw status verbose *` | Inspect the existing policy | `sudo ufw status verbose` |
| 2 | `sudo ufw default deny incoming` | Set the intended inbound default before enabling | `sudo ufw default deny incoming` |
| 3 | `sudo ufw allow 22/tcp` | Permit SSH before activation | `sudo ufw allow 22/tcp` |
| 4 | `sudo ufw allow 80/tcp` | Permit the HTTP role | `sudo ufw allow 80/tcp` |
| 5 | `sudo ufw enable` | Activate from a recoverable console | `sudo ufw enable` |
| 6 | `sudo ufw delete allow 8080/tcp` | Remove the exact temporary rule | `sudo ufw delete allow 8080/tcp` |
| 7 | `ss -tuln` | Compare listeners with allowed ports | `ss -tuln` |
| 8 | `nc -vz SERVER_IP 22 *` | Test a connection from the approved client | `nc -vz SERVER_IP 22` |
| 9 | `curl --connect-timeout 5 http://SERVER_IP/ *` | Request the page from that client | `curl --connect-timeout 5 http://SERVER_IP/` |
| 10 | `sudo iptables -S *` | Inspect rules in the separate conceptual drill | `sudo iptables -S` |

When you'd use this: A server should expose only its two intended services while remaining remotely maintainable.
