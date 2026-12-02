# 04. Separate Data Storage and Safe Virtual-Disk Practice

[Course index](README.md) · [Master command list](COMMANDS.md)

**Platform:** Ubuntu reference VM; Debian-family comparisons where stated.

**Lab status:** [TEST IN VM BEFORE CLASS] All procedures, expected behaviors, device/network assumptions and command examples in this lesson are untested on the intended classroom VM. Documentation review is not execution evidence.

## A. Lesson Preview

**In a nutshell:** A server needs an OS reinstall while its separately mounted data should remain intact.

### Learning targets

1. Explain how separate data partitions can help during an OS reinstall.
2. Create and mount a filesystem on a confirmed empty second virtual disk.
3. Validate a persistent mount and explain its limits.

## B. Main Lesson

Start with the use case: reinstall the OS while preserving data on a separate `/home` or `/var` filesystem. Separation can make this easier, but it is **not a backup**. An installer can still erase the wrong partition. Confirm both the backup and the plan before reinstalling.

Use VirtualBox for the storage drill. Power the guest off, add a **new, empty second virtual disk**, then boot. Compare disk inventory before and after attaching it. Teach fdisk as an interactive partition editor: inspect with `p`, use `n` to create a partition, review the proposed layout, and write with `w` only after the instructor confirms the empty target. Never copy a device name from a screenshot.

Formatting creates a filesystem and destroys previous filesystem contents on that target. Mounting attaches it to a directory. In `/etc/fstab`, use the new filesystem’s UUID and a verified mount point rather than assuming a device letter remains fixed. Back up fstab, test it and keep a console recovery route.

Ordinary WSL directory practice does not provide this real second-disk partitioning lab. Use the VM here. Advanced WSL disk/VHD attachment exists, but is outside this lesson; do not claim WSL has no disk-attachment capabilities at all. Disk-label and volume-manager theory are outside this beginner drill.

## C. Analogy and Use Case

Separate system and data filesystems are like separate rooms. Renovating one can leave the other intact if the work is planned correctly. Both rooms can still be lost in the same building failure, so separation is not a backup.

**Use case:** A server needs an OS reinstall while its separately mounted data should remain intact.

## D. Lesson Wrap-Up and FAQs

**Can I use the disk name from a classmate?** No. Inspect your own inventory and confirm the empty disk before partitioning or formatting.

**Does a successful mount prove reboot persistence?** No. Validate the fstab entry and a controlled reboot with recovery access.


**What if my environment differs?** Record the distribution, error and configuration. Use the stated VM route rather than assuming WSL, physical hardware and a VM behave identically.

**What evidence should I keep?** Save the actual command, relevant output and a short conclusion. Use invented data and redact credentials, private keys and unrelated personal information.

## E. Guided Drills and Evidence

[TEST IN VM BEFORE CLASS]

Only in the disposable VM, after the instructor confirms the new empty disk:

```bash
lsblk -o NAME,SIZE,FSTYPE,MOUNTPOINTS,MODEL
# Replace these deliberately invalid placeholders after inspection.
DISK=/dev/REPLACE_WITH_EMPTY_VIRTUAL_DISK
sudo fdisk "$DISK"
# p: inspect; n: create with reviewed defaults; p: review; w: confirm write.
lsblk -f
PART=/dev/REPLACE_WITH_NEW_PARTITION
sudo mkfs.ext4 "$PART"
sudo mkdir -p /mnt/sam-data
sudo mount "$PART" /mnt/sam-data
sudo blkid "$PART"
sudo cp /etc/fstab /etc/fstab.sam-before
sudo nano /etc/fstab
```

Add a line only after replacing the UUID with the actual value:

```text
UUID=REPLACE_WITH_ACTUAL_UUID /mnt/sam-data ext4 defaults,nofail 0 2
```

```bash
sudo mount -a
lsblk -f
```

Record the before/after disk view and actual mount result. A successful `mount -a` while already mounted does not prove boot persistence; rehearse an unmount/remount and controlled reboot with console access. Do not format the system disk or any physical classroom drive.

## F. Skill-Building Check

1. Is a separate data partition a backup?
2. Which fdisk action writes the changes?
3. Why use UUID in fstab?

### Instructor answer guide

1. No. It shares many failure risks with the system disk.
2. w; only after checking the selected empty disk and proposed layout.
3. It identifies the filesystem rather than depending on changing device enumeration.

Check explanations, correct command order, actual observations and the learner’s ability to diagnose a changed input. Do not accept invented output as completed lab evidence.

## G. Command Cheatsheet

**Topic guide:** A server needs an OS reinstall while its separately mounted data should remain intact. Use the commands in workflow order to identify the relevant system state and check your conclusion. Use Section E for prerequisites and the complete practice procedure.

[TEST IN VM BEFORE CLASS] A `*` after a command marks its first introduction in this course. The star is a label, not part of the command. The master list distinguishes the 50 core command families from supporting commands/options.

| Step | Command | What it does | Example |
| --- | --- | --- | --- |
| 1 | `lsblk -f` | Identify disks and existing filesystems | `lsblk -f` |
| 2 | `sudo fdisk "$DISK" *` | Interactively partition only the verified empty virtual disk | `sudo fdisk "$DISK"` |
| 3 | `sudo mkfs.ext4 "$PART" *` | Create ext4 on the verified new partition; destructive | `sudo mkfs.ext4 "$PART"` |
| 4 | `sudo mkdir -p /mnt/sam-data` | Create a mount point | `sudo mkdir -p /mnt/sam-data` |
| 5 | `sudo mount "$PART" /mnt/sam-data *` | Attach the new filesystem | `sudo mount "$PART" /mnt/sam-data` |
| 6 | `sudo blkid "$PART" *` | Read its UUID | `sudo blkid "$PART"` |
| 7 | `sudo cp /etc/fstab /etc/fstab.sam-before` | Save the existing mount configuration | `sudo cp /etc/fstab /etc/fstab.sam-before` |
| 8 | `sudo nano /etc/fstab` | Edit the reviewed UUID mount entry | `sudo nano /etc/fstab` |
| 9 | `sudo mount -a` | Attempt configured mounts; inspect errors | `sudo mount -a` |
| 10 | `lsblk -f` | Verify the resulting layout | `lsblk -f` |
| 11 | `sudo umount /mnt/sam-data *` | Detach the lab filesystem before a remount test | `sudo umount /mnt/sam-data` |

When you'd use this: A server needs an OS reinstall while its separately mounted data should remain intact.
