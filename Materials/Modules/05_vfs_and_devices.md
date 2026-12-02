# 05. Virtual Filesystems, Devices and Mount Evidence

[Course index](README.md) · [Master command list](COMMANDS.md)

**Platform:** Ubuntu reference VM; Debian-family comparisons where stated.

**Lab status:** [TEST IN VM BEFORE CLASS] All procedures, expected behaviors, device/network assumptions and command examples in this lesson are untested on the intended classroom VM. Documentation review is not execution evidence.

## A. Lesson Preview

**In a nutshell:** Save a simple HTML file on a mounted drive, read it back and identify the filesystem that holds it.

### Learning targets

1. Save and read a simple HTML file on a confirmed mounted drive.
2. Relate mount points, filesystem types and inode metadata to that file.
3. Explain why filesystem case behavior must be tested on the actual mount.

## B. Main Lesson

VFS is the kernel’s common filesystem interface. It lets programs use operations such as opening and reading without implementing every filesystem format themselves. A superblock describes a filesystem instance; an inode describes file metadata and data references. A directory maps names to file identities. An inode number is meaningful within its filesystem, not globally unique across all drives.

`/proc` and `/sys` expose kernel/process/device information. A directory entry there is not proof that its contents occupy ordinary disk space. Compare `mount`, `findmnt`, `df -hT` and `ls -li` rather than guessing a filesystem from its path.

For flash-drive evidence use a **spare drive** with no essential data. **Never format it in class.** VirtualBox needs configured USB passthrough and host release of the device. USB 2/3 support may require the matching Extension Pack depending on the installed release; verify the installed version’s requirements and licensing. A second virtual disk is the fallback.

WSL can mount a Windows-visible drive with DrvFs, for example E: at `/mnt/e`, but E: must actually exist. This is not the same as directly mounting an ext4 USB filesystem. Ext4 normally distinguishes `File.txt` from `file.txt`; FAT/exFAT commonly preserve case but compare names without case distinctions. Drivers, mount options and Windows per-directory settings matter. Capture actual results; do not force a claimed outcome.

## C. Analogy and Use Case

A mount point is an entrance through which a filesystem becomes reachable. VFS gives programs a common way to use different entrances. Check the actual filesystem rather than assuming every room has the same naming rules.

**Use case:** Save a simple HTML file on a mounted drive, read it back and identify the filesystem that holds it.

## D. Lesson Wrap-Up and FAQs

**Can index.html be the evidence artifact?** Yes. Submit the saved file with a short terminal screenshot that connects it to the actual mounted filesystem.

**Do I need a web server or graphical browser?** No. Read the saved HTML with cat; a browser preview is optional. Keep the filesystem check in the evidence.


**What if my environment differs?** Record the distribution, error and configuration. Use the stated VM route rather than assuming WSL, physical hardware and a VM behave identically.

**What evidence should I keep?** Save the actual command, relevant output and a short conclusion. Use invented data and redact credentials, private keys and unrelated personal information.

## E. Guided Drills and Evidence

[TEST IN VM BEFORE CLASS]

### Main task: save a small HTML file on the mounted drive

Your main artifact is **one simple index.html file**. Save it on the mounted spare drive or prepared second virtual disk, then read it back. A short terminal screenshot connects the file to the actual mounted filesystem. There is no web-server setup in this task.

**Prepare the mount first.** In VirtualBox, use the already mounted second disk from Lesson 04 or the instructor-confirmed spare USB mount. The instructor must prepare a writable student folder/location on that filesystem; do not change permissions across the entire drive. If USB passthrough is unavailable, use the second virtual disk. Never format a physical drive in class.

For the WSL alternative, only after confirming Windows exposes the spare drive as E:, inspect `/mnt/e`. If it is already mounted, use it. Otherwise the instructor can prepare it with:

```bash
sudo mkdir -p /mnt/e
sudo mount -t drvfs E: /mnt/e
```

**1. Confirm the chosen mount.** Replace the example with the actual mount root: `/mnt/sam-data` for the prepared second disk, `/mnt/e` for the WSL route, or the actual USB mount path.

```bash
MOUNT_POINT=/mnt/sam-data
mountpoint "$MOUNT_POINT"
```

Stop if this reports that the directory is not a mountpoint. A directory can exist without the drive being mounted. Have the instructor confirm the expected drive before proceeding.

**2. Create a fresh practice folder.** Replace learner01 with your lab alias. Use a new name if that folder already exists; stop on an error. Keep these commands in the same terminal so the variables remain available.

```bash
LAB_DIR="$MOUNT_POINT/sam-mount-learner01"
mkdir "$LAB_DIR"
nano "$LAB_DIR/index.html"
```

