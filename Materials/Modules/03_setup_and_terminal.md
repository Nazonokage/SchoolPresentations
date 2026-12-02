# 03. Ubuntu Setup and Essential Terminal Commands

[Course index](README.md) · [Master command list](COMMANDS.md)

**Platform:** Ubuntu reference VM; Debian-family comparisons where stated.

**Lab status:** [TEST IN VM BEFORE CLASS] All procedures, expected behaviors, device/network assumptions and command examples in this lesson are untested on the intended classroom VM. Documentation review is not execution evidence.

## A. Lesson Preview

**In a nutshell:** A student needs a repeatable Linux practice environment without replacing the Windows installation.

### Learning targets

1. Prepare WSL Ubuntu and a separate Ubuntu VirtualBox guest.
2. Explain virtual-disk allocation and installation evidence.
3. Practice a small file workflow before memorizing commands.

## B. Main Lesson

### Setup comes first

1. On a supported Windows host, open an administrator PowerShell, run `wsl --install -d Ubuntu`, restart if prompted, complete the Linux account setup and inspect `wsl --list --verbose`. Check that the intended distribution uses WSL 2. Windows policy, virtualization support and download access must be checked on the actual laptop.
2. Install VirtualBox from its official site. Create a separate Ubuntu VM and attach an official ISO to its virtual optical drive. **VirtualBox does not need a USB stick.** Ubuntu Server is recommended for the SSH/server project; Desktop is optional.
3. Course allocation floors are **25 GB for Desktop and 10 GB for Server**; check the chosen ISO’s actual requirements. Prefer extra space for updates, packages and backups. A dynamically allocated disk grows as data is written up to its configured maximum; it does not reserve that maximum immediately, and host free space can still run out.
4. Install only into the new VM’s virtual disk. Record the chosen account and VM networking mode. Never point an installer at the host’s personal disk.

