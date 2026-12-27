#!/usr/bin/env python3
"""Append compact bilingual, extra-research, and QR contact footer to README.md.

Runs right after metawka/expressive-profile renders the Material 3 Expressive Bento SVGs.
Idempotent via bounded HTML comment markers.
"""

from __future__ import annotations

from pathlib import Path

README = Path(__file__).resolve().parent.parent / "README.md"
START = "<!-- MATHMING_FOOTER:START -->"
END = "<!-- MATHMING_FOOTER:END -->"

FOOTER = f"""{START}
<br />

<div align="center">
  <sub>
    <a href="./README_zh.md"><strong>简体中文版</strong></a>
    &nbsp;·&nbsp;
    <a href="mailto:m320326102@sues.edu.cn">m320326102@sues.edu.cn</a>
    &nbsp;·&nbsp;
    <a href="mailto:mathMing66@outlook.com">mathMing66@outlook.com</a>
    &nbsp;·&nbsp;
    <a href="https://github.com/mathMing/mathMing/issues">Open an Issue</a>
  </sub>
  <br />
  <sub>
    More public projects:
    <a href="https://github.com/mathMing/MedFlow">MedFlow</a> ·
    <a href="https://github.com/mathMing/EDA-MUXI">EDA-MUXI</a> ·
    <a href="https://github.com/mathMing/net-pulse">net-pulse</a> ·
    <a href="https://github.com/mathMing/MissShift">MissShift</a> ·
    <a href="https://github.com/mathMing/HKS930">HKS930</a> ·
    <a href="https://github.com/mathMing/Protenix-RNA">Protenix-RNA</a>
  </sub>
</div>

<br />

<details>
  <summary align="center"><strong>WeChat &amp; Xiaohongshu (rednote) QR Codes</strong></summary>
  <br />
  <div align="center">
    <table>
      <tr>
        <td align="center">
          <img src="./assets/qr_wechat.jpg" width="180" alt="WeChat QR Code (Mingda Duan)" /><br />
          <sub><strong>WeChat</strong> · Mingda Duan</sub>
        </td>
        <td align="center">
          <img src="./assets/qr_xiaohongshu.jpg" width="180" alt="Xiaohongshu / rednote QR Code (42153621149)" /><br />
          <sub><strong>rednote / 小红书</strong> · ID: 42153621149</sub>
        </td>
      </tr>
    </table>
  </div>
</details>
{END}
"""


def main() -> int:
    text = README.read_text(encoding="utf-8")
    if START in text and END in text:
        before = text.split(START, 1)[0].rstrip()
        after = text.split(END, 1)[1].lstrip()
        updated = before + "\n\n" + FOOTER + ("\n" + after if after else "")
    else:
        updated = text.rstrip() + "\n\n" + FOOTER
    if updated != text:
        README.write_text(updated, encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