If mkdir reports Permission denied, ask the instructor to prepare this student location. Enter the following in nano, change the lab alias, then save with Ctrl+O, Enter and exit with Ctrl+X:

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Storage practice</title>
</head>
<body>
  <h1>My storage practice file</h1>
  <p>Learner: learner01</p>
  <p>This is a small file for our Linux storage exercise.</p>
</body>
</html>
```

**3. Read the saved file and identify its filesystem.**

```bash
cat "$LAB_DIR/index.html"
findmnt -T "$LAB_DIR/index.html"
df -hT "$LAB_DIR/index.html"
ls -li "$LAB_DIR/index.html"
```

Check the actual source, target and filesystem type against the instructor-confirmed drive. If findmnt identifies the system filesystem instead, investigate before accepting the evidence. The HTML's own text does not verify its storage location.

**Submit only:** index.html and one readable terminal screenshot showing its saved contents, full path and serving filesystem. Use a second screenshot if needed for legibility. Add one sentence naming the actual filesystem and mount point. A browser preview is optional; on Ubuntu Server, reading it with cat is sufficient. Do not submit a browser preview alone as mount evidence.

### Short follow-up: compare names and inspect VFS information

```bash
mount
findmnt
df -hT
mkdir -p "$HOME/sam-lab/case-test"
cd "$HOME/sam-lab/case-test"
touch File.txt file.txt
ls -li
ls /proc
cat /proc/version
ls /sys
```

Repeat the two-name test in a new case-test folder under LAB_DIR on the confirmed mounted drive, without overwriting pre-existing files. Compare ls -li and findmnt output with the home-directory test. State whether one or two entries exist and which filesystem/driver was actually mounted. Keep this comparison in your class notes rather than creating a separate report. Explain VFS, inode and superblock in your own words. These practical tasks incorporate the useful work from archived M6 without retaining its standalone assessment lesson.

Command references: [mountpoint](https://man7.org/linux/man-pages/man1/mountpoint.1.html) and [findmnt](https://man7.org/linux/man-pages/man8/findmnt.8.html).

## F. Skill-Building Check

1. What does VFS provide?
2. What does an inode number identify?
3. Does an HTML file or browser preview alone prove the drive is mounted?

### Instructor answer guide

1. A common interface across filesystem implementations.
2. A file object within a particular filesystem, not a universal drive-independent ID.
3. No. Read the saved file and verify its actual serving filesystem with findmnt; confirm the expected mount before writing.

Check explanations, correct command order, actual observations and the learner’s ability to diagnose a changed input. Do not accept invented output as completed lab evidence.

## G. Command Cheatsheet

**Topic guide:** Save a simple HTML file on a mounted drive, read it back and identify the filesystem that holds it. Use the commands in workflow order to identify the relevant system state and check your conclusion. Use Section E for prerequisites and the complete practice procedure.

[TEST IN VM BEFORE CLASS] A `*` after a command marks its first introduction in this course. The star is a label, not part of the command. The master list distinguishes the 50 core command families from supporting commands/options.

| Step | Command | What it does | Example |
| --- | --- | --- | --- |
| 1 | `mount` | Inspect existing mounts before choosing a route | `mount` |
| 2 | `sudo mount -t drvfs E: /mnt/e` | WSL route only: mount a confirmed Windows drive if not already mounted | `sudo mount -t drvfs E: /mnt/e` |
| 3 | `mountpoint "$MOUNT_POINT" *` | Confirm the chosen mount root before writing | `mountpoint "$MOUNT_POINT"` |
| 4 | `mkdir "$LAB_DIR"` | Create a fresh student folder on the confirmed writable drive | `mkdir "$LAB_DIR"` |
| 5 | `nano "$LAB_DIR/index.html"` | Create and save the small HTML file | `nano "$LAB_DIR/index.html"` |
| 6 | `cat "$LAB_DIR/index.html"` | Read back the saved file | `cat "$LAB_DIR/index.html"` |
| 7 | `findmnt -T "$LAB_DIR/index.html" *` | Identify the filesystem actually serving this file | `findmnt -T "$LAB_DIR/index.html"` |
| 8 | `df -hT "$LAB_DIR/index.html" *` | Check its filesystem type and space | `df -hT "$LAB_DIR/index.html"` |
| 9 | `ls -li "$LAB_DIR/index.html"` | Inspect the saved file and inode number | `ls -li "$LAB_DIR/index.html"` |
| 10 | `ls /proc` | Inspect the process/kernel information interface | `ls /proc` |
| 11 | `cat /proc/version` | Read kernel information | `cat /proc/version` |
| 12 | `ls /sys` | Inspect device/kernel interfaces | `ls /sys` |

When you'd use this: Save a simple HTML file on a mounted drive, read it back and identify the filesystem that holds it.
