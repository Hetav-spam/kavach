"""Generate the 10 fictional sample documents (4 scans) into apps/api/samples/.

All people, numbers and the company "Orion BPO Services Pvt Ltd" are invented for the demo.
Scans are rendered as images (slightly rotated, with noise) and saved as image-only files so OCR is required.
Run: python scripts/make_samples.py (also runs automatically on first start if samples/ is empty)
"""
from __future__ import annotations

import io
import random
from pathlib import Path

import fitz
from docx import Document
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = Path(__file__).resolve().parents[1] / "samples"
COMPANY = "Orion BPO Services Pvt Ltd (fictional)"
ADDRESS = "4th Floor, Sample Tower, SG Highway, Ahmedabad 380054"
random.seed(42)


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    for name in (["DejaVuSerif-Bold.ttf", "DejaVuSans-Bold.ttf"] if bold else ["DejaVuSerif.ttf", "DejaVuSans.ttf"]):
        for base in ("/usr/share/fonts/truetype/dejavu/", "/Library/Fonts/", ""):
            try:
                return ImageFont.truetype(base + name, size)
            except OSError:
                continue
    return ImageFont.load_default(size=size)


def scan_image(title: str, lines: list[str], size=(1700, 2200)) -> Image.Image:
    img = Image.new("L", size, 246)
    d = ImageDraw.Draw(img)
    d.text((120, 110), COMPANY, font=font(44, True), fill=25)
    d.text((120, 170), ADDRESS, font=font(26), fill=60)
    d.line((120, 220, size[0] - 120, 220), fill=60, width=3)
    d.text((120, 270), title, font=font(46, True), fill=20)
    y = 370
    for line in lines:
        d.text((120, y), line, font=font(32), fill=30)
        y += 54 if line else 30
    # make it look scanned: noise, blur, slight rotation
    px = img.load()
    for _ in range(26000):
        x, yy = random.randrange(size[0]), random.randrange(size[1])
        px[x, yy] = random.choice((80, 120, 200))
    img = img.filter(ImageFilter.GaussianBlur(0.7)).rotate(random.uniform(-1.2, 1.2), fillcolor=235, expand=False)
    return img


def save_scan_pdf(name: str, pages: list[Image.Image]) -> None:
    doc = fitz.open()
    for im in pages:
        buf = io.BytesIO()
        im.convert("RGB").save(buf, format="JPEG", quality=70)
        page = doc.new_page(width=595, height=842)
        page.insert_image(page.rect, stream=buf.getvalue())
    doc.save(OUT / name)


def text_pdf(name: str, title: str, lines: list[str]) -> None:
    doc = fitz.open()
    page = doc.new_page(width=595, height=842)
    page.insert_text((50, 60), COMPANY, fontsize=14, fontname="hebo")
    page.insert_text((50, 78), ADDRESS, fontsize=9)
    page.draw_line((50, 88), (545, 88))
    page.insert_text((50, 120), title, fontsize=16, fontname="hebo")
    y = 150
    for line in lines:
        page.insert_text((50, y), line, fontsize=11)
        y += 18 if line else 10
    doc.save(OUT / name)


