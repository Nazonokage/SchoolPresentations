# 01. System Administration and Computer Networks

[Course index](README.md) · [Master command list](COMMANDS.md)

**Platform:** Ubuntu reference VM; Debian-family comparisons where stated.

**Lab status:** [TEST IN VM BEFORE CLASS] All procedures, expected behaviors, device/network assumptions and command examples in this lesson are untested on the intended classroom VM. Documentation review is not execution evidence.

## A. Lesson Preview

**In a nutshell:** A shared classroom server cannot be reached. First identify which device and network are involved before changing settings.

### Learning targets

1. Explain the administrator’s role and the purpose of a network.
2. Distinguish a local network, the internet, a switch and a router.
3. Read an address and separate a connectivity test from a service test.

## B. Main Lesson

A system administrator keeps shared computers and services usable. That includes accounts, updates, storage, backups, access and troubleshooting. A network lets devices exchange information; it does not automatically make every service available.

| Term | Plain meaning |
| --- | --- |
| Host | A device participating in a network |
| IP address | An address used to reach a network interface |
| Subnet | A local address range determined by a prefix or mask |
| Gateway | A router used to reach another network |
| Switch | Connects devices within a local network |
| DNS | Resolves names to addresses and other records |
| Port | Identifies a transport endpoint for a service |

A LAN joins nearby devices. The internet connects networks. A working ping is evidence of an ICMP reply, not proof that SSH or a web service works. A failed ping is not conclusive evidence that a host is down because filtering can block replies.

### Why organizations use networks

Networks support communication, shared printers and applications, centralized files, coordinated backups, remote administration and access to cloud services. They can help an organization work efficiently, but security still depends on accounts, permissions, updates and carefully configured services.

| Network scope | Meaning | Familiar example |
| --- | --- | --- |
| LAN | A network in a limited area | A computer laboratory |
| WLAN | A LAN using wireless connections | Campus Wi-Fi |
| Intranet | An organization's private internal network/services | A staff-only portal |
| Extranet | Selected internal resources exposed to authorized outside partners | A supplier portal |

Wired access may use Ethernet locally and a provider's cable, fiber or DSL connection upstream. Wireless access may use Wi-Fi locally or cellular/satellite links upstream. The connection method and the network's purpose are separate questions. For example, a remote employee may use a VPN to reach an intranet over the internet. A campus supporting student-owned devices needs both wireless coverage and an access policy.

## C. Analogy and Use Case

A network is like a city: hosts are buildings, links are roads and a gateway is an exit to other districts. A clear road does not guarantee the shop at the destination is open; likewise ping does not prove HTTP works.

**Use case:** A shared classroom server cannot be reached. First identify which device and network are involved before changing settings.

## D. Lesson Wrap-Up and FAQs

**Can a network work without internet access?** Yes. Local devices can communicate on a LAN even when the upstream connection is unavailable.

**Does a reply to ping mean every service works?** No. Test the intended service separately.



**What if my environment differs?** Record the distribution, error and configuration. Use the stated VM route rather than assuming WSL, physical hardware and a VM behave identically.

**What evidence should I keep?** Save the actual command, relevant output and a short conclusion. Use invented data and redact credentials, private keys and unrelated personal information.

## E. Guided Drills and Evidence

[TEST IN VM BEFORE CLASS]

Instructor demonstration only: identify an interface and its address with `ip a`. Use the gateway reported by the instructor for a four-packet ping. Save the command and the actual reply or error; do not invent an address or claim a laboratory network is reachable.

## F. Skill-Building Check

1. Does successful ping prove a web page works?
2. What connects different networks?
3. What should a report record?

### Instructor answer guide

1. No. It checks an ICMP path, not the HTTP service.
2. A router; a default gateway is used for destinations without a more specific route.
3. The command, target, observed result and a limited conclusion.

Check explanations, correct command order, actual observations and the learner’s ability to diagnose a changed input. Do not accept invented output as completed lab evidence.

## G. Command Cheatsheet

**Topic guide:** A shared classroom server cannot be reached. First identify which device and network are involved before changing settings. Use the commands in workflow order to identify the relevant system state and check your conclusion. Use Section E for prerequisites and the complete practice procedure.

[TEST IN VM BEFORE CLASS] A `*` after a command marks its first introduction in this course. The star is a label, not part of the command. The master list distinguishes the 50 core command families from supporting commands/options.

| Step | Command | What it does | Example |
| --- | --- | --- | --- |
| 1 | `ip a *` | Show interface addresses | `ip a` |
| 2 | `ping -c 4 GATEWAY_IP *` | Request four ICMP replies | `ping -c 4 GATEWAY_IP` |

When you'd use this: A shared classroom server cannot be reached. First identify which device and network are involved before changing settings.
