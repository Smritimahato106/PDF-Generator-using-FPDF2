from fpdf import FPDF
from fpdf.enums import XPos, YPos
import os

candidate_name = input("Enter Candidate Name: ").strip()
position = input("Enter Position: ").strip()
duration = input("Enter Duration: ").strip()
location = input("Enter Internship Location: ").strip()
stipend = input("Enter Stipend Details: ").strip()
date_of_issue = input("Enter Date of Issue: ").strip()

print("\nEnter Candidate Address (Press Enter after each line, type 'done' to finish):")
address_lines = []
while True:
    line = input()
    if line.lower() == "done":
        break
    if line.strip() != "":
        address_lines.append(line.strip())


full_body_text = f"""Dear {candidate_name},
We are delighted to offer you an internship position with EWX, a brand of Fronulo
Technology Services Private Limited. Your enthusiasm and qualifications truly impressed us
during our recent interactions, and we are excited about the potential contributions to our
team while gaining invaluable experience. This internship is effective from {date_of_issue}.
Fronulo Technology Services Private Limited (FTSPL) is dedicated to providing cutting-edge
consulting and advisory services to the manufacturing industry and various business
organizations. Our expertise spans across Enterprise Sustainability (Business Strategy
Advisory, Operational Excellence, Process Productivity Management, Business
Sustainability and Risk Advisory), Technology Transformation (Adaptive Transformation,
Industry 4.0, Solutions Architecture), Human Development & Resource Management
(Workplace Transformation, Capability Development, Continual Learning, Staffing &
Technical Resource Solutions), and Industrial Asset Management through our SAAS
platforms under the brand name "EWX."
We believe this internship will be a significant step in your professional development, offering
you practical exposure and a deep dive into the dynamic world of technology consulting.

1. Internship Details

• Position: {position}
• Duration & Timing: This internship is for a fixed term of two months, from {duration}. Standard working hours are 10:30 am to 6:30
pm on weekdays (excluding Saturdays, Sundays, and approved holidays)
• Extension Clause: The internship is for a fixed 2-month term, subject to extension
by mutual agreement.
• Location: {location}


2. Roles and Responsibilities

This internship is structured to provide significant educational benefit, practical training, and
skill development through your active involvement in key company operations.
• Reporting Structure: You will report directly to the Regional Head. Reporting
managers may change based on organizational needs and your learning path. We
are committed to providing structured mentorship and regular feedback.
• General Duties and Conduct: You will be required to abide by all organizational
rules, regulations, and policies, upholding the principles of ethical conduct and
professional behaviour at all times during your association with the company.
• Specific Duties and Project Involvement: The extent and nature of your services
will be dependent on Company needs and communicated by your designated seniors
or partners. You will be engaged full-time and exclusively in assigned duties and
responsibilities. Engaging in any work for monetary benefit without prior written
Company approval is prohibited. You are also responsible for adhering to the
Company's policies regarding training, investments, personal disclosures, or
declarations.
• Travel Expectations: Temporary relocation to other office locations or worksites may
be required as part of your learning experience. EWX will cover expenses for
approved temporary outstation travel and stays, subject to company policy and prior
approval.

3. Declaration of Stipend and Non-Monetary Benefits

The first month of your internship, from {duration}, is an initial
training and learning period. During this phase, your primary benefit will be educational
experience, practical training, skill development, and professional exposure. No monetary
remuneration will be provided during this initial month.
Starting from the second month, a performance-based
stipend will be provided. This stipend is subject to your performance and will be determined
by our internal performance review policy, with a potential to receive up to INR {stipend} per
month. The exact stipend amount and performance evaluation criteria will be communicated
by your reporting manager.
Upon successful completion, Fronulo Technology Services Private Limited will issue an
Internship Completion Certificate.

4. Confidentiality and Non-Disclosure Undertaking

During your internship with EWX, you agree to protect all confidential information disclosed
to you (oral, written, or electronic). This includes, but is not limited to: client data, business
strategies, financial records, operational details, proprietary methodologies, analytical tools,
templates, internal processes, intellectual property (IP), project deliverables, and any
information marked "Confidential" or identified as such verbally.
• Obligations: You shall not disclose, copy, or use confidential information for personal
benefit or unauthorized purposes. This obligation continues indefinitely post-
internship. All Company materials remain its sole property and must be returned or
securely destroyed upon request.
• Exclusions: Confidential information excludes: (i) Publicly available knowledge (not
due to your breach), (ii) Information lawfully received from a third party without
confidentiality restrictions, (iii) Disclosures mandated by law (after immediate written
notice to EWX).
• Consequences of Breach: Immediate internship termination, liability for monetary
damages and legal costs under Indian law, and EWX's right to seek injunctive relief.
• Data Privacy and Information Security: You must strictly abide by the Company's
Information Security Policy, Privacy Policy, and other relevant policies.

5. Intellectual Property Rights (IPR)

All intellectual property (including patents, designs, software, copyright, source code,
publications, project deliverables, methodologies, and innovations) developed or conceived
by you during this internship, alone or jointly, shall be the sole and exclusive property of
Fronulo Technology Services Private Limited. You shall have no interest or claim in such IP
and agree to execute any documents requested by the Company to perfect its ownership.
Violation or infringement of the company's IP rights will result in appropriate legal action.

6. Code of Conduct and Company Policies

You must strictly abide by all organizational rules, regulations, policies, and procedures of
Fronulo Technology Services Private Limited, as amended. You are expected to uphold the
highest principles of ethical conduct and professional behaviour, including respect for peers,
dignity, and adherence to workplace safety protocols.

7. Leave Details

Your leave entitlement will be as per the Company's Leave policy. There will be no leave
encashment or adjustments in the notice period for accumulated leave. You are not entitled
to pay or stipend during periods of absence, including sickness. You must notify your
supervisor without undue delay of any absence, providing reason, expected return date, and
a doctor's certificate if applicable.

8. Termination Conditions

During the internship, either party may terminate this agreement with one month's written
notice. Your release date requires reporting manager approval. The Company reserves the
right to terminate immediately without notice for unsatisfactory performance, material breach
of agreement (especially confidentiality or IPR), violation of company policies/code of
conduct, or gross misconduct.

9. No Assurance of Future Employment

This internship is a temporary arrangement and does not guarantee any future
employment with Fronulo Technology Services Private Limited upon its completion.

10. Governing Law and Jurisdiction

This agreement is governed by the laws of India, specifically the Indian Contract Act, 1872.
Any disputes shall be subject to the exclusive jurisdiction of the courts in Kolkata, West
Bengal.

11. Acceptance and Pre-Joining Requirements

To accept this offer, please sign and return one copy of this letter. Retain the other copy for
your records.

Prior to or on your joining date, submit clear copies of the following:
• S.S.C./H.S.C./Graduation/Post-Graduation (Degree) certificates and all other
academic qualifications, with semester-wise mark-sheets.
• Relieving letter and Service Certificate from any previous employer (if applicable).
• PAN Card and Aadhar Card (2 photocopies each).
We are excited for you to join our team and anticipate a rewarding experience.
For Fronulo Technology Services Private Limited
"""