Official image pages: [Ubuntu](https://ubuntu.com/download), [Debian](https://www.debian.org/distrib/), [Kali](https://www.kali.org/get-kali/), [Linux Mint](https://linuxmint.com/download.php). These are Debian-family options sharing apt conventions, not interchangeable configurations. Use Ubuntu for the guided labs; specialist distributions are references.

### Optional bootable USB

Use [Ventoy](https://www.ventoy.net/en/doc_start.html) only for a separate physical-installation demonstration. **Installing Ventoy normally erases the selected USB.** Back up the spare device and verify its identity before installation. Secure Boot may require enrolling Ventoy’s key following its official instructions. No USB is required for the VM route.

### Essential commands, in working order

Section G contains the approximately 25 essential commands/options, plus setup/evidence references. Start by locating yourself, create a practice directory, write and inspect files, copy/move them, then search and ask for help. `--help` is an option, not a standalone executable. `cd` and `history` are shell built-ins. Remove only a named disposable file after inspecting the working directory.

**Host compatibility:** test WSL 2 and VirtualBox on the same laptop. The Windows hypervisor, host security settings and VirtualBox version can affect startup and performance. Do not promise coexistence or disable organizational security settings as a classroom shortcut.

## C. Analogy and Use Case

A VM is a practice workshop inside the host. It has its own virtual equipment, but consumes real host storage and memory. A growing virtual disk is like a workshop allowed to expand within a fixed building.

**Use case:** A student needs a repeatable Linux practice environment without replacing the Windows installation.

## D. Lesson Wrap-Up and FAQs

**Do I need a USB for VirtualBox?** No. Attach the downloaded ISO to the VM virtual optical drive.

**Why keep WSL and a VM?** WSL supports terminal practice; the VM supplies the consistent disk, printing and server environment used later.


**What if my environment differs?** Record the distribution, error and configuration. Use the stated VM route rather than assuming WSL, physical hardware and a VM behave identically.

**What evidence should I keep?** Save the actual command, relevant output and a short conclusion. Use invented data and redact credentials, private keys and unrelated personal information.

## E. Guided Drills and Evidence

[TEST IN VM BEFORE CLASS]

```powershell
# Windows host setup, not commands for the Ubuntu prompt
wsl --install -d Ubuntu
wsl --list --verbose
```

```bash
pwd
ls
mkdir -p "$HOME/sam-lab/lesson03"
cd "$HOME/sam-lab/lesson03"
touch notes.txt
echo 'first Linux note' > notes.txt
cat notes.txt
cp notes.txt copy.txt
mv copy.txt renamed.txt
ls -l
less notes.txt
head -n 1 notes.txt
tail -n 1 notes.txt
grep 'Linux' notes.txt
find . -name 'notes.txt'
which nano
nano notes.txt
man ls
ls --help
history
clear
# Inspect the path and filename before this removal.
pwd
rm renamed.txt
sudo apt update
sudo apt install tree
```

Tiny drills: predict which filename exists after `mv`; add another line with nano; find that line with grep; explain why `apt update` refreshes metadata but does not upgrade installed packages.

**Take-home preparation:** install both WSL Ubuntu and a VirtualBox Ubuntu VM. From each Linux environment submit actual screenshots of `lsb_release -a`, `whoami`, `lsblk` and `ip a`, labeled by environment. If lsb_release is unavailable, install the lsb-release package. Include a short WSL 2/VirtualBox coexistence result or the actual error. Do not substitute fabricated output.

## F. Skill-Building Check

1. Does dynamic allocation guarantee free host space?
2. Does VirtualBox require a bootable USB?
3. What is --help?

### Instructor answer guide

1. No. The host must retain enough actual free space.
2. No. An ISO can be attached as a virtual optical disk.
3. An option supplied to a command, not a program by itself.

Check explanations, correct command order, actual observations and the learner’s ability to diagnose a changed input. Do not accept invented output as completed lab evidence.

## G. Command Cheatsheet

**Topic guide:** A student needs a repeatable Linux practice environment without replacing the Windows installation. Use the commands in workflow order to identify the relevant system state and check your conclusion. Use Section E for prerequisites and the complete practice procedure.

[TEST IN VM BEFORE CLASS] A `*` after a command marks its first introduction in this course. The star is a label, not part of the command. The master list distinguishes the 50 core command families from supporting commands/options.

| Step | Command | What it does | Example |
| --- | --- | --- | --- |
| 1 | `wsl --install -d Ubuntu *` | Install WSL Ubuntu from Windows | `wsl --install -d Ubuntu` |
| 2 | `wsl --list --verbose` | Inspect WSL distributions | `wsl --list --verbose` |
| 3 | `pwd *` | Locate the current directory | `pwd` |
| 4 | `ls -l *` | Inspect names and metadata | `ls -l` |
| 5 | `mkdir -p "$HOME/sam-lab/lesson03" *` | Create the practice path | `mkdir -p "$HOME/sam-lab/lesson03"` |
| 6 | `cd "$HOME/sam-lab/lesson03" *` | Enter the practice directory | `cd "$HOME/sam-lab/lesson03"` |
| 7 | `touch notes.txt *` | Create an empty practice file | `touch notes.txt` |
| 8 | `echo 'note' > notes.txt *` | Write a short text value; > replaces file contents | `echo 'note' > notes.txt` |
| 9 | `cat notes.txt` | Read the saved note | `cat notes.txt` |
| 10 | `cp notes.txt copy.txt *` | Copy the note | `cp notes.txt copy.txt` |
| 11 | `mv copy.txt renamed.txt *` | Rename a practice file | `mv copy.txt renamed.txt` |
| 12 | `less notes.txt *` | Read a file page by page; q exits | `less notes.txt` |
| 13 | `head -n 1 notes.txt *` | Read the beginning | `head -n 1 notes.txt` |
| 14 | `tail -n 1 notes.txt *` | Read the end | `tail -n 1 notes.txt` |
| 15 | `grep 'note' notes.txt *` | Find matching lines | `grep 'note' notes.txt` |
| 16 | `find . -name 'notes.txt' *` | Locate files under a bounded path | `find . -name 'notes.txt'` |
| 17 | `which nano *` | Locate an executable on PATH | `which nano` |
| 18 | `nano notes.txt *` | Edit a practice file | `nano notes.txt` |
| 19 | `man ls *` | Open the local manual | `man ls` |
| 20 | `ls --help *` | Ask a command for usage; --help is an option | `ls --help` |
| 21 | `history *` | Inspect shell command history | `history` |
| 22 | `clear *` | Clear the terminal display | `clear` |
| 23 | `rm renamed.txt *` | Remove only the inspected disposable file | `rm renamed.txt` |
| 24 | `sudo -l *` | Inspect permitted elevated actions | `sudo -l` |
| 25 | `sudo apt update *` | Refresh package metadata | `sudo apt update` |
| 26 | `sudo apt install tree` | Install a named package | `sudo apt install tree` |
| 27 | `lsb_release -a *` | Record distribution evidence | `lsb_release -a` |
| 28 | `whoami` | Record the Linux account used for the evidence | `whoami` |
| 29 | `lsblk *` | Record the environment's actual disk inventory | `lsblk` |
| 30 | `ip a` | Record its interface addresses | `ip a` |

When you'd use this: A student needs a repeatable Linux practice environment without replacing the Windows installation.
