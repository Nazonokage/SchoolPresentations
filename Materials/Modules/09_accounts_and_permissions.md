# 09. Accounts, Groups and File Permissions

[Course index](README.md) · [Master command list](COMMANDS.md)

**Platform:** Ubuntu reference VM; Debian-family comparisons where stated.

**Lab status:** [TEST IN VM BEFORE CLASS] All procedures, expected behaviors, device/network assumptions and command examples in this lesson are untested on the intended classroom VM. Documentation review is not execution evidence.

## A. Lesson Preview

**In a nutshell:** Two collaborators need to edit a shared folder while an unrelated account must receive Permission denied.

### Learning targets

1. Identify the effective user and group membership.
2. Read ownership and permissions before changing them.
3. Prove both allowed and denied access using separate accounts.

## B. Main Lesson

Ask three questions: **Who am I?** Use whoami and id. **Who owns this file and what can each group do?** Read ls -l as owner, group and others. **How do I change access?** Use symbolic chmod and chown before numeric shorthand.

Practice `u+x`, `g-w` and `o-r`. Directory read lists names, write permits changing entries, and execute permits traversal. File permissions alone do not explain every directory-access failure. Then introduce r=4, w=2, x=1. Memorize only 755, 644, 600 and 700; derive other cases instead of collecting numbers.

`passwd` changes account passwords. Use `sudo visudo` for validated sudoers editing, never a casual overwrite of `/etc/sudoers`. Use `sudo -l` to inspect effective rules. A short umask demonstration explains permissions removed from newly created files; it does not change existing files.

| Linux and Windows comparison | Meaning |
| --- | --- |
| Linux account files and groups | `/etc/passwd`, protected password hashes in `/etc/shadow`, and group membership serve different purposes |
| Windows SAM | Stores local account/security information; it is not the same as this course abbreviation |
| Windows permissions | NTFS ACLs have a richer rule model than the basic Linux owner/group/others bits |

Create only dedicated lab accounts in an isolated VM. Check for existing names first. A set-group-ID directory can keep new files in the shared group; introduce it symbolically with g+s, without another number to memorize.

## C. Analogy and Use Case

Permission bits are access rules for an owner, a team and everyone else. A directory also controls the doorway, so a denied file read may come from the doorway or the file itself. Test one boundary at a time.

**Use case:** Two collaborators need to edit a shared folder while an unrelated account must receive Permission denied.

## D. Lesson Wrap-Up and FAQs

**Why did my new group membership not appear?** Start a fresh login session and inspect id again.

**Why not solve every denial with broad write permission?** It gives unintended users access. Identify the owner, group and directory boundary first.


**What if my environment differs?** Record the distribution, error and configuration. Use the stated VM route rather than assuming WSL, physical hardware and a VM behave identically.

**What evidence should I keep?** Save the actual command, relevant output and a short conclusion. Use invented data and redact credentials, private keys and unrelated personal information.

## E. Guided Drills and Evidence

[TEST IN VM BEFORE CLASS]

```bash
whoami
id
ls -l
# On a fresh lab VM, inspect these names before creating them.
getent group webteam
id labava
id labben
id laboutsider
sudo groupadd webteam
sudo useradd -m -s /bin/bash labava
sudo useradd -m -s /bin/bash labben
sudo useradd -m -s /bin/bash laboutsider
sudo passwd labava
sudo passwd labben
sudo usermod -aG webteam labava
sudo usermod -aG webteam labben
sudo mkdir -p /srv/webteam
sudo chown root:webteam /srv/webteam
sudo chmod ug+rwx,o-rwx,g+s /srv/webteam
sudo -u labava touch /srv/webteam/team.txt
sudo -u labben touch /srv/webteam/ben.txt
sudo -u laboutsider touch /srv/webteam/blocked.txt
# Expect Permission denied; record the actual result.
sudo -u labava sh -c 'echo private > /srv/webteam/private.txt'
sudo chmod 600 /srv/webteam/private.txt
sudo -u labben cat /srv/webteam/private.txt
# Permission is removed BEFORE the denied read is tested.
sudo -u labava id
sudo -l
umask
```

