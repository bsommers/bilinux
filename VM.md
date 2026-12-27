# bilinux VM lab

Use three separate tests. Only a boot from the actual ISO checks the boot menu, installer and installed system. These are follow-up lab runs. See the [test plan](docs/TESTING.md) for automated checks.

## 1. Check package combinations with lin-devvm

On a Linux host with KVM and session libvirt, follow [lin-devvm prerequisites](https://github.com/bsommers/lin-devvm/tree/249fe60aafdc034b64cf1a6cac474ad76c1daa7c). Start in a fresh directory.

```bash
git clone https://github.com/bsommers/lin-devvm.git
cd lin-devvm
git checkout --detach 249fe60aafdc034b64cf1a6cac474ad76c1daa7c
export GUEST=debian ROLE=dev VM_NAME=bilinux-deb13-lab WEB=0
./provision.sh
./vm.sh wait
./vm.sh ssh 'cat /etc/os-release && sudo apt-get update && apt-get -s install enlightenment wmaker i3-wm sway'
./vm.sh stop
```

This checks dependency resolution against a Debian 13 cloud image already modified by the dev role. Next, generate an external role from the same package lists as the ISO and set `ROLE_DIRS` to its absolute parent directory and `EXTRA_ROLES=bilinux` for a new guest. Compare installed versions with the ISO installation. For unattended coding use a separate VM with `ROLE=ai` and test that `./vm.sh ssh --agent` cannot use sudo or read the developer's home. See [role lookup](https://github.com/bsommers/lin-devvm/blob/249fe60aafdc034b64cf1a6cac474ad76c1daa7c/config.env) and [guest commands](https://github.com/bsommers/lin-devvm/blob/249fe60aafdc034b64cf1a6cac474ad76c1daa7c/vm.sh).

## 2. Install on a blank QEMU disk

In a graphical Bash session set `ISO` to the image path. Use a new disk for every profile and firmware combination. The network installer needs outbound access to the Debian mirror. This example uses user networking without inbound port forwarding.

```bash
: "${ISO:?Set ISO to the bilinux image path}"
lab=$(mktemp -d)
echo "$lab"
qemu-img create -f qcow2 "$lab/system.qcow2" 64G
vm=(qemu-system-x86_64 -machine q35,accel=kvm:tcg -m 4096 -smp 4
    -drive "file=$lab/system.qcow2,format=qcow2,if=virtio"
    -nic user,model=virtio-net-pci -vga virtio)
if [[ ${UEFI:-0} == 1 ]]; then
    cp /usr/share/OVMF/OVMF_VARS_4M.fd "$lab/vars.fd"
    vm+=(-drive if=pflash,format=raw,readonly=on,file=/usr/share/OVMF/OVMF_CODE_4M.fd
         -drive "if=pflash,format=raw,file=$lab/vars.fd")
fi
"${vm[@]}" -cdrom "$ISO" -boot once=d -no-reboot
```

Complete the installer on the guest's virtual disk. After QEMU exits, run `"${vm[@]}"` in the same shell to boot without media. Repeat the entire block with `UEFI=1` for plain UEFI using Debian/Ubuntu OVMF paths. [QEMU](https://www.qemu.org/docs/master/system/invocation.html) falls back to slow software emulation if KVM is unavailable. Secure Boot requires separate signed-media testing.

Record the ISO hash, firmware, accelerator, mirror, installation time, disk usage and `dpkg-query -W` output. Require two successful disk boots, working networking, login and logout from each promised session, and a successful compile and Python virtual environment test. Run GPU workloads separately on physical NVIDIA and AMD machines.

## 3. Run isolated coding experiments in cvm

The installed `cvm --help` identifies Code Virtual Machine 1.3.0. Its top-level help documents agent backends and snapshots but no ISO import. The public [bsommers/cvm endpoint](https://api.github.com/repos/bsommers/cvm) returned 404 without authentication. Confirm the source and image interface before planning a native bilinux backend.

On a KVM host with cvm configured, try the following with a fresh name. The agent run may incur API charges.

```bash
cvm spinup --name bilinux-probe --backend kvm --agent codex --os linux
cvm start bilinux-probe
cvm run bilinux-probe "Report /etc/os-release and installed compiler versions without installing anything."
cvm stop bilinux-probe
```

Compare the report with the installed ISO. Record any differences as properties of the cvm guest. Keep credentials, signing keys and private datasets out of agent inputs and exported images.
