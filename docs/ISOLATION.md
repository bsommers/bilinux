# Should bilinux isolate every process?

Research spike · 31 December 2026 · Design proposal for the Debian 13 Research workstation

**Qubes OS is the closest desktop match.** It lets you put work, personal browsing and unknown documents in different Xen virtual machines called qubes. Windows can appear together on one desktop. Multiple programs can share a qube, so a compromised program can still reach data available to its peers there. A disposable qube lets you discard the environment after a task. [Qubes OS introduction](https://doc.qubes-os.org/en/latest/introduction/intro.html)

**Recommendation for bilinux** — Start with an opt-in, offline job in rootless Podman. Keep a disposable VM option for code from unknown sources. Leave the desktop and installer defaults alone until the experiment passes on amd64 and arm64. This report evaluates designs. It makes no claim that bilinux currently enforces these boundaries.

## What should be separate?

Imagine opening a collaborator's notebook. You want its Python kernel and worker processes to read one dataset and produce a plot. They have no reason to see your SSH agent, browser profile, other projects or cluster credentials. Giving each worker a separate container while mounting your whole home directory into all of them would defeat the purpose.

A process normally has its own address space. Programs running as the same user can still have permission to open the same files and sockets. The useful question is which resources a task can reach, including through helpers. Put the kernel and its workers together. Keep the credential holder and the decision to export results outside. Treat the plot and any generated HTML as untrusted even after the job exits.

| Model | What shares the boundary? | What bilinux can learn |
| --- | --- | --- |
| [FreeBSD jails](https://docs.freebsd.org/en/books/handbook/jails/) | One service or an entire userland can live in a jail. Jails share the host kernel. | Give each service a narrow filesystem and network view. Native jails require FreeBSD. |
| [OpenBSD pledge](https://man.openbsd.org/pledge.2) and [unveil](https://man.openbsd.org/unveil.2) | A cooperating program limits its own operations and visible paths. | A parser can shed privileges after initialization. This requires application work and does not automatically cover every binary. |
| [Android application sandbox](https://source.android.com/docs/security/app-sandbox) | Linux identities and mandatory policy separate applications. An app can have several processes. | Give independent applications distinct identities. Desktop tools expecting a shared home would need explicit file exchange. |
| [Chromium Site Isolation](https://www.chromium.org/Home/chromium-security/site-isolation/) | The browser separates sites into sandboxed renderer processes and mediates access. | Keep sensitive decisions in a small trusted component. This protects a specific application. |
| [Flatpak](https://docs.flatpak.org/en/latest/sandbox-permissions.html) | The application and its helpers share a sandbox. Portals can grant selected resources. | Trial a document viewer on Sway. Audit home, X11, device and bus permissions. Test i3 separately because display access differs. |
| [Debian systemd service controls](https://manpages.debian.org/trixie/systemd/systemd.exec.5.en.html) | Restrictions apply to a service and its children. | For a known system service, trial ProtectHome, ProtectSystem, PrivateTmp and NoNewPrivileges. Verify effective settings and startup. Some namespace controls have prerequisites in user units. |
| [Rootless Podman](https://docs.podman.io/en/latest/markdown/podman-run.1.html) | Processes in a container share its mounts and namespaces. They still use the Linux host kernel. | Reuse the Research profile for bounded batch workloads. Rootless operation alone cannot protect a directory deliberately mounted into the job. |

## Proposed experiment

Use a packaged CPU exercise with a known numerical result. Begin with a noninteractive batch run so no browser, Jupyter server token or desktop socket needs to cross the boundary. The [current rootless probe](../qa/rootless) tests a static executable. It does not establish isolation for a notebook.

1. **Prepare** a reviewed, digest-pinned local image with the required packages. Separate dependency fetching from execution. Copy only the chosen inputs into a clean staging directory. Reject symlinks and special files. Use synthetic data and dummy credentials for testing.
2. **Run** as an ordinary user with no pulls, networking, added devices or host sockets. Drop all capabilities, prevent privilege escalation and use a read-only root filesystem. Mount inputs read-only. Provide bounded temporary space and a new empty output directory per run. Set and verify memory, CPU and process limits. Stop if a required restriction cannot be applied.
3. **Export** only expected regular files after the job stops. Refuse links, unexpected paths and oversized output. Never run generated scripts automatically. Destroy the container and staging area after collecting evidence, including on failure.
4. **Escalate isolation** for unknown code. Use a disposable VM with a separate kernel, no shared home, clipboard, agent forwarding, network or device passthrough. Transfer only reviewed inputs and outputs. Discard the overlay. A VM still depends on its hypervisor and any enabled integration channels.

### Decision criteria

| Check | Required evidence |
| --- | --- |
| Useful work | Same seed, input digest and accepted numerical tolerance as the native run. Verify worker subprocesses also work. |
| Separation | A harmless fixture can read the selected input and write output. It cannot change the input, read a sibling project's canary, use the SSH agent or reach a controlled network listener. Confirm the control fixtures work outside the sandbox first. |
| Failure handling | Exercise timeout, a failed worker and rejected output. Check that no running job, stale mount or previous output is visible to the next run. |
| Cost | On each architecture compare native, rootless and VM runs. Record cold startup, five warm runs, peak memory, disk growth and cleanup time. Report hardware and acceleration separately. |

Reject the pilot if any forbidden operation succeeds or a required check is inconclusive. If only the workload fails, identify the smallest missing permission and retest. Do not silently fall back to running on the host. Keep GPU access, interactive notebooks and online package installation out of the initial claim because each adds a separate data path.

The [bilinux build](ARCHITECTURE.md) can keep this experiment in Research without changing Core. A Qubes-style desktop would also need trusted window identity, controlled clipboard and file transfer, VM lifecycle management and hardware qualification. Revisit that larger design if users need to keep several mutually distrustful interactive environments open at once.
