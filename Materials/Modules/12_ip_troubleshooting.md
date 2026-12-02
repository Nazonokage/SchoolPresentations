# 12. IP Configuration and Network Troubleshooting

[Course index](README.md) · [Master command list](COMMANDS.md)

**Platform:** Ubuntu reference VM; Debian-family comparisons where stated.

**Lab status:** [TEST IN VM BEFORE CLASS] All procedures, expected behaviors, device/network assumptions and command examples in this lesson are untested on the intended classroom VM. Documentation review is not execution evidence.

## A. Lesson Preview

**In a nutshell:** A browser reports that a name cannot be reached. Identify whether the cause is local addressing, routing, DNS or the service.

### Learning targets

1. Explain IP address, subnet, gateway and port before using tools.
2. Follow a local-to-remote diagnostic sequence.
3. Separate reachability, service listening and name resolution.

## B. Main Lesson

An IP address identifies an interface for routing. A subnet/prefix identifies which addresses are on the local network. A default gateway is the next router for destinations without a more specific route. A port identifies a service endpoint, such as TCP 22 for SSH or TCP 80 for HTTP in this lab.

Check in order: local link/address, route/gateway, an instructor-approved reachable IP, then the same service by DNS name. Record each result. A failed ping may reflect ICMP filtering; inspect the intended service as well. Listening on 127.0.0.1 does not expose a service to another PC.

`resolvectl status` requires a systemd-resolved setup. Some Debian installations use a different resolver; inspect the actual environment instead of assuming the tool controls it. Traceroute may show missing hops because routers filter probes. It is supporting evidence, not a complete network map.

## C. Analogy and Use Case

Troubleshooting follows a delivery route: check your own address, the local exit, the remote destination and then the name lookup. This order narrows where the route breaks.

**Use case:** A browser reports that a name cannot be reached. Identify whether the cause is local addressing, routing, DNS or the service.

## D. Lesson Wrap-Up and FAQs

**What if ping is filtered?** Use the other approved service/socket checks and report the limit of the evidence.

**What if resolvectl is unavailable?** Inspect the resolver manager actually used by the image; do not assume it uses systemd-resolved.


**What if my environment differs?** Record the distribution, error and configuration. Use the stated VM route rather than assuming WSL, physical hardware and a VM behave identically.

**What evidence should I keep?** Save the actual command, relevant output and a short conclusion. Use invented data and redact credentials, private keys and unrelated personal information.

## E. Guided Drills and Evidence

[TEST IN VM BEFORE CLASS]

```bash
ip a
ip route
# Substitute addresses supplied by the instructor from the actual network.
ping -c 4 GATEWAY_IP
ping -c 4 APPROVED_REMOTE_IP
resolvectl status
ping -c 4 APPROVED_DNS_NAME
ss -tuln
sudo apt install traceroute
traceroute APPROVED_REMOTE_IP
```

Use a worksheet: layer checked, command, observation, next hypothesis. Compare a service listening locally with a client connection from another approved machine. Do not change the host network or choose a random public test target.

## F. Skill-Building Check

1. What does a gateway do?
2. Can 127.0.0.1 serve another PC directly?
3. Why test an IP before a name?

### Instructor answer guide

1. Routes traffic beyond the local network when selected by the routing table.
2. No. It is loopback on the machine using it.
3. It helps separate connectivity from DNS resolution.

Check explanations, correct command order, actual observations and the learner’s ability to diagnose a changed input. Do not accept invented output as completed lab evidence.

## G. Command Cheatsheet

**Topic guide:** A browser reports that a name cannot be reached. Identify whether the cause is local addressing, routing, DNS or the service. Use the commands in workflow order to identify the relevant system state and check your conclusion. Use Section E for prerequisites and the complete practice procedure.

[TEST IN VM BEFORE CLASS] A `*` after a command marks its first introduction in this course. The star is a label, not part of the command. The master list distinguishes the 50 core command families from supporting commands/options.

| Step | Command | What it does | Example |
| --- | --- | --- | --- |
| 1 | `ip a` | Inspect interface addresses | `ip a` |
| 2 | `ip route` | Inspect subnet and default routes | `ip route` |
| 3 | `ping -c 4 GATEWAY_IP` | Test the actual next-hop path | `ping -c 4 GATEWAY_IP` |
| 4 | `ping -c 4 APPROVED_REMOTE_IP` | Test an approved remote IP | `ping -c 4 APPROVED_REMOTE_IP` |
| 5 | `resolvectl status *` | Inspect managed DNS configuration where available | `resolvectl status` |
| 6 | `ss -tuln` | Inspect listening addresses and ports | `ss -tuln` |
| 7 | `traceroute APPROVED_REMOTE_IP *` | Inspect responding route hops | `traceroute APPROVED_REMOTE_IP` |

When you'd use this: A browser reports that a name cannot be reached. Identify whether the cause is local addressing, routing, DNS or the service.