def main() -> None:
    OUT.mkdir(exist_ok=True)

    # 1. Scan: offer letter with the "relocation bonus" clause used in the live demo.
    save_scan_pdf("offer_EMP0142.scan.pdf", [scan_image("Offer Letter", [
        "Date: 14 October 2026", "Ref: ORN/HR/OFF/0142", "",
        "Dear Ms. Riya Sharma (Employee ID EMP0142),", "",
        "We are pleased to offer you the position of Process Lead,",
        "Operations, at our Ahmedabad delivery centre.", "",
        "Date of joining: 2 November 2026",
        "Annual cost to company (CTC): Rs. 9,60,000",
        "You will also receive a one-time relocation bonus of Rs. 50,000",
        "payable with your first month's salary.",
        "Probation: six months. Notice period: 60 days.", "",
        "Please sign and return a copy of this offer letter to accept.", "",
        "For Orion BPO Services, Vikram Rao, HR Business Partner",
    ])])

    # 2. Scan (image): Finance employee ID card / Aadhaar copy (masked, fictional).
    card = scan_image("Employee Identity Card", [
        "Name: Arjun Mehta", "Employee ID: EMP0207", "Department: Finance",
        "Date of birth: 09-03-1994", "Aadhaar: XXXX XXXX 4821 (masked copy)",
        "Permanent Account Number: ABCPM1234Z (fictional)", "Blood group: B+",
        "Issued: 01-07-2025   Valid till: 30-06-2028",
    ], size=(1700, 1100))
    card.convert("RGB").save(OUT / "aadhaar_EMP0207_finance_id.png")

    # 3. Scan: appraisal (two pages).
    save_scan_pdf("appraisal_EMP0118_2026.scan.pdf", [
        scan_image("Annual Performance Appraisal 2026", [
            "Employee: Kunal Desai (EMP0118)", "Department: Operations", "Reviewer: Vikram Rao",
            "Review period: April 2025 to March 2026", "",
            "Key result areas (KRA):", "1. Average handle time reduced by 11 percent",
            "2. Quality score 94 percent against a target of 90", "3. Trained four new joiners on the payroll queue", "",
            "Overall rating: 4 out of 5 (Exceeds expectations)",
        ]),
        scan_image("Appraisal: Increment and Signatures", [
            "Recommended increment: 12 percent from 1 April 2026",
            "Promotion: eligible for Team Lead review in October 2026", "",
            "Employee comments: Thankful for the feedback on escalations.", "",
            "Signed: Kunal Desai, Vikram Rao",
        ]),
    ])

    # 4. Scan: relieving letter.
    save_scan_pdf("relieving_EMP0175.scan.pdf", [scan_image("Relieving and Experience Letter", [
        "Date: 30 September 2026", "", "To whom it may concern,", "",
        "This is to certify that Ms. Meera Iyer (EMP0175) worked with",
        "Orion BPO Services as Senior Associate, Operations,",
        "from 5 June 2023 to 30 September 2026.", "",
        "She has been relieved from her duties; her last working day",
        "was 30 September 2026. All dues have been settled.", "",
        "We wish her success. For Orion BPO Services, HR Department",
    ])])

    # 5–6. Text PDFs: payslips.
    for emp, name, dept, basic, net in (("EMP0142", "Riya Sharma", "Operations", "40,000", "71,850"),
                                        ("EMP0231", "Sneha Patel", "Finance", "52,000", "88,420")):
        text_pdf(f"payslip_{emp}_oct2026.pdf", "Payslip for October 2026", [
            f"Employee: {name}   Employee ID: {emp}   Department: {dept}", "",
            f"Basic salary: Rs. {basic}", "House rent allowance: Rs. 16,000", "Special allowance: Rs. 18,500",
            "Gross earnings: see total", "Provident fund (employee): Rs. 1,800", "Professional tax: Rs. 200",
            f"Net pay: Rs. {net}", "", "This is a system-generated salary slip.",
        ])

    # 7. Bank details (Finance employee).
    text_pdf("bank_details_EMP0207.pdf", "Bank Account Details for Salary Credit", [
        "Employee: Arjun Mehta   Employee ID: EMP0207   Department: Finance", "",
        "Bank: Sample Co-operative Bank (fictional)", "Account number: 000123456789 (fictional)",
        "IFSC: SMPL0000123", "Beneficiary name: Arjun Mehta", "A cancelled cheque is attached on file.",
        "KYC: Aadhaar 2345 6789 0124, PAN ABCPM1234Z (both fictional, for the masking demo)",
    ])

    # 8. DOCX: appointment letter.
    d = Document()
    d.add_heading("Appointment Letter", 1)
    for p in (COMPANY, "Employee: Kunal Desai (EMP0118), Operations",
              "This letter of appointment confirms your terms of employment as Associate, Operations.",
              "Probation period: six months from 1 June 2024. Working hours: 9 hours per shift, rotational.",
              "Your appointment is subject to verification of documents and the company code of conduct."):
        d.add_paragraph(p)
    d.save(OUT / "appointment_EMP0118.docx")

    # 9. Text PDF: appraisal (Finance).
    text_pdf("appraisal_EMP0231_2026.pdf", "Performance Review 2026", [
        "Employee: Sneha Patel (EMP0231)   Department: Finance   Reviewer: Nisha Joshi", "",
        "KRA 1: Month-end close completed by working day 3 in 11 of 12 months",
        "KRA 2: Vendor payment errors reduced to 0.4 percent", "",
        "Overall rating: 3 out of 5 (Meets expectations). Recommended increment: 8 percent.",
    ])

    # 10. Plain text: department policy.
    (OUT / "leave_policy_operations.txt").write_text(
        f"{COMPANY}\nLeave Policy: Operations (fictional sample)\n\n"
        "This policy applies to all employees of the Operations department.\n"
        "Earned leave: 18 days per year, credited monthly. Sick leave: 8 days per year.\n"
        "Leave for night-shift staff must be applied for 7 days in advance through the HR portal.\n"
        "Unused earned leave up to 30 days can be carried forward.\n"
    )
    print("wrote", sorted(p.name for p in OUT.iterdir()))


if __name__ == "__main__":
    main()
