#!/bin/sh

flet pack src/main.py -n "NXMessenger" -i "src/assets/icon.png" --product-name "NXMessenger" --file-description "Simple P2P messenger" --product-version "0.2.0" --file-version "0.2.0" --company-name "NXFORGE" --copyright "Copyright (C) 2026 NXFORGE" --bundle-id "org.nxforge.nxmessenger" --add-data "src/assets:assets" -y -v
