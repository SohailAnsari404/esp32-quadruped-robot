import os
import sys
import subprocess

# Ensure current working directory is in sys.path
sys.path.insert(0, os.path.abspath("."))

import scripts.section_frontmatter as sf
import scripts.section_ch1 as c1
import scripts.section_ch2 as c2
import scripts.section_ch3 as c3
import scripts.section_ch4 as c4
import scripts.section_ch5 as c5
import scripts.section_ch6 as c6
import scripts.section_backmatter as bm

print("Assembling Markdown document...")
full_md = (
    sf.get_frontmatter() + "\n" +
    c1.get_ch1() + "\n" +
    c2.get_ch2() + "\n" +
    c3.get_ch3() + "\n" +
    c4.get_ch4() + "\n" +
    c5.get_ch5() + "\n" +
    c6.get_ch6() + "\n" +
    bm.get_backmatter()
)

md_file = "PROJECT_REPORT_MAJOR.md"
with open(md_file, "w", encoding="utf-8") as f:
    f.write(full_md)

print(f"Markdown written to {md_file}. Total length: {len(full_md)} characters.")

docx_file = "PROJECT_REPORT_MAJOR.docx"
print(f"Compiling Markdown to DOCX via Pandoc...")
cmd_pandoc = [
    "pandoc",
    md_file,
    "-o", docx_file,
    "--toc-depth=3"
]
res_pandoc = subprocess.run(cmd_pandoc, capture_output=True, text=True)
if res_pandoc.returncode != 0:
    print("Pandoc Error:", res_pandoc.stderr)
else:
    print(f"DOCX created successfully: {docx_file}")

pdf_file = "PROJECT_REPORT_MAJOR.pdf"
print(f"Converting DOCX to PDF via LibreOffice...")
cmd_lo = [
    "libreoffice",
    "-env:UserInstallation=file:///tmp/lo_profile",
    "--headless",
    "--convert-to", "pdf",
    docx_file,
    "--outdir", "."
]
res_lo = subprocess.run(cmd_lo, capture_output=True, text=True)
if res_lo.returncode != 0:
    print("LibreOffice Error:", res_lo.stderr)
else:
    print(f"PDF created successfully: {pdf_file}")

if os.path.exists(pdf_file):
    res_pdfinfo = subprocess.run(["pdfinfo", pdf_file], capture_output=True, text=True)
    for line in res_pdfinfo.stdout.splitlines():
        if "Pages:" in line or "Page size:" in line or "File size:" in line:
            print(line)

