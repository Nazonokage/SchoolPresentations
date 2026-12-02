# 10. Print Queues with CUPS and a PDF Destination

[Course index](README.md) · [Master command list](COMMANDS.md)

**Platform:** Ubuntu reference VM; Debian-family comparisons where stated.

**Lab status:** [TEST IN VM BEFORE CLASS] All procedures, expected behaviors, device/network assumptions and command examples in this lesson are untested on the intended classroom VM. Documentation review is not execution evidence.

## A. Lesson Preview

**In a nutshell:** Three users submit jobs. Pause the destination so the queue can be observed without needing physical paper.

### Learning targets

1. Configure a virtual PDF printing destination.
2. Pause a queue and inspect separate jobs.
3. Cancel a selected pending job and verify the remainder.

## B. Main Lesson

Use a VirtualBox Ubuntu guest, not WSL, for this service/desktop integration exercise. No physical printer is required. Install CUPS, the PDF backend and the command-line client. Inspect the destinations after installation: a queue named PDF is common but must be verified. If it is absent, configure the CUPS-PDF destination locally through CUPS administration before continuing.

`lp -d PDF file.txt` selects a destination. The lp option `-P` selects a page list; it is not its destination flag. `lpq -P PDF` is a valid queue selection for lpq. Do not transfer an option’s meaning from one command to another.

Pause processing with cupsdisable, submit three separate jobs, record their actual IDs, cancel one pending job, then enable processing. A common PDF output directory is `~/PDF`, but backend configuration and permissions can change it. Inspect the real configuration/output instead of claiming a path exists.

The documented cancel interface accepts an ID or destination-ID: use `cancel JOB_ID`, not an assumed cancel -j option. Canceling pending jobs and deleting completed-job history are different operations. This lesson does not promise cancel cleans completed history. The quiz asks about observable pending jobs, removing the earlier ambiguous cases.

Include cups-bsd for lpq in addition to cups-client. See the [Debian package file list](https://packages.debian.org/bookworm/amd64/cups-bsd/filelist). If the PDF queue is absent, use a local guest browser at `http://localhost:631`, open Administration, choose Add Printer and select the installed CUPS-PDF backend/driver. Confirm the resulting destination with lpstat before sending jobs. On a Server guest, prepare this queue with the instructor before the lab rather than exposing CUPS administration to the classroom network.

## C. Analogy and Use Case

A print queue is a waiting line. Pausing the destination lets us observe the line; canceling one waiting job removes that request. A completed job is no longer a waiting request.

**Use case:** Three users submit jobs. Pause the destination so the queue can be observed without needing physical paper.

## D. Lesson Wrap-Up and FAQs

**Which flag selects the lp destination?** Use -d; lpq uses its own -P destination flag.

**Does canceling a pending job erase completed history?** No. Queue cancellation and retained history/data are different operations.


**What if my environment differs?** Record the distribution, error and configuration. Use the stated VM route rather than assuming WSL, physical hardware and a VM behave identically.

**What evidence should I keep?** Save the actual command, relevant output and a short conclusion. Use invented data and redact credentials, private keys and unrelated personal information.

## E. Guided Drills and Evidence

[TEST IN VM BEFORE CLASS]

```bash
sudo apt update
sudo apt install cups cups-client cups-bsd printer-driver-cups-pdf
sudo systemctl enable --now cups
lpstat -p -d
lpstat -t
# Continue only after confirming the PDF destination exists.
echo 'job one' > "$HOME/sam-print-1.txt"
echo 'job two' > "$HOME/sam-print-2.txt"
echo 'job three' > "$HOME/sam-print-3.txt"
sudo cupsdisable PDF
lp -d PDF "$HOME/sam-print-1.txt"
lp -d PDF "$HOME/sam-print-2.txt"
lp -d PDF "$HOME/sam-print-3.txt"
lpq -P PDF
lpstat -t
# Replace with one actual ID printed above, such as PDF-42.
cancel REPLACE_WITH_PENDING_JOB_ID
lpq -P PDF
sudo cupsenable PDF
lpstat -t
ls -l "$HOME/PDF"
```

If permission prevents queue administration or cancellation, identify ownership and the local CUPS policy. Capture actual job IDs, the canceled job’s disappearance from the pending queue, and the remaining PDFs or backend error. Inspect `man lp`, `man lpq` and `man cancel` in the chosen guest. Do not infer success from a Submitted message alone.

The three source filenames are distinct so backend filename reuse does not hide which outputs were produced. Match each retained job ID and its source with the actual PDF content; a disappeared pending entry alone does not prove successful printing.

## F. Skill-Building Check

1. What selects a destination for lp?
2. Is lpq -P PDF valid?
3. Does canceling a pending job prove completed history was deleted?

### Instructor answer guide

1. -d, for example lp -d PDF file.txt.
2. Yes; lpq uses -P for queue selection.
3. No. They are different operations.

Check explanations, correct command order, actual observations and the learner’s ability to diagnose a changed input. Do not accept invented output as completed lab evidence.

## G. Command Cheatsheet

**Topic guide:** Three users submit jobs. Pause the destination so the queue can be observed without needing physical paper. Use the commands in workflow order to identify the relevant system state and check your conclusion. Use Section E for prerequisites and the complete practice procedure.

[TEST IN VM BEFORE CLASS] A `*` after a command marks its first introduction in this course. The star is a label, not part of the command. The master list distinguishes the 50 core command families from supporting commands/options.

| Step | Command | What it does | Example |
| --- | --- | --- | --- |
| 1 | `sudo apt install cups cups-client cups-bsd printer-driver-cups-pdf` | Install the local PDF printing stack | `sudo apt install cups cups-client cups-bsd printer-driver-cups-pdf` |
| 2 | `sudo systemctl enable --now cups` | Start and enable CUPS | `sudo systemctl enable --now cups` |
| 3 | `lpstat -t *` | Inspect destinations and jobs | `lpstat -t` |
| 4 | `sudo cupsdisable PDF *` | Pause processing on the confirmed queue | `sudo cupsdisable PDF` |
| 5 | `lp -d PDF "$HOME/sam-print-1.txt" *` | Submit one job to the destination | `lp -d PDF "$HOME/sam-print-1.txt"` |
| 6 | `lpq -P PDF *` | Inspect pending jobs for that queue | `lpq -P PDF` |
| 7 | `cancel REPLACE_WITH_PENDING_JOB_ID *` | Cancel one recorded pending job | `cancel REPLACE_WITH_PENDING_JOB_ID` |
| 8 | `sudo cupsenable PDF *` | Resume processing | `sudo cupsenable PDF` |
| 9 | `ls -l "$HOME/PDF"` | Check the configured output location | `ls -l "$HOME/PDF"` |

When you'd use this: Three users submit jobs. Pause the destination so the queue can be observed without needing physical paper.
