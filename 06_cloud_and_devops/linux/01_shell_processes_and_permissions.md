# Linux and shell reference

Commands here are for a disposable Linux VM/container or your own terminal, not administrative changes to a shared host. macOS has BSD utilities; Linux-specific commands such as ss, systemctl and /proc may be absent on macOS.

| Area | Mental model | Read-only inspection |
|---|---|---|
| Filesystem | Absolute path starts at /; relative path uses cwd | pwd, ls -la, df -h, du -sh . |
| Permissions | Owner/group/other; r=4, w=2, x=1 | id, ls -l |
| Processes | PID, parent PID, exit status, signals | ps -ef, top |
| Services | A supervisor manages lifecycle and restarts | systemctl status SERVICE (Linux/systemd) |
| Network | Listening socket binds address and port | ss -lnt (Linux), lsof -nP -iTCP -sTCP:LISTEN (macOS) |
| Logs | stdout/stderr or service logging | journalctl -u SERVICE (Linux/systemd) |

Directory execute means traversal, not execution of its files. Read and write permissions are distinct. Prefer least privilege; chmod 777 is not a debugging strategy. A process may continue running after a shell exits; signals request actions, and graceful shutdown lets the process clean up. SIGTERM is normally a termination request; SIGKILL cannot be handled. Do not send signals to unrelated processes.

Shell: quote expansions, use explicit working directories, check exit status and avoid evaluating untrusted input. A pipeline connects stdout to stdin; stderr is separate. Bash pipefail makes a pipeline fail if a component fails. set -e has contextual exceptions, so explicitly check important failures. Environment variables are inherited by children, not magically persisted between independent shells. Do not print secrets.

Run [local shell lab](02_shell_lab.sh) with bash. It touches only its temporary directory.
