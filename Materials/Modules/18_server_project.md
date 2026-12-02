# 18. Configured Server Project and Maintenance Plan

[Course index](README.md) · [Master command list](COMMANDS.md)

**Platform:** Ubuntu reference VM; Debian-family comparisons where stated.

**Lab status:** [TEST IN VM BEFORE CLASS] All procedures, expected behaviors, device/network assumptions and command examples in this lesson are untested on the intended classroom VM. Documentation review is not execution evidence.

## A. Lesson Preview

**In a nutshell:** Another administrator receives the VM and plan, repeats the SSH/page workflow and can restore a damaged sample page.

### Learning targets

1. Demonstrate every member’s SSH and HTTP workflow.
2. Prove recovery and scheduled maintenance rather than only describing them.
3. Hand over a configured VM and a short maintenance plan.

## B. Main Lesson

The deliverable is a **configured Ubuntu VM plus a short maintenance plan**. Each member needs a dedicated user account in webteam, their own HTML/CSS page and an SSH login from another approved PC. Keep the VM console available for recovery. The agreed classroom network must permit client/server communication.

The project’s inbound firewall policy permits only the intended TCP ports 22 and 80; inspect all rules and relevant address families rather than merely adding two new allows. Include a tar backup, restore into a different folder and diff evidence. Include a user cron job and actual execution evidence, not just its crontab entry.

For logs, provide one matching SSH authentication event and one nginx access event. `/var/log/auth.log` may require rsyslog configuration on the chosen image. If it is absent, check the journal and prepare auth.log generation in the instructor’s VM before class; do not create a fake file. A journal event is useful diagnosis but does not silently replace the requested auth.log artifact.

The maintenance plan names responsibilities for accounts, updates, backups, monitoring, security and recovery. Include exact environment/setup information, known limits and a recovery route. A command list or screenshot collection without a functioning VM is not this deliverable.

