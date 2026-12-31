#!/bin/bash
# disk.sh: one ext4 disk for every kernel (python:3.12, which has git, with a git project and the agent), the kernels, and Firecracker
set -euxo pipefail
cd ~; mkdir -p kb; cd kb; musl-gcc -static -O2 -o agent ~/ship/agent.c -idirafter /usr/include -idirafter /usr/include/x86_64-linux-gnu
printf 'FROM docker.io/library/python:3.12\nRUN python3 -m compileall -q /usr/local/lib/python3.12 || true\nRUN cp -r /usr/local/lib/python3.12 /project && cd /project && git config --system --add safe.directory "*" && git init -q && git config core.checkStat minimal && git config core.trustctime false && git add -A . && git -c user.name=a -c user.email=a@example.com commit -qm first && echo "# x" >> os.py\nCOPY agent /agent\n' > Containerfile
podman build -q -t localhost/kb . ; c=$(podman create localhost/kb); podman export $c -o root.tar; podman rm $c
sudo rm -r root 2>/dev/null || true; mkdir root; sudo tar -C root -xf root.tar; truncate -s 3G disk.ext4; sudo mkfs.ext4 -q -F -d root disk.ext4; sudo chown ubuntu disk.ext4
curl -fsSL -o bloody https://github.com/Ataraxy-Labs/bloodykernel/releases/download/v0.1.1/bloodykernel; sha256sum bloody
curl -fsSo linux61 https://s3.amazonaws.com/spec.ccfc.min/firecracker-ci/v1.15/x86_64/vmlinux-6.1.155
cp $(ls /mnt/fcvm-btrfs/kernels/vmlinux-default-*x86_64*.bin | tail -1) linux7; ls -la bloody linux61 linux7
ls /mnt/fcvm-btrfs/firecracker* ~/.local/share/fcvm 2>/dev/null | head; echo DISK_DONE
