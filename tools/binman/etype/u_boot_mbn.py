# SPDX-License-Identifier: GPL-2.0+
# Copyright (c) 2025 Linaro Ltd
# Authored by Casey Connolly <casey.connolly@linaro.org>
#
# Entry-type module for 'u-boot.mbn'
#

from binman.entry import Entry
from binman.etype.blob import Entry_blob
from u_boot_pylib import tout
from u_boot_pylib import tools
from binman.btool.mkmbn import Bintoolmkmbn

"""
Casey TODO:

* move qcom-binman.dts back to arch/arm/dts and figure out how to make it build...
* set CONFIG_BINMAN_DTB in qcom_defconfig
* update docs

"""

class Entry_u_boot_mbn(Entry_blob):
    """U-Boot Qualcomm signed MBN ELF image

    This is an ELF file with custom program headers containing Qualcomm
    specific hashes, signatures and other metadata. It contains the
    u-boot.bin image.
    """
    mkmbn: Bintoolmkmbn
    def __init__(self, section, etype, node):
        super().__init__(section, etype, node)

    def ObtainContents(self):
        self._pathname = tools.get_input_filename('u-boot.bin')
        res = self.mkmbn.run(self._pathname)
        if res is None:
            self.Raise('mkmbn not found or failed!')
        # Exit code 61 (ENODATA) indicates that an MBN file can't be built
        # for this board. This is non-fatal since it may not be required.
        # however we print the stderr which indicates how to add MBN support
        # if it is actually needed for this platform.
        if res.return_code == 61:
            print(res.stderr, end='')
        elif res.return_code != 0:
            self.Raise(f"mkmbn failed: \n========\n{res.stderr}=======")
        return self.ReadBlobContents()

    def GetDefaultFilename(self):
        return 'u-boot.mbn'

    def AddBintools(self, btools):
        self.mkmbn = self.AddBintool(btools, 'mkmbn')