Reference: [rsyslog selector rules](https://docs.rsyslog.com/doc/configuration/filters.html).

## C. Analogy and Use Case

A maintenance handoff is like passing a workshop to another caretaker. The equipment must work, and the plan must explain routine care, evidence of faults and recovery.

**Use case:** Another administrator receives the VM and plan, repeats the SSH/page workflow and can restore a damaged sample page.

## D. Lesson Wrap-Up and FAQs

**Is a proposed configuration enough?** No. Hand over the working VM and evidence that another PC can use its services.

**What if auth.log is absent?** Prepare actual authentication-file logging on the chosen image, generate a real login and verify the event.


**What if my environment differs?** Record the distribution, error and configuration. Use the stated VM route rather than assuming WSL, physical hardware and a VM behave identically.

**What evidence should I keep?** Save the actual command, relevant output and a short conclusion. Use invented data and redact credentials, private keys and unrelated personal information.

## E. Guided Drills and Evidence

[TEST IN VM BEFORE CLASS]

For each member, capture actual evidence:

1. `id MEMBER` shows webteam; a fresh remote SSH session identifies that member with whoami.
2. Their separate HTML/CSS page renders from another PC through port 80.
3. `sudo ufw status verbose` and numbered-rule inspection show only the intended inbound service allowances. Test ports from the client and inspect listeners.
4. Create a uniquely named tar backup, extract into another folder and run diff. Record the backup path, restoration path and actual comparison result.
5. `crontab -l`, the script’s absolute paths and its redirected log show an actual scheduled run.
6. Match a login timestamp/user/client address in `/var/log/auth.log` with the SSH attempt. Match a client request in `/var/log/nginx/access.log` with the rendered page.

```bash
id labava
sudo ufw status verbose
sudo ufw status numbered
ss -tuln
crontab -l
sudo tail -n 30 /var/log/auth.log
sudo journalctl -u ssh -n 30 --no-pager
sudo tail -n 30 /var/log/nginx/access.log
```

If auth.log is absent, the instructor must test the chosen image’s rsyslog package, service and authentication logging rules before accepting this requirement as ready. Log in again and verify a real new event after configuration. Do not fabricate evidence. Submit the VM/export or instructor-approved VM handoff, source pages, backup/restore evidence, schedule evidence and maintenance plan; omit passwords and private keys from the report.

Instructor preparation if authentication-file logging is absent: install rsyslog with apt, inspect `/etc/rsyslog.conf` and `/etc/rsyslog.d/`, and check whether an existing selector routes `auth,authpriv.*` to `/var/log/auth.log`. Avoid duplicate rules. Validate with `sudo rsyslogd -N1`, enable/start the service, and generate a new real SSH login. Check both service messages and the actual file. This is a proposed preparation route, not a tested classroom result.

For the project backup, include the actual served member pages rather than only the earlier sample note. As a member who can read the public webteam tree:

```bash
mkdir -p "$HOME/sam-lab/backups" "$HOME/sam-lab/project-restore"
PROJECT_BACKUP="$HOME/sam-lab/backups/webteam-$(date +%Y%m%d-%H%M%S).tar.gz"
tar -czf "$PROJECT_BACKUP" -C /var/www/html webteam
tar -tzf "$PROJECT_BACKUP"
tar -xzf "$PROJECT_BACKUP" -C "$HOME/sam-lab/project-restore"
diff -r /var/www/html/webteam "$HOME/sam-lab/project-restore/webteam"
```

Keep the source stable during comparison and review an existing restore directory before reusing it. Adapt the Lesson 11 script to this webteam source for the project cron demonstration. Keep archives outside the web root.

Use this short maintenance-plan outline, replacing suggestions with decisions and real evidence from your VM:

| Area | What the plan should specify |
| --- | --- |
| Accounts | Named maintainer, membership review, account removal and key revocation |
| Updates | Review/install process, intended frequency and snapshot/recovery route |
| Backups | Source, destination, schedule, retention, responsible person and restore check |
| Monitoring | Service, disk and log checks; what triggers investigation |
| Security | Intended 22/80 roles, rule review, key handling and public-content limits |
| Recovery | How to reach the console, recover files and verify SSH/HTTP afterward |

## F. Skill-Building Check

1. What does each member demonstrate?
2. What proves backup usability?
3. Is a missing auth.log solved by writing sample lines?

### Instructor answer guide

1. An individual team account, a remote SSH login and their own page rendered from another PC.
2. Restoration into a separate directory and a content comparison.
3. No. Prepare real logging, generate the event and verify it.

Check explanations, correct command order, actual observations and the learner’s ability to diagnose a changed input. Do not accept invented output as completed lab evidence.

## G. Command Cheatsheet

**Topic guide:** Another administrator receives the VM and plan, repeats the SSH/page workflow and can restore a damaged sample page. Use the commands in workflow order to identify the relevant system state and check your conclusion. Use Section E for prerequisites and the complete practice procedure.

[TEST IN VM BEFORE CLASS] A `*` after a command marks its first introduction in this course. The star is a label, not part of the command. The master list distinguishes the 50 core command families from supporting commands/options.

| Step | Command | What it does | Example |
| --- | --- | --- | --- |
| 1 | `id labava` | Check a member’s groups | `id labava` |
| 2 | `ssh labava@SERVER_IP` | Demonstrate that member’s remote login | `ssh labava@SERVER_IP` |
| 3 | `curl http://SERVER_IP/webteam/labava.html` | Verify the member page from a client | `curl http://SERVER_IP/webteam/labava.html` |
| 4 | `sudo ufw status verbose` | Inspect the project policy | `sudo ufw status verbose` |
| 5 | `ss -tuln` | Compare policy with listeners | `ss -tuln` |
| 6 | `tar -tzf PATH_TO_PROJECT_BACKUP` | Inspect the submitted backup | `tar -tzf PATH_TO_PROJECT_BACKUP` |
| 7 | `diff -r ORIGINAL_DIR RESTORED_DIR` | Verify restored contents | `diff -r ORIGINAL_DIR RESTORED_DIR` |
| 8 | `crontab -l` | Inspect the user schedule | `crontab -l` |
| 9 | `sudo tail -n 30 /var/log/auth.log` | Read real authentication evidence when configured | `sudo tail -n 30 /var/log/auth.log` |
| 10 | `sudo tail -n 30 /var/log/nginx/access.log` | Read real web-request evidence | `sudo tail -n 30 /var/log/nginx/access.log` |

When you'd use this: Another administrator receives the VM and plan, repeats the SSH/page workflow and can restore a damaged sample page.
