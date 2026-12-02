# 06. Processes and Log Analysis

[Course index](README.md) · [Master command list](COMMANDS.md)

**Platform:** Ubuntu reference VM; Debian-family comparisons where stated.

**Lab status:** [TEST IN VM BEFORE CLASS] All procedures, expected behaviors, device/network assumptions and command examples in this lesson are untested on the intended classroom VM. Documentation review is not execution evidence.

## A. Lesson Preview

**In a nutshell:** A machine feels slow. Identify the active process and relevant messages before restarting anything.

### Learning targets

1. Inspect process identity and resource usage.
2. Send a normal termination signal to an owned test process.
3. Use logs to investigate a symptom.

## B. Main Lesson

A process is a running program instance. A PID identifies it at that moment; PIDs are reused, so recheck before sending a signal. `ps` gives a snapshot; `top` gives an updating view. Start with a normal termination signal rather than using forced termination as a habit.

Logs provide timestamps, service names and messages. Find the relevant time window and service. Journal access and plain log files depend on the installation and account permissions. The Apache executable called httpd is a **web server**, not a file-sharing server. On Ubuntu, use the installed apache2 or nginx service name rather than assuming another distribution’s names.

An error message is evidence, not a complete diagnosis. Check the command, time, user and service context. Do not terminate unrelated laboratory services or another student’s work.

## C. Analogy and Use Case

Processes are workers doing current jobs. ps is a photograph; top is a live view. A PID is a temporary badge, so inspect it before asking that worker to stop.

**Use case:** A machine feels slow. Identify the active process and relevant messages before restarting anything.

## D. Lesson Wrap-Up and FAQs

**Should I start with kill -9?** No. Request normal termination for the verified owned test process first.

**What if a log file is missing?** Inspect the configured journal/logging route rather than inventing a file or result.


**What if my environment differs?** Record the distribution, error and configuration. Use the stated VM route rather than assuming WSL, physical hardware and a VM behave identically.

**What evidence should I keep?** Save the actual command, relevant output and a short conclusion. Use invented data and redact credentials, private keys and unrelated personal information.

## E. Guided Drills and Evidence

[TEST IN VM BEFORE CLASS]

```bash
ps -ef
top
# q exits top. Start a harmless process you own:
sleep 300 &
LAB_PID=$!
ps -p "$LAB_PID" -o pid,comm,args
kill "$LAB_PID"
ps -p "$LAB_PID" -o pid,comm,args
journalctl -b -n 20 --no-pager
```

Save the test PID and actual before/after result. The second ps may show no entry; explain that observation. Use the journal to investigate one instructor-provided failure, without inventing a missing log file.

## F. Skill-Building Check

1. How do ps and top differ?
2. What is httpd?
3. Why recheck a PID?

### Instructor answer guide

1. ps is a snapshot; top refreshes its display.
2. An HTTP web-server executable name, not a file-sharing server.
3. The original process may have exited and the identifier can be reused.

Check explanations, correct command order, actual observations and the learner’s ability to diagnose a changed input. Do not accept invented output as completed lab evidence.

## G. Command Cheatsheet

**Topic guide:** A machine feels slow. Identify the active process and relevant messages before restarting anything. Use the commands in workflow order to identify the relevant system state and check your conclusion. Use Section E for prerequisites and the complete practice procedure.

[TEST IN VM BEFORE CLASS] A `*` after a command marks its first introduction in this course. The star is a label, not part of the command. The master list distinguishes the 50 core command families from supporting commands/options.

| Step | Command | What it does | Example |
| --- | --- | --- | --- |
| 1 | `ps -ef *` | Inspect process snapshots | `ps -ef` |
| 2 | `top *` | Watch resource usage; q exits | `top` |
| 3 | `sleep 300 & *` | Start a harmless owned process | `sleep 300 &` |
| 4 | `kill "$LAB_PID" *` | Request termination of the verified owned PID | `kill "$LAB_PID"` |
| 5 | `ps -p "$LAB_PID" -o pid,comm,args` | Check the effect | `ps -p "$LAB_PID" -o pid,comm,args` |
| 6 | `journalctl -b -n 20 --no-pager *` | Read recent entries from the current boot | `journalctl -b -n 20 --no-pager` |

When you'd use this: A machine feels slow. Identify the active process and relevant messages before restarting anything.
