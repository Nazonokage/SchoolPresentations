# 02. Linux Architecture and Operating-System Concepts

[Course index](README.md) · [Master command list](COMMANDS.md)

**Platform:** Ubuntu reference VM; Debian-family comparisons where stated.

**Lab status:** [TEST IN VM BEFORE CLASS] All procedures, expected behaviors, device/network assumptions and command examples in this lesson are untested on the intended classroom VM. Documentation review is not execution evidence.

## A. Lesson Preview

**In a nutshell:** A support request says only “Linux.” Identify the distribution, release and role before choosing instructions.

### Learning targets

1. Explain kernel, shell, applications and distributions.
2. Distinguish user space from kernel space.
3. Recognize configuration directories without changing files.

## B. Main Lesson

Linux is a kernel used by distributions such as Ubuntu and Debian. A distribution combines the kernel with utilities, package management and other software. Linux is Unix-like; it is not simply a version of proprietary UNIX.

The kernel manages hardware access, memory and processes. A shell interprets commands in user space. A graphical desktop is optional on a server. Administrator privilege is a permission boundary, not a different operating system.

Use `/etc` consistently to mean **host-specific system configuration**. This course does not assign competing stories to the directory name. `/home` holds ordinary user home directories; `/var` holds changing service data such as logs. Files under `/proc` and `/sys` expose kernel information rather than ordinary saved documents.

Compare distributions by support, hardware and required software. Avoid claiming one operating system is universally superior. Ubuntu is the classroom reference; Debian shares the package-management family, but package versions and defaults can differ.

## C. Analogy and Use Case

The kernel is like a building manager coordinating shared facilities. Applications request resources through defined interfaces; a shell is one way a user sends requests. The analogy does not make the shell part of the kernel.

**Use case:** A support request says only “Linux.” Identify the distribution, release and role before choosing instructions.

## D. Lesson Wrap-Up and FAQs

**Are shell and kernel the same thing?** No. The shell is a user-space interface; the kernel manages operating-system resources.

**What should /etc mean in these notes?** Host-specific system configuration.


**What if my environment differs?** Record the distribution, error and configuration. Use the stated VM route rather than assuming WSL, physical hardware and a VM behave identically.

**What evidence should I keep?** Save the actual command, relevant output and a short conclusion. Use invented data and redact credentials, private keys and unrelated personal information.

## E. Guided Drills and Evidence

[TEST IN VM BEFORE CLASS]

Theory exercise only. Draw a user request passing from an application through the kernel to a device. Label a shell, a configuration file and a user account. Explain the three reference commands in Section G without executing them. There is no terminal drill in this lesson.

## F. Skill-Building Check

1. Is Linux itself a complete distribution?
2. What does /etc contain in this course?
3. Does a server require a desktop?

### Instructor answer guide

1. Linux is the kernel; a distribution supplies the surrounding system.
2. Host-specific system configuration.
3. No. A graphical desktop is optional.

Check explanations, correct command order, actual observations and the learner’s ability to diagnose a changed input. Do not accept invented output as completed lab evidence.

## G. Command Cheatsheet

**Topic guide:** A support request says only “Linux.” Identify the distribution, release and role before choosing instructions. Use the commands in workflow order to identify the relevant system state and check your conclusion. These are reference examples only; Lesson 02 has no terminal drill.

[TEST IN VM BEFORE CLASS] A `*` after a command marks its first introduction in this course. The star is a label, not part of the command. The master list distinguishes the 50 core command families from supporting commands/options.

| Step | Command | What it does | Example |
| --- | --- | --- | --- |
| 1 | `uname -a *` | Read kernel/system identification | `uname -a` |
| 2 | `cat /etc/os-release *` | Read distribution metadata | `cat /etc/os-release` |
| 3 | `whoami *` | Identify the effective account | `whoami` |

When you'd use this: A support request says only “Linux.” Identify the distribution, release and role before choosing instructions.
