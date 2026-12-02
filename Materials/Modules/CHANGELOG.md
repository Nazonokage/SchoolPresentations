# Change Log

## Applied revision

- Preserved every original lesson and the earlier discussion outline in archive/, with a SHA-256 preservation record. MAPPING.md traces each source and the four newly authored lessons.
- Replaced the active sequence with 18 numbered A–G lessons. Removed the three standalone assessment/review lessons; their source files remain archived. Integrated the useful earlier practical into Lesson 05.
- Standardized the main workflow on Ubuntu/Debian, apt, systemctl and UFW. Rebuilt the questions and answer guides to match the current content; removed duplicate or ambiguous legacy questions and editorial leftovers.
- Added Section G to every lesson, with ordered steps, command purpose, example, topic guide and use case. Marked first introductions and combined every table in COMMANDS.md with teacher sign-off and blank dates.
- Selected exactly 50 core command families: 15 by 05, 32 by 11 and 50 by 17. Kept additional required setup/options/commands as supporting references. The middle target is approximate; no required backup/scheduling command was dropped to force a count.
- Kept Lesson 01 introductory. Made Lesson 02 theory-only with a short reference cheatsheet and consistent /etc wording.
- Put environment setup before commands in 03: WSL Ubuntu, VirtualBox Ubuntu, official Debian-family downloads, Ventoy, USB-erasure/Secure Boot notes, dynamic disk allocation, disk-space floors, coexistence test, ordered essential commands and screenshot-based preparation task.
- Reworked 04 around preserving a separate data filesystem, a second empty virtual disk, interactive fdisk, destructive-target verification, ext4, UUID/fstab validation and recovery. Clarified that ordinary WSL practice is not this partitioning lab; advanced WSL disk attachment exists but is outside scope.
- Replaced 05’s drill with mount/findmnt/df/inode and /proc-/sys evidence, spare-drive USB/DrvFs/case checks and a second-disk fallback. No physical formatting is part of class.
- Simplified 05's main evidence to a small index.html saved/read on the mounted drive, plus a readable terminal screenshot and one sentence. Added a mountpoint check before writing; browser preview is optional, with no web server required. Kept case/VFS checks as a short class follow-up.
- Added owned-process ps/top/kill work in 06 and corrected the web-server classification. Updated 07’s network commands and added labeled guide-only wireless references, including Windows profile behavior.
- Authored 08 package/service operations with verification; 09’s account/group exercise now uses identity → ownership → symbolic permission → numeric explanation, private-read denial, passwords, visudo, umask and the Windows SAM comparison.
- Rebuilt 10 around CUPS PDF, paused queues, three real job IDs, cancellation and actual output verification. Corrected lp -d versus lpq -P. Removed reliance on cancel -j and completed-history cleanup assumptions.
- Included cups-bsd so the required lpq command is installed, plus the local PDF-queue setup route. Added the SSH socket-activation check and an instructor rsyslog preparation route for real authentication-file evidence.
- Tightened denied-read testing so directory access does not obscure the file-mode result. Added explicit public web-file reads independent of umask, a complete timestamped backup script, lesson-specific analogies/FAQs and creation-before-entry command order.
- Combined backup and scheduling in 11: tar/rsync, restore elsewhere, diff, user cron, anacron/systemd timer/at comparisons, bounded retention preview/delete and missing-job diagnosis. Removed the older backup/scheduler alternatives from active teaching.
- Authored 12’s local → gateway → remote IP → DNS diagnostic workflow and 13’s bridged SSH, transfer, key and client-isolation work.
- Made 14 role-driven and UFW-first. SSH is allowed before activation; a separate console/snapshot iptables comparison installs acceptance rules before DROP, explains persistence and includes second-machine tests.
- Combined DNS/client resolution in 15, with a local-only single-zone BIND demo, resolver-manager caveats and validation before restart.
- Authored 16’s member HTML/CSS pages with webteam editing and public sample-page reads, without granting the web worker editing access.
- Replaced 17’s printing emphasis with bounded authorized SSH/HTTP captures tied to a symptom and service/log evidence.
- Replaced proposal-only 18 with a configured VM plus maintenance plan, individual accounts/pages/SSH, restricted inbound roles, proven restore, scheduled-run evidence and real authentication/access logs.

## Technical clarifications

- WSL is not used for the real storage/printing/server labs. Its advanced physical/VHD attachment capabilities are not falsely described as nonexistent.
- VirtualBox USB support and Extension Pack requirements vary with the installed version/controller. Verify matching versions and requirements instead of assuming every USB mode has identical prerequisites.
- Virtual-disk sizes are course allocation floors, not promises about every ISO’s installation requirements.
- Day-based find -mtime retention uses rounded ages; it is not an exact-to-the-minute deadline.
- CUPS queue names, PDF output directories, service aliases, resolver managers and log files must be inspected on the actual image. In particular, auth.log may require preparation of rsyslog; no fake log lines are acceptable.
- The separate iptables drill assumes a known clean snapshot and console recovery. It is not mixed into the continuing UFW policy.

## VM test register

Every operational command table in Lessons 01–18 is tagged [TEST IN VM BEFORE CLASS]. None is claimed executed. The following list specifies the untested teaching routes; retain the tag until actual results are recorded.