class Offer(FPDF):
    def header(self):
        for bg_file in ["bg.jpg", "bg.png"]:
            if os.path.exists(bg_file):
                self.image(bg_file, x=0, y=0, w=210, h=297)
                break

        self.set_y(10)
        if os.path.exists("logo.png"):
            self.image("logo.png", x=175, y=8, w=25)

        if self.page_no()>1:
            self.set_y(35)
        else:
            self.set_y(20)

            
            
    def footer(self):
        self.set_y(-30)
        self.set_font("Times", "B", 10)
        self.cell(0, 6, "Fronulo Technology Services Pvt. Ltd.", align="L", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.set_font("Times", "", 9)
        self.cell(0, 5, "CIN: U72900WB2017PTC221445", align="L", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.cell(0, 5, "Corporate Office: AWFIS, 12th Floor, Godrej Waterside-T2, Sector-V,", align="L", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.cell(0, 5, "West Bengal 700091, India | Contact: +91 90511 35651 | www.ewx.co.in", align="L")

    def body(self):
        self.set_font("Times", "", 12)

        clean_body_text = full_body_text.replace("•", "-")

        self.ln(15)


        # Title
        self.set_font("Times", "B", 13)
        self.cell(0, 7, "LETTER OF INTENT FOR EMPLOYMENT", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align='C')
        self.ln(8)

        # Address 
        self.set_font("Times", "", 12)
        self.cell(0, 10, f"Date: {date_of_issue}", align='R', new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.cell(0, 10, "To", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.cell(0, 8, f"Ms. {candidate_name}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        for line in address_lines:
            self.cell(0, 8, line, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(5)

        # Letter Body
        self.set_font("Times", "", 12)
        self.multi_cell(0, 6, clean_body_text,align='J')
        self.ln(5)

        # Signature
        if os.path.exists("sign.png"):
            self.image("sign.png", x=20, y=self.get_y(), w=40)
        else:
            self.cell(0, 8, "(Signature)", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(15)

        self.cell(0, 8, "SHANKHA SUVRA DE", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.cell(0, 8, "Director [DIN# 07584063]", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.cell(0, 8, "Email: shankha@ewx.co.in", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(15)

        self.cell(0, 10, "Acknowledgment and Acceptance:", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.multi_cell(0, 8, f"I, {candidate_name}, accept the internship position as stated above.", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(15)
        self.cell(0, 12, "Candidate Signature: ________________________", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.cell(0, 12, "Date: _____________________________", new_x=XPos.LMARGIN, new_y=YPos.NEXT)




# Generate PDF
pdf = Offer()
pdf.set_auto_page_break(auto=True, margin=45)
pdf.set_margins(left=25, top=15, right=20)
pdf.add_page()
pdf.body()

output_filename = f"Offer_Letter_{candidate_name.replace(' ', '_')}.pdf"
pdf.output(output_filename)
print(f"PDF generated: {output_filename}")
