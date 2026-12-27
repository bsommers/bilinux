# Capture a QEMU screen privately

[Handbook](README.md) · [Desktop gallery](GALLERY.md) · [VM setup](../VM.md)

Use [capture-screen](../scripts/capture-screen) on the **virtualization host** to record one frame of the VM's graphical display. This works even with `-display none` when the VM has a graphical adapter. A serial console needs a text log instead. The tool uses Python 3 and a local QEMU human monitor (HMP) socket.

## Start a disposable guest

From the checkout root after [building the images](INSTALL.md#build-from-a-checkout), run the following in Bash. This example boots the amd64 Core installer without a disk or network. Keep the terminal open. The monitor grants control over the VM, so keep the socket inside a private directory.

```bash
lab=$(mktemp -d)
echo "$lab"
qemu-system-x86_64 -m 2048 -nic none -display none \
  -monitor "unix:$lab/monitor.sock,server=on,wait=off" \
  -cdrom "$PWD/out/bilinux-core-amd64.iso" &
vm_pid=$!
```

Wait for the screen of interest. For a VM already running with a dedicated Unix HMP socket, use its socket path instead. Run the capture process as the same host user as QEMU, with access to the same output directory. Disconnect any other client from that socket first.

## Save a frame

```bash
scripts/capture-screen "$lab/monitor.sock" "$lab/boot.ppm"
file "$lab/boot.ppm"
```

Success prints the absolute output path. View it locally with `feh "$lab/boot.ppm"` if available. Use a new filename for each capture. Review the image for usernames, network information and secrets before sharing.

The tool sends an absolute staging path to QEMU, waits for the monitor prompt to return and checks the binary PPM dimensions and pixel count. It publishes the file with owner-only permissions using a hard link in the destination directory. An existing file or symlink causes failure. Choose a local directory that already exists and supports hard links.

To stop **only the disposable guest above** from the same shell, run

```bash
kill "$vm_pid"
wait "$vm_pid"
```

For an installed guest, shut down through the guest OS to preserve work.

## Diagnose failures

- **Timeout** — Check that the socket serves HMP, that no other client occupies it and that QEMU is responsive. The default deadline is 15 seconds. Add `--timeout 30` to allow more time.
- **No frame** — Check the monitor error, the virtual display adapter and QEMU's permission to write to the output directory. The monitor path is independent of the SSH port.
- **Blank frame** — Boot may still be in progress. Wait and retry with a fresh name.

Run the offline protocol tests with `python3 -m unittest discover -s tests -p test_capture.py`. They mock the Unix monitor and include concurrent file creation, a disconnected monitor and a truncated image.
