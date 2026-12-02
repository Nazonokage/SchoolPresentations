# 17. SSH and HTTP Traffic Diagnosis

[Course index](README.md) · [Master command list](COMMANDS.md)

**Platform:** Ubuntu reference VM; Debian-family comparisons where stated.

**Lab status:** [TEST IN VM BEFORE CLASS] All procedures, expected behaviors, device/network assumptions and command examples in this lesson are untested on the intended classroom VM. Documentation review is not execution evidence.

## A. Lesson Preview

**In a nutshell:** An SSH timeout and a missing web page can have different causes. Use the packet and log timeline to narrow the explanation.

### Learning targets

1. Capture only authorized traffic involving the student’s own server.
2. Relate packets to a specific reported problem.
3. Explain observable differences between SSH and HTTP.

## B. Main Lesson

Start with a report such as “my SSH connection times out” or “the member page is missing.” Record the client/server addresses, time, listener state and intended port. Capture only traffic on the controlled student server with permission. Use invented page content; captures can contain addresses and unencrypted application data.

Choose the actual VM network interface from ip a. Tcpdump can apply a capture filter; Wireshark can display a saved pcap. A Wireshark display filter is not interchangeable with a capture filter. Restrict the capture to the client and TCP ports 22/80. Timeout bounds the capture rather than leaving it running indefinitely.

SSH encrypts application content after session setup, so a packet capture does not reveal the shell commands as plain text. HTTP on port 80 can expose the request path and content in this lab. A TCP exchange does not alone prove successful login or correct page content. Compare captures with auth/service/web logs and the client’s actual result.

## C. Analogy and Use Case

A packet capture is a short recording of an approved route. It can show attempts and replies, but service logs explain what the application did. SSH encryption hides its session contents.

**Use case:** An SSH timeout and a missing web page can have different causes. Use the packet and log timeline to narrow the explanation.

## D. Lesson Wrap-Up and FAQs

**Can a capture display an SSH password?** SSH encrypts its session traffic; do not claim a capture reveals its plaintext credentials.

**Should I capture the whole school network?** No. Limit the interface, filter, duration and evidence to the approved own-server test.


**What if my environment differs?** Record the distribution, error and configuration. Use the stated VM route rather than assuming WSL, physical hardware and a VM behave identically.

**What evidence should I keep?** Save the actual command, relevant output and a short conclusion. Use invented data and redact credentials, private keys and unrelated personal information.

## E. Guided Drills and Evidence

[TEST IN VM BEFORE CLASS]

```bash
sudo apt install tcpdump
ip a
# Replace both placeholders from the actual controlled network.
sudo timeout 30 tcpdump -i INTERFACE -nn -c 100 -w "$HOME/sam-traffic.pcap" 'host CLIENT_IP and tcp and (port 22 or port 80)'
sudo tcpdump -nn -r "$HOME/sam-traffic.pcap"
```

During the capture window, use the other PC to log in with SSH and request a member page with curl. If no packets arrive, check interface/filter and client isolation. If packets arrive but an operation fails, compare service status and logs. Open the pcap in Wireshark if installed; a useful display filter is `tcp.port == 22 || tcp.port == 80`. Submit the reported symptom, filter, packet evidence, log evidence and limited conclusion. Printing is not the focus of this lesson.

## F. Skill-Building Check

1. Should SSH shell content appear as plain text?
2. Does a TCP connection prove the page is correct?
3. What gives the capture a purpose?

### Instructor answer guide

1. No. SSH encrypts application content.
2. No. Compare the HTTP result and logs.
3. A specific symptom, bounded authorized traffic and an evidence-based conclusion.

Check explanations, correct command order, actual observations and the learner’s ability to diagnose a changed input. Do not accept invented output as completed lab evidence.

## G. Command Cheatsheet

**Topic guide:** An SSH timeout and a missing web page can have different causes. Use the packet and log timeline to narrow the explanation. Use the commands in workflow order to identify the relevant system state and check your conclusion. Use Section E for prerequisites and the complete practice procedure.

[TEST IN VM BEFORE CLASS] A `*` after a command marks its first introduction in this course. The star is a label, not part of the command. The master list distinguishes the 50 core command families from supporting commands/options.

| Step | Command | What it does | Example |
| --- | --- | --- | --- |
| 1 | `ip a` | Choose the actual capture interface | `ip a` |
| 2 | `tcpdump --version *` | Check the installed capture utility | `tcpdump --version` |
| 3 | `sudo timeout 30 tcpdump -i INTERFACE -nn -c 100 -w "$HOME/sam-traffic.pcap" 'host CLIENT_IP and tcp and (port 22 or port 80)' *` | Bound the approved capture to 30 seconds | `sudo timeout 30 tcpdump -i INTERFACE -nn -c 100 -w "$HOME/sam-traffic.pcap" 'host CLIENT_IP and tcp and (port 22 or port 80)'` |
| 4 | `ssh labava@SERVER_IP` | Generate the approved SSH test from the client | `ssh labava@SERVER_IP` |
| 5 | `curl http://SERVER_IP/webteam/labava.html` | Generate the approved HTTP test | `curl http://SERVER_IP/webteam/labava.html` |
| 6 | `sudo tcpdump -nn -r "$HOME/sam-traffic.pcap"` | Inspect the recorded traffic | `sudo tcpdump -nn -r "$HOME/sam-traffic.pcap"` |

When you'd use this: An SSH timeout and a missing web page can have different causes. Use the packet and log timeline to narrow the explanation.