| Lesson | Untested procedure / required evidence |
| --- | --- |
| [01](01_networks.md) | [TEST IN VM BEFORE CLASS] Interface inventory and an instructor-supplied gateway ping; record actual replies/errors. |
| [02](02_linux_theory.md) | [TEST IN VM BEFORE CLASS] Reference-command interpretation only; uname, os-release and identity examples remain unexecuted. No terminal drill. |
| [03](03_setup_and_terminal.md) | [TEST IN VM BEFORE CLASS] WSL Ubuntu and VirtualBox installation/coexistence, selected ISO requirements, dynamic disk growth, Ventoy/Secure Boot, terminal drills and both-environment screenshot evidence. |
| [04](04_storage_and_mounts.md) | [TEST IN VM BEFORE CLASS] New empty second-disk identification, interactive fdisk, formatting only that partition, UUID/fstab, remount/reboot and recovery. |
| [05](05_vfs_and_devices.md) | [TEST IN VM BEFORE CLASS] Confirmed mount root and writable student location, index.html save/read, file-specific findmnt/df/inode screenshot, optional local browser preview, proc/sys and case follow-up, USB passthrough/DrvFs and second-disk fallback. |
| [06](06_processes_and_logs.md) | [TEST IN VM BEFORE CLASS] Owned sleep PID, ps/top, normal kill and the installed journal/log route. |
| [07](07_startup_and_configuration.md) | [TEST IN VM BEFORE CLASS] PID 1 and service/journal inspection. Wireless commands are guide-only, including the required real adapter and existing Windows profile. |
| [08](08_packages_and_services.md) | [TEST IN VM BEFORE CLASS] Package search/show/install/removal/upgrades, service state/enablement, SSH socket activation, actual versions/listeners and journal evidence. |
| [09](09_accounts_and_permissions.md) | [TEST IN VM BEFORE CLASS] Fresh accounts/passwords, both team writes, outsider denial/repair, private-file denial, symbolic/numeric modes, umask and snapshot-backed visudo. |
| [10](10_printing_with_pdf.md) | [TEST IN VM BEFORE CLASS] CUPS/PDF packages and local queue configuration, queue administration, three distinct sources/jobs, cancellation, resumed output and backend/permission variations. |
| [11](11_backup_and_scheduling.md) | [TEST IN VM BEFORE CLASS] Complete tar script, separate restore/diff, rsync, real user-cron execution/logs, bounded retention, at daemon and optional timer/anacron comparisons. |
| [12](12_ip_troubleshooting.md) | [TEST IN VM BEFORE CLASS] Actual local address/subnet, route/gateway, approved remote IP, DNS/resolver manager, listener and traceroute evidence. |
| [13](13_ssh_remote_admin.md) | [TEST IN VM BEFORE CLASS] Bridged/alternate-network reachability and isolation, server/socket, host fingerprint, another-PC SSH/SCP/SFTP, client keys and authorized_keys modes. |
| [14](14_firewall_roles.md) | [TEST IN VM BEFORE CLASS] Existing UFW rules, SSH-before-enable, HTTP, deletion, IPv4/IPv6/reboot and second-PC nc/curl. Separate clean-snapshot console iptables ordering/recovery. |
| [15](15_dns_and_resolvers.md) | [TEST IN VM BEFORE CLASS] Hosts overrides, managed resolver, direct queries and isolated loopback BIND package/configuration/zone/unit validation and answers. |
| [16](16_web_server_and_files.md) | [TEST IN VM BEFORE CLASS] Actual nginx site/worker, group editing, explicit public read modes independent of umask, both HTML/CSS pages, outsider denial and another-PC HTTP/access logs. |
| [17](17_traffic_diagnosis.md) | [TEST IN VM BEFORE CLASS] Installed tcpdump, actual interface/client filter, bounded capture during SSH/HTTP, optional Wireshark display and symptom/log correlation. |
| [18](18_server_project.md) | [TEST IN VM BEFORE CLASS] All member workflows, complete policy, served-page tar restore/diff, adapted cron script actual run, rsyslog/auth.log preparation and real login/access events, VM handoff and maintenance plan. |

Additional tagged dependencies to test: WSL installation/WSL 2 with VirtualBox on the same laptop; host policy/virtualization; ISO and Ventoy/Secure Boot boot paths; actual disk capacity and target selection; UUID mounts after reboot; USB passthrough and case behavior; service/systemd availability in each environment; CUPS PDF destination/output/permissions and pending-job cancellation; real scheduled execution, retention and user-manager behavior; bridged addresses and wireless client isolation/hotspot alternatives; SSH fingerprints/keys; UFW rules and IPv6/reboot behavior; the console-only iptables comparison; resolver ownership and loopback BIND demo; nginx filesystem access and member pages; bounded packet capture; authentication/access-log creation; and the complete configured-VM handoff.

The wireless section in 07 additionally carries [GUIDE ONLY - not demoed]. The BIND section in 15 additionally carries [DEMO ONLY]. These labels do not imply execution.

## Authoring verification

Static checks only: 18 active lesson files, seven required sections per lesson, command-table/master-list equality, first-introduction markers, 50 distinct core families, source/archive mapping, preserved hashes, local links and removal of prohibited active terminology. No VM execution result is implied.

## Documentation references

[WSL installation](https://learn.microsoft.com/en-us/windows/wsl/install) · [WSL disk attachment limits](https://learn.microsoft.com/en-us/windows/wsl/wsl2-mount-disk) · [VirtualBox documentation](https://www.virtualbox.org/wiki/Documentation) · [Ventoy setup](https://www.ventoy.net/en/doc_start.html) · [CUPS printing options](https://www.cups.org/doc/options.html) · [CUPS cancel](https://www.cups.org/doc/man-cancel.html) · [Debian printing](https://wiki.debian.org/SystemPrinting) · [Ubuntu firewall](https://documentation.ubuntu.com/server/how-to/security/firewalls/) · [Ubuntu OpenSSH](https://documentation.ubuntu.com/server/how-to/security/openssh-server/).

Documentation was consulted for the platform/command corrections. It does not substitute for a test in the intended VM.
