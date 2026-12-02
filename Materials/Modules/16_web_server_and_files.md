# 16. Web Server and Shared Page Access

[Course index](README.md) · [Master command list](COMMANDS.md)

**Platform:** Ubuntu reference VM; Debian-family comparisons where stated.

**Lab status:** [TEST IN VM BEFORE CLASS] All procedures, expected behaviors, device/network assumptions and command examples in this lesson are untested on the intended classroom VM. Documentation review is not execution evidence.

## A. Lesson Preview

**In a nutshell:** Two members publish separate pages through a shared Ubuntu server and verify each other’s pages from another PC.

### Learning targets

1. Serve one small HTML/CSS page per group member.
2. Separate group editing permissions from public read access.
3. Verify a page over the network from another PC.

## B. Main Lesson

This lesson joins package/service work (08), accounts/groups (09), SSH (13) and firewall rules (14). Use nginx for the guided path. Ubuntu’s packaged default commonly serves `/var/www/html`; inspect the active site configuration before relying on that location.

Keep the private Lesson 09 folder separate from the public web directory. Only webteam members should edit the shared page directory, while the web worker needs read/traverse access. Public read access to these deliberately public, invented pages is different from granting everybody write access. Do not add the web worker to an editing group merely to bypass permissions.

Each member owns a separate named page and a small CSS file. Use set-group-ID symbolically so new files inherit webteam. Verify actual ownership with stat and permissions with ls. Reconnect SSH after membership changes. Do not serve secrets, private keys, backups or account files from the web root.

`install -d` creates the designated directory, `tee` writes supplied page text and `stat` inspects metadata. HTTP on port 80 is for this controlled classroom project, with no real credentials or personal information.

## C. Analogy and Use Case

A web directory is a public noticeboard with a restricted editing team. Visitors and nginx need to read the notices; they do not need permission to replace them.

**Use case:** Two members publish separate pages through a shared Ubuntu server and verify each other’s pages from another PC.

## D. Lesson Wrap-Up and FAQs

**What does HTTP 403 suggest?** Check the active site path and read/traverse permissions, then use the error log.

**Should nginx join webteam to edit pages?** No. The worker needs read/traverse access to these public sample pages; members handle editing.


**What if my environment differs?** Record the distribution, error and configuration. Use the stated VM route rather than assuming WSL, physical hardware and a VM behave identically.

**What evidence should I keep?** Save the actual command, relevant output and a short conclusion. Use invented data and redact credentials, private keys and unrelated personal information.

## E. Guided Drills and Evidence

[TEST IN VM BEFORE CLASS]

```bash
sudo apt install nginx
sudo systemctl enable --now nginx
sudo nginx -t
sudo install -d -o root -g webteam /var/www/html/webteam
sudo chmod u=rwx,g=rwx,o=rx,g+s /var/www/html/webteam
# Write only this dedicated member page; do not replace the default site.
echo '<!doctype html><link rel="stylesheet" href="labava.css"><h1>Labava page</h1>' | sudo -u labava tee /var/www/html/webteam/labava.html
echo 'body { font-family: sans-serif; color: navy; }' | sudo -u labava tee /var/www/html/webteam/labava.css
sudo chmod u=rw,g=rw,o=r /var/www/html/webteam/labava.html /var/www/html/webteam/labava.css
ls -l /var/www/html/webteam
stat /var/www/html/webteam/labava.html
curl --connect-timeout 5 http://127.0.0.1/webteam/labava.html
```

Repeat as labben with labben.html and labben.css. Confirm membership and use a fresh login. From another PC open `http://SERVER_IP/webteam/labava.html` and the second member’s page. Inspect the nginx access log for the matching request. A page opened as a local file is not evidence of the server route. Verify an unrelated account cannot edit this directory.

Apply the same explicit public-file modes to labben's two files. This keeps nginx read access independent of the creator's umask; it still grants write access only to the owner and webteam. Inspect the configured nginx worker account and confirm it is not a webteam member.

## F. Skill-Building Check

1. Is opening an HTML file locally a server test?
2. Should all users get write access to the web root?
3. Why distinguish this folder from /srv/webteam?

### Instructor answer guide

1. No. Request its HTTP URL from the client.
2. No. Restrict editing to the intended team.
3. The web directory serves public sample content; the earlier folder demonstrates private group-only access.

Check explanations, correct command order, actual observations and the learner’s ability to diagnose a changed input. Do not accept invented output as completed lab evidence.

## G. Command Cheatsheet

**Topic guide:** Two members publish separate pages through a shared Ubuntu server and verify each other’s pages from another PC. Use the commands in workflow order to identify the relevant system state and check your conclusion. Use Section E for prerequisites and the complete practice procedure.

[TEST IN VM BEFORE CLASS] A `*` after a command marks its first introduction in this course. The star is a label, not part of the command. The master list distinguishes the 50 core command families from supporting commands/options.

| Step | Command | What it does | Example |
| --- | --- | --- | --- |
| 1 | `sudo apt install nginx` | Prepare the chosen web server | `sudo apt install nginx` |
| 2 | `sudo systemctl enable --now nginx` | Start and enable it | `sudo systemctl enable --now nginx` |
| 3 | `sudo nginx -t *` | Validate its configuration | `sudo nginx -t` |
| 4 | `sudo install -d -o root -g webteam /var/www/html/webteam *` | Create the dedicated group directory | `sudo install -d -o root -g webteam /var/www/html/webteam` |
| 5 | `sudo chmod u=rwx,g=rwx,o=rx,g+s /var/www/html/webteam` | Permit group editing and public traversal/read | `sudo chmod u=rwx,g=rwx,o=rx,g+s /var/www/html/webteam` |
| 6 | `sudo -u labava tee /var/www/html/webteam/labava.html *` | Write supplied member-page text from stdin | `sudo -u labava tee /var/www/html/webteam/labava.html` |
| 7 | `sudo chmod u=rw,g=rw,o=r /var/www/html/webteam/labava.html /var/www/html/webteam/labava.css` | Give the public sample files read access independently of umask | `sudo chmod u=rw,g=rw,o=r /var/www/html/webteam/labava.html /var/www/html/webteam/labava.css` |
| 8 | `stat /var/www/html/webteam/labava.html *` | Inspect actual metadata | `stat /var/www/html/webteam/labava.html` |
| 9 | `curl http://SERVER_IP/webteam/labava.html` | Verify content from a second machine | `curl http://SERVER_IP/webteam/labava.html` |

When you'd use this: Two members publish separate pages through a shared Ubuntu server and verify each other’s pages from another PC.