Both labava and labben can traverse /srv/webteam, so the private-file test isolates the file's owner-only mode instead of accidentally testing a home directory's access rules. The outsider is initially denied directory access. If that account is now an intended collaborator, add it with `sudo usermod -aG webteam laboutsider`, open a new session and prove an allowed write. Do not repair private access by granting everybody write permission.

For a separate symbolic-mode drill, create a disposable file you own, inspect it with ls -l, then apply u+x, g-w and o-r one at a time and read the changed bits. Discuss visudo in a snapshot-backed instructor demonstration.

```bash
mkdir -p "$HOME/sam-lab"
touch "$HOME/sam-lab/permissions-demo.sh"
ls -l "$HOME/sam-lab/permissions-demo.sh"
chmod u+x "$HOME/sam-lab/permissions-demo.sh"
chmod g-w "$HOME/sam-lab/permissions-demo.sh"
chmod o-r "$HOME/sam-lab/permissions-demo.sh"
ls -l "$HOME/sam-lab/permissions-demo.sh"
```

This empty practice file demonstrates permission bits; adding an executable bit does not supply program contents.

## F. Skill-Building Check

1. Which three classes are shown by basic mode bits?
2. Why set chmod 600 before the other-user cat?
3. Why use usermod -aG rather than accidentally replacing groups?

### Instructor answer guide

1. Owner, group and others.
2. The test must first remove the read access it is intended to reject.
3. Append preserves existing supplementary memberships.

Check explanations, correct command order, actual observations and the learner’s ability to diagnose a changed input. Do not accept invented output as completed lab evidence.

## G. Command Cheatsheet

**Topic guide:** Two collaborators need to edit a shared folder while an unrelated account must receive Permission denied. Use the commands in workflow order to identify the relevant system state and check your conclusion. Use Section E for prerequisites and the complete practice procedure.

[TEST IN VM BEFORE CLASS] A `*` after a command marks its first introduction in this course. The star is a label, not part of the command. The master list distinguishes the 50 core command families from supporting commands/options.

| Step | Command | What it does | Example |
| --- | --- | --- | --- |
| 1 | `whoami` | Identify the effective account | `whoami` |
| 2 | `id *` | Inspect groups | `id` |
| 3 | `ls -l` | Read ownership and access bits | `ls -l` |
| 4 | `getent group webteam *` | Inspect an existing group | `getent group webteam` |
| 5 | `sudo groupadd webteam *` | Create the dedicated shared group | `sudo groupadd webteam` |
| 6 | `sudo useradd -m -s /bin/bash labava *` | Create a dedicated lab account | `sudo useradd -m -s /bin/bash labava` |
| 7 | `sudo passwd labava *` | Set its password interactively | `sudo passwd labava` |
| 8 | `sudo usermod -aG webteam labava *` | Append shared-group membership | `sudo usermod -aG webteam labava` |
| 9 | `sudo chown root:webteam /srv/webteam *` | Set directory ownership | `sudo chown root:webteam /srv/webteam` |
| 10 | `sudo chmod ug+rwx,o-rwx,g+s /srv/webteam *` | Give only the group/owner shared-directory access | `sudo chmod ug+rwx,o-rwx,g+s /srv/webteam` |
| 11 | `sudo chmod 600 /srv/webteam/private.txt` | Make the private test file owner-only | `sudo chmod 600 /srv/webteam/private.txt` |
| 12 | `sudo -u labben cat /srv/webteam/private.txt` | Test denied access as another account | `sudo -u labben cat /srv/webteam/private.txt` |
| 13 | `umask *` | Read the creation mask | `umask` |
| 14 | `sudo visudo *` | Validate edits to sudoers; instructor demo | `sudo visudo` |

When you'd use this: Two collaborators need to edit a shared folder while an unrelated account must receive Permission denied.
