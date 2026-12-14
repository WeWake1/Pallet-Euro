#!/usr/bin/env bash
# Downloads the typefaces of the logo type study (tools/brand/final.py) into tools/brand/fonts/, which git ignores.
# Why not commit them: the repo is public, and the ITF Free Font License (Fontshare: Switzer) forbids making the font
# files available on "publicly accessible servers ... repository". Only the logo outlines made with the fonts are
# committed; the licence allows that ("You may use the Font Software to create logos, wordmarks ... Logos and
# wordmarks created using the Font Software may be registered as trademarks", FFL 2.0, section 01).
# The Google Fonts files are SIL Open Font Licence 1.1 (logo use and redistribution allowed).
# Run from the repo root on either machine:  bash tools/brand/fetch_fonts.sh
set -euo pipefail
dir="tools/brand/fonts"
mkdir -p "$dir"
gf="https://raw.githubusercontent.com/google/fonts/main/ofl"
get() { # <url> <file>
  [ -s "$dir/$2" ] && return 0
  curl -sSfL --max-time 120 "$1" -o "$dir/$2" && echo "got $2"
}
get "$gf/ibmplexsans/IBMPlexSans%5Bwdth,wght%5D.ttf" "IBMPlexSans[wdth,wght].ttf"
get "$gf/schibstedgrotesk/SchibstedGrotesk%5Bwght%5D.ttf" "SchibstedGrotesk[wght].ttf"
get "$gf/zalandosansexpanded/ZalandoSansExpanded%5Bwght%5D.ttf" "ZalandoSansExpanded[wght].ttf"
get "$gf/zalandosans/ZalandoSans%5Bwdth,wght%5D.ttf" "ZalandoSans[wdth,wght].ttf"
get "$gf/monasans/MonaSans%5Bwdth,wght%5D.ttf" "MonaSans[wdth,wght].ttf"
get "$gf/hubotsans/HubotSans%5Bwdth,wght%5D.ttf" "HubotSans[wdth,wght].ttf"
get "$gf/hankengrotesk/HankenGrotesk%5Bwght%5D.ttf" "HankenGrotesk[wght].ttf"
get "$gf/instrumentsans/InstrumentSans%5Bwdth,wght%5D.ttf" "InstrumentSans[wdth,wght].ttf"
get "$gf/funneldisplay/FunnelDisplay%5Bwght%5D.ttf" "FunnelDisplay[wght].ttf"
get "$gf/familjengrotesk/FamiljenGrotesk%5Bwght%5D.ttf" "FamiljenGrotesk[wght].ttf"
get "$gf/chivo/Chivo%5Bwght%5D.ttf" "Chivo[wght].ttf"
get "$gf/publicsans/PublicSans%5Bwght%5D.ttf" "PublicSans[wght].ttf"
get "$gf/sofiasans/SofiaSans%5Bwght%5D.ttf" "SofiaSans[wght].ttf"
get "$gf/rethinksans/RethinkSans%5Bwght%5D.ttf" "RethinkSans[wght].ttf"
for w in Medium SemiBold Bold; do get "$gf/barlow/Barlow-$w.ttf" "Barlow-$w.ttf"; done
# Fontshare (Indian Type Foundry), ITF Free Font License 2.0: the official static OTFs, unmodified
if [ ! -s "$dir/Switzer-Semibold.otf" ]; then
  tmp="$(mktemp -d)"
  curl -sSfL --max-time 120 "https://api.fontshare.com/v2/fonts/download/switzer" -o "$tmp/switzer.zip"
  unzip -q -o "$tmp/switzer.zip" -d "$tmp"
  cp "$tmp"/Switzer_Complete/Fonts/OTF/Switzer-{Regular,Medium,Semibold,Bold}.otf "$dir/"
  cp "$tmp"/Switzer_Complete/License/FFL.txt "$dir/Switzer-FFL.txt"
  rm -rf "$tmp"
  echo "got Switzer"
fi
ls "$dir"
