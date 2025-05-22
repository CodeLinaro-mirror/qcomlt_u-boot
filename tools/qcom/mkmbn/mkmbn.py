#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-only
# Copyright (C) 2024 Stephan Gerhold
# Copyright (C) 2025 Casey Connolly
from __future__ import annotations

import argparse
from pathlib import Path

from elf import Elf, Phdr
import hashseg

verbose = False


def log(*args, **kwargs):
    if verbose:
        print(args, kwargs)


boards: dict[bytes, int] = {
    # Exact matches for boards, these are preferred
    b"qcom,qcs6490-rb3gen2\0": 0x9FC00000,
    b"qcom,qcs9100-ride-r3\0": 0xAF000000,  # Dragonwing IQ9
    b"qcom,qcs8300-ride\0": 0xAF000000,  # Dragonwing IQ8
    b"qcom,qcs615-ride\0": 0x9FC00000,  # Dragonwing IQ6
    # Fallback/generic matches since most boards for a platform will
    # use the same load address
    b"qcom,qcm6490\0": 0x9FC00000,  # rb3gen2, rubikpi3
    b"qcom,qcs9100\0": 0xAF000000,  # Dragonwing IQ9
    b"qcom,qcs8300\0": 0xAF000000,  # Dragonwing IQ8
    b"qcom,qcs615\0": 0x9FC00000,  # Dragonwing IQ6
    b"qcom,ipq9574\0": 0x4A240000,
}

parser = argparse.ArgumentParser(
    description="""
	Create a signed Qualcomm "uefi" ELF image
"""
)
parser.register("type", "hex", lambda s: int(s, 16))
parser.add_argument(
    "-o", "--output", type=Path, default="u-boot.mbn", help="Output file"
)
parser.add_argument(
    "-v", dest="verbose", action="store_true", default=False, help="Verbose"
)
parser.add_argument(
    "bin", type=argparse.FileType("rb"), help="Binary to embed (e.g. u-boot.bin)"
)
args = parser.parse_args()

elf = Elf()

data: bytes = args.bin.read()

# dtb is at the end, so find the last match
dtb_off = 0
off = 0
while True:
    off = data.find(b"\xd0\x0d\xfe\xed", dtb_off + 1)
    if off == -1:
        break
    dtb_off = off

if not dtb_off:
    print("Couldn't find DTB in provided binary!")
    exit(1)

log(f"Found FDT at {dtb_off:#x}")

loadaddr = 0

for match, addr in boards.items():
    if data.find(match, dtb_off) != -1:
        loadaddr = addr
        break

if not loadaddr:
    print(
        "Couldn't find any known board, please updates the boards table with the"
        " compatible and load address for this board."
    )
    exit(1)

log(f"Detected board {match.decode('UTF-8')} with load address {loadaddr:#x}")

elf.phdrs.append(Phdr.from_bin(data, loadaddr))
elf.ehdr.e_entry = loadaddr
elf.update()

# QLI boards use v6 sw_id is "aboot"
hashseg.generate(elf, 6, 0x09)
# print(f"after: {elf}")

with open(args.output, "wb") as f:
    elf.save(f)

log(f"Built signed MBN: {args.output.resolve()}")
