#!/usr/bin/env python
#
##############################################################################
### SABNZBD POST-PROCESSING SCRIPT                                         ###
#
# Move and rename comics according to Mylar's autoProcessComics.cfg
#
# NOTE: This script requires Python to be installed on your system.
##############################################################################

#module loading
import os
import sys
import autoProcessComics

comicrn_version = "1.01"

#the code.
# SABnzbd 5.2.0 stopped passing command-line arguments to scripts, so read its
# SAB_* environment variables (older SABnzbd versions set them too).
complete_dir = os.environ.get("SAB_COMPLETE_DIR")
if not complete_dir:
    print("SAB_COMPLETE_DIR is not set - is this being called from SABnzbd?")
    sys.exit(1)

sys.exit(autoProcessComics.processIssue(
    complete_dir,
    os.environ.get("SAB_FINAL_NAME"),
    os.environ.get("SAB_PP_STATUS", "0"),
    comicrn_version=comicrn_version))
