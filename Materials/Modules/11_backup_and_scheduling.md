# 11. Verified Backups and Scheduled Maintenance

[Course index](README.md) · [Master command list](COMMANDS.md)

**Platform:** Ubuntu reference VM; Debian-family comparisons where stated.

**Lab status:** [TEST IN VM BEFORE CLASS] All procedures, expected behaviors, device/network assumptions and command examples in this lesson are untested on the intended classroom VM. Documentation review is not execution evidence.

## A. Lesson Preview

**In a nutshell:** A saved directory was damaged. Restore a known backup and prove the restored content matches before relying on automation.

### Learning targets

1. Create tar/rsync backups and restore into a different directory.
2. Use diff to check recovered contents.
3. Schedule a user task and investigate missed execution.

## B. Main Lesson

A backup is useful when recovery is demonstrated. Work in a small disposable source directory; place archives outside it to avoid backing up an archive into itself. Extract into a different directory, compare the restored files with diff, and keep the original source unchanged during verification. Rsync copies changes; without additional design, a synchronized destination is not an independent historical backup. Do not add destructive --delete options to the beginner copy.

Cron runs scheduled commands while the machine and daemon are available. It normally does not replay a missed user job after power-off. Anacron supports catch-up for periodic jobs through its configured system workflow. Systemd timers support service-based schedules and can use Persistent for missed calendar triggers. `at` requests one future execution. These tools have different privileges and environments.

Use a user crontab and absolute paths. Inspect `crontab -l`, executable permissions, the daemon, time/timezone, output redirection and actual log availability. `grep CRON /var/log/syslog` is useful only where that file is populated; otherwise inspect `journalctl -u cron`. Never claim a missing syslog file proves cron failed.

Retention must be implemented, not described as magic. First list only matching archive files under the dedicated backup directory using find -mtime +28 -print. Review that list, then add -delete. Day-based mtime rounds age into whole days; this is not an exact-to-the-minute four-week deadline.

## C. Analogy and Use Case

A backup is a spare copy whose value is proven by recovery. Treat restoration like a rehearsal: recover into a separate place and compare the contents. A scheduled reminder is useful only if the task actually runs.

**Use case:** A saved directory was damaged. Restore a known backup and prove the restored content matches before relying on automation.

## D. Lesson Wrap-Up and FAQs

**Is an rsync copy automatically a historical backup?** No. Design and test independent retention and recovery.

**Will an ordinary user cron job run while the VM is off?** No. Keep the VM and daemon available; compare catch-up mechanisms separately.


**What if my environment differs?** Record the distribution, error and configuration. Use the stated VM route rather than assuming WSL, physical hardware and a VM behave identically.

**What evidence should I keep?** Save the actual command, relevant output and a short conclusion. Use invented data and redact credentials, private keys and unrelated personal information.

## E. Guided Drills and Evidence

[TEST IN VM BEFORE CLASS]

```bash
mkdir -p "$HOME/sam-lab/source" "$HOME/sam-lab/backups" "$HOME/sam-lab/restore"
echo 'recover this note' > "$HOME/sam-lab/source/note.txt"
tar -czf "$HOME/sam-lab/backups/sam-demo.tar.gz" -C "$HOME/sam-lab" source
tar -tzf "$HOME/sam-lab/backups/sam-demo.tar.gz"
tar -xzf "$HOME/sam-lab/backups/sam-demo.tar.gz" -C "$HOME/sam-lab/restore"
diff -r "$HOME/sam-lab/source" "$HOME/sam-lab/restore/source"
sudo apt install rsync cron anacron at
rsync -av "$HOME/sam-lab/source/" "$HOME/sam-lab/rsync-copy/"
diff -r "$HOME/sam-lab/source" "$HOME/sam-lab/rsync-copy"
crontab -e
crontab -l
```

Save the following as `$HOME/sam-lab/backup.sh` using nano. The archive name is unique to the second and is outside the source directory:

```sh
#!/bin/sh
set -eu
mkdir -p "$HOME/sam-lab/backups"
tar -czf "$HOME/sam-lab/backups/sam-$(date +%Y%m%d-%H%M%S).tar.gz" -C "$HOME/sam-lab" source
```

Run `chmod u+x "$HOME/sam-lab/backup.sh"`, execute the script once, inspect the archive and test a restore before scheduling it. In `crontab -e`, replace the home path and username in this user entry; no sudo prefix belongs in it:

```cron
15 18 * * * /bin/bash /home/REPLACE_USER/sam-lab/backup.sh >> /home/REPLACE_USER/sam-lab/backup.log 2>&1
```

For a short supervised test, choose an upcoming minute, keep the VM running, and restore the intended schedule afterward. Create unique archive filenames in the script, such as `sam-$(date +%Y%m%d-%H%M%S).tar.gz`. Then inspect evidence:

```bash
crontab -l
systemctl status cron --no-pager
grep CRON /var/log/syslog
journalctl -u cron -n 30 --no-pager
cat "$HOME/sam-lab/backup.log"
find "$HOME/sam-lab/backups" -type f -name 'sam-*.tar.gz' -mtime +28 -print
# Only after reviewing the bounded matches:
find "$HOME/sam-lab/backups" -type f -name 'sam-*.tar.gz' -mtime +28 -delete
```

One-shot reference: use `at now + 2 minutes`, enter an absolute-path date/log command, then Ctrl+D. Inspect `atq`. Its daemon must be available.

Optional systemd user-timer comparison: create `~/.config/systemd/user/sam-backup.service` with `[Service]`, `Type=oneshot`, and `ExecStart=/bin/bash /home/REPLACE_USER/sam-lab/backup.sh`. Create `sam-backup.timer` with `[Timer]`, `OnCalendar=daily`, `Persistent=true`, plus `[Install]` and `WantedBy=timers.target`. Use `systemctl --user daemon-reload`, `systemctl --user enable --now sam-backup.timer` and `systemctl --user list-timers`. A working user manager/session is required; boot-time unattended execution needs separate preparation. Inspect anacron with `man anacron` and `/etc/anacrontab`; do not edit its system schedule in this user-cron drill.

## F. Skill-Building Check

1. Where should the restore test go?
2. What can explain no cron output?
3. Does a successful archive command prove recovery?

### Instructor answer guide

1. A different directory, preserving the source.
2. Wrong paths, a stopped daemon/VM, a different environment or inaccessible logs; inspect evidence.
3. No. Restore and compare the contents.

Check explanations, correct command order, actual observations and the learner’s ability to diagnose a changed input. Do not accept invented output as completed lab evidence.

## G. Command Cheatsheet

**Topic guide:** A saved directory was damaged. Restore a known backup and prove the restored content matches before relying on automation. Use the commands in workflow order to identify the relevant system state and check your conclusion. Use Section E for prerequisites and the complete practice procedure.

[TEST IN VM BEFORE CLASS] A `*` after a command marks its first introduction in this course. The star is a label, not part of the command. The master list distinguishes the 50 core command families from supporting commands/options.

| Step | Command | What it does | Example |
| --- | --- | --- | --- |
| 1 | `tar -czf "$HOME/sam-lab/backups/sam-demo.tar.gz" -C "$HOME/sam-lab" source *` | Create an archive outside the source | `tar -czf "$HOME/sam-lab/backups/sam-demo.tar.gz" -C "$HOME/sam-lab" source` |
| 2 | `tar -tzf "$HOME/sam-lab/backups/sam-demo.tar.gz"` | List the archive before extraction | `tar -tzf "$HOME/sam-lab/backups/sam-demo.tar.gz"` |
| 3 | `tar -xzf "$HOME/sam-lab/backups/sam-demo.tar.gz" -C "$HOME/sam-lab/restore"` | Restore into a different location | `tar -xzf "$HOME/sam-lab/backups/sam-demo.tar.gz" -C "$HOME/sam-lab/restore"` |
| 4 | `diff -r "$HOME/sam-lab/source" "$HOME/sam-lab/restore/source" *` | Compare original and recovered contents | `diff -r "$HOME/sam-lab/source" "$HOME/sam-lab/restore/source"` |
| 5 | `rsync -av "$HOME/sam-lab/source/" "$HOME/sam-lab/rsync-copy/" *` | Copy the contents without deleting destination files | `rsync -av "$HOME/sam-lab/source/" "$HOME/sam-lab/rsync-copy/"` |
| 6 | `crontab -e *` | Edit the current user schedule | `crontab -e` |
| 7 | `crontab -l` | Inspect the installed user schedule | `crontab -l` |
| 8 | `date *` | Check current guest time and timezone | `date` |
| 9 | `grep CRON /var/log/syslog` | Inspect cron records if syslog is available | `grep CRON /var/log/syslog` |
| 10 | `journalctl -u cron -n 30 --no-pager` | Inspect cron’s service journal | `journalctl -u cron -n 30 --no-pager` |
| 11 | `find "$HOME/sam-lab/backups" -type f -name 'sam-*.tar.gz' -mtime +28 -print` | Preview bounded retention matches | `find "$HOME/sam-lab/backups" -type f -name 'sam-*.tar.gz' -mtime +28 -print` |
| 12 | `at now + 2 minutes *` | Request one future job; finish input with Ctrl+D | `at now + 2 minutes` |
| 13 | `atq *` | Inspect queued one-shot jobs | `atq` |
| 14 | `man anacron` | Compare periodic catch-up behavior | `man anacron` |
| 15 | `systemctl --user list-timers` | Inspect prepared user timers | `systemctl --user list-timers` |

When you'd use this: A saved directory was damaged. Restore a known backup and prove the restored content matches before relying on automation.
