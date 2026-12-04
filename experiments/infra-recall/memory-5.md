# R-107 · Running containers with least privilege, from memory

Written 2026-12-04 by Claude from memory, before fetching the source.

OWASP Docker Security Cheat Sheet
- DK1 Do not expose the Docker daemon socket (/var/run/docker.sock) to containers; access to it is equivalent to root on the host.
- DK2 Run containers as a non-root user (USER in the Dockerfile, or --user at run time); consider rootless mode.
- DK3 Drop all Linux capabilities and add back only those needed (--cap-drop all, --cap-add); never use --privileged.
- DK4 Prevent privilege escalation inside the container (--security-opt=no-new-privileges).
- DK5 Use a read-only root filesystem where possible, with tmpfs for writable paths; limit resources (memory, CPU, processes).
- DK6 Keep the host and Docker up to date; scan images for vulnerabilities.
