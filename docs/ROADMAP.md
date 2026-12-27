# Delivery and verification

The first integration target is a pair of Debian 13 virtual workstations that can rerun a small experiment. A passing boot probe is enough to begin testing the two package lists independently. A release also needs both lists installed together on fresh disks.

```mermaid
flowchart LR
    F[Foundation] --> W[Workstation]
    F --> R[Research]
    F --> H[Hardware inventory]
    F --> P[Packaging and provenance]
    W --> I[Fresh installs and upgrades]
    R --> I
    I --> G[GPU qualification]
    H --> G
    I --> C[Release candidate]
    G --> C
    P --> C
```

| Work | Exit evidence |
| --- | --- |
| Foundation | Clean build, four payload checks, BIOS and UEFI installer markers, SSH baseline on both CPU families. Investigate firmware-specific failures separately. |
| Workstation | [Session checks](WORKSTATION.md), interactive logins and logouts on fresh homes, networking, suspend and recovery. Test hardware graphics separately from virtual displays. |
| Research | [CPU workload checks](RESEARCH.md), pinned project environments, numerical comparisons, rootless container build and matched Kubernetes client. |
| Integration | Four blank disks, one per profile and architecture. Install from ISO, eject media, reboot, capture package versions, apply updates and repeat. Compare Core and Research session behavior. |
| Hardware | [GPU matrix](../BASES.md), same data and seeds before and after a driver update, verified device placement. Explicitly exclude untested hardware from support claims. |
| Release | Compare time to first passing notebook with stock Debian. Review redistribution rights, authenticate source metadata, sign outputs, publish recovery instructions and prove a clean rebuild. |

## Keeping parallel work independent

Workstation owns the Core list and session tests. Research owns the additive list and workload tests. Both use the same base package and installer builder. Rebuild both profiles after Core changes. Serialize APT transactions within each guest, and use separate disks for destructive installer tests. Keep agent credentials, experiment data and machine-specific VM settings outside public artifacts.

Record the commit, image digest, architecture, firmware, package versions, commands and failures for each run. If dependency resolution changes, capture the APT transaction and rerun on a fresh guest before changing the supported baseline.

## Milestones

- **0.2.0** established the graphical workstation and dual-architecture VM lab.
- **0.3.0** delivers the [Research workstation](RELEASE-0.3.0.md), packaged CPU exercises, environment comparison and optional Julia and Goose installation.
- **0.3.1** adds the optional [Orbit, Prism and Synapse desktop collection](BRAND.md#desktop-collection) for i3 and Sway.
- **0.4.0** targets infrastructure qualification. Test a rootless build and run, separate Docker and containerd hosts, and a version-matched Kubernetes lab with restricted K9s access. Current version checks establish client presence only.
- Live media, hardware acceleration, recovery drills and signed distribution remain separate release work.
