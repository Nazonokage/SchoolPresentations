# 07. Startup, Configuration and System Information

[Course index](README.md) · [Master command list](COMMANDS.md)

**Platform:** Ubuntu reference VM; Debian-family comparisons where stated.

**Lab status:** [TEST IN VM BEFORE CLASS] All procedures, expected behaviors, device/network assumptions and command examples in this lesson are untested on the intended classroom VM. Documentation review is not execution evidence.

## A. Lesson Preview

**In a nutshell:** A service works after manual startup but not after a reboot. Compare current state with enablement and inspect its journal.

### Learning targets

1. Follow a simplified boot sequence.
2. Inspect a service and its journal without changing unrelated services.
3. Explain why wireless commands differ from VM networking.

## B. Main Lesson

A simplified startup path is firmware, boot loader, kernel, initial userspace and the service manager. Ubuntu commonly uses systemd. Unit files describe services and dependencies; configuration under `/etc` supplies local settings. Historical startup scripts are context, not the main management workflow.

Use `systemctl` to inspect a known service and `journalctl -u` to read its messages. A process running now and a service enabled for later startup are different states. WSL service support depends on its systemd configuration; inspect PID 1 and use the VirtualBox guest when the required service environment is unavailable.

### Connecting to Wi-Fi from the terminal

[GUIDE ONLY - not demoed] [TEST IN VM BEFORE CLASS]

On a real Linux installation with a supported Wi-Fi card and NetworkManager, inspect networks and connect using the reference commands below. Do not expose an actual password in shared screenshots or shell history. A normal VirtualBox/WSL guest sees virtual Ethernet, not the host’s wireless card. Advanced USB adapter passthrough is outside this guide.

On Windows, `netsh wlan connect name="SSID"` selects an **existing wireless profile**; its profile name is not guaranteed to equal the broadcast SSID. It does not create credentials from nothing.

## C. Analogy and Use Case

Boot is an opening checklist: initialize equipment, load the operating system, then start the required services. Being on the opening checklist is different from working at this moment: enablement and current state are separate.

**Use case:** A service works after manual startup but not after a reboot. Compare current state with enablement and inspect its journal.

## D. Lesson Wrap-Up and FAQs

**Does enabled mean running?** No. Inspect both startup enablement and current state.

**Can nmcli connect my VM directly to the host Wi-Fi card?** Ordinary VM networking exposes virtual Ethernet. The wireless guide requires appropriate real Linux hardware.


**What if my environment differs?** Record the distribution, error and configuration. Use the stated VM route rather than assuming WSL, physical hardware and a VM behave identically.

**What evidence should I keep?** Save the actual command, relevant output and a short conclusion. Use invented data and redact credentials, private keys and unrelated personal information.

## E. Guided Drills and Evidence

[TEST IN VM BEFORE CLASS]

```bash
ps -p 1 -o comm=
uname -a
ip a
systemctl status ssh --no-pager
journalctl -u ssh -n 20 --no-pager
```

An uninstalled ssh service may report that the unit does not exist; record that result and revisit it after Lesson 08.

Wireless reference only, not a VM demo:

```bash
nmcli device wifi list
nmcli device wifi connect "SSID" password "REPLACE_WITH_PASSWORD"
```

```powershell
netsh wlan connect name="SSID"
```

## F. Skill-Building Check

1. Is enabled the same as running?
2. Why might a VM lack a Wi-Fi interface?
3. What does netsh name select?

### Instructor answer guide

1. No. Enablement controls startup behavior; running describes current state.
2. The guest normally sees an emulated Ethernet adapter.
3. An existing Windows wireless profile.

Check explanations, correct command order, actual observations and the learner’s ability to diagnose a changed input. Do not accept invented output as completed lab evidence.

## G. Command Cheatsheet

**Topic guide:** A service works after manual startup but not after a reboot. Compare current state with enablement and inspect its journal. Use the commands in workflow order to identify the relevant system state and check your conclusion. Use Section E for prerequisites and the complete practice procedure.

[TEST IN VM BEFORE CLASS] A `*` after a command marks its first introduction in this course. The star is a label, not part of the command. The master list distinguishes the 50 core command families from supporting commands/options.

| Step | Command | What it does | Example |
| --- | --- | --- | --- |
| 1 | `ps -p 1 -o comm=` | Inspect the init/service-manager process | `ps -p 1 -o comm=` |
| 2 | `ip a` | Inspect current interface addresses | `ip a` |
| 3 | `systemctl status ssh --no-pager *` | Inspect an installed service | `systemctl status ssh --no-pager` |
| 4 | `journalctl -u ssh -n 20 --no-pager` | Read a service-specific journal | `journalctl -u ssh -n 20 --no-pager` |
| 5 | `nmcli device wifi list *` | Guide only: scan with a real supported Wi-Fi interface | `nmcli device wifi list` |
| 6 | `nmcli device wifi connect "SSID" password "REPLACE_WITH_PASSWORD"` | Guide only: connect using approved credentials | `nmcli device wifi connect "SSID" password "REPLACE_WITH_PASSWORD"` |
| 7 | `netsh wlan connect name="SSID" *` | Windows guide only: connect an existing profile | `netsh wlan connect name="SSID"` |

When you'd use this: A service works after manual startup but not after a reboot. Compare current state with enablement and inspect its journal.
