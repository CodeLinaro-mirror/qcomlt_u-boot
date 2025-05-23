# SPDX-License-Identifier: GPL-2.0+
#
# (C) Copyright 2015 Mateusz Kulikowski <mateusz.kulikowski@gmail.com>

obj-y += board.o
obj-$(CONFIG_EFI_HAVE_CAPSULE_SUPPORT) += capsule_update.o
obj-$(CONFIG_OF_LIVE) += of_fixup.o

# default_dt := $(if $(DEVICE_TREE),$(DEVICE_TREE),$(CONFIG_DEFAULT_DEVICE_TREE))
# CONFIG_SYS_CPU ?= $(shell echo $(default_dt) | grep -Po '(?<=qcom/)\w+(?=-)' )

# # Create Qualcomm signed elf images
# CMD_MKMBN = $(srctree)/tools/qcom/mkmbn/mkmbn.py
# quiet_cmd_mkmbn = MBN     $@
#       cmd_mkmbn = $(CMD_MKMBN) $<

# u-boot.mbn: u-boot.bin
# 	$(call if_changed,mkmbn)
