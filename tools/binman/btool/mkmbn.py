# SPDX-License-Identifier: GPL-2.0+
# Copyright 2025, Linaro Ltd.
#
"""Bintool implementation for mkmbn"""

from binman import bintool
from u_boot_pylib.command import CommandResult

class Bintoolmkmbn(bintool.Bintool):
    """Qualcomm MBN generator for U-Boot
    """
    def __init__(self, name):
        super().__init__(name, 'Generate MBN (signed ELF) image for U-Boot')

    # pylint: disable=R0913
    def run(self, infile: str) -> CommandResult:
        """Run mkmbn.py
        """
        args = [infile]
        return self.run_cmd_result(*args, raise_on_error=False)


    def get_path(self):
        path = super().get_path()
        print(f"mkmbn tool path: {path}")
        return path


    def fetch(self, method):
        print("mkmbn fetch called!")
        return True
