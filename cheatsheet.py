"""
Run this script to generate both comprehensive PDF guides
"""
from fpdf import FPDF

class PDF(FPDF):
    def __init__(self, title):
        super().__init__()
        self.doc_title = title
    
    def header(self):
        self.set_font('Arial', 'B', 18)
        self.set_text_color(0, 255, 157)
        self.cell(0, 10, self.doc_title, ln=1, align='C')
        self.set_text_color(0, 0, 0)
        if hasattr(self, 'subtitle'):
            self.set_font('Arial', '', 10)
            self.cell(0, 5, self.subtitle, ln=1, align='C')
        self.ln(5)
    
    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', '', 8)
        self.cell(0, 10, f'Page {self.page_no()}', align='C')
    
    def chapter_title(self, title):
        self.set_font('Arial', 'B', 14)
        self.set_fill_color(230, 230, 230)
        self.cell(0, 8, title, ln=1, fill=True)
        self.ln(2)
    
    def chapter_body(self, body):
        self.set_font('Arial', '', 11)
        self.multi_cell(0, 6, body)
        self.ln()

# =====================================================
# PDF 1: ATS-PROOF FORMATTING GUIDE
# =====================================================
def generate_ats_guide():
    pdf = PDF('ATS-PROOF FORMATTING GUIDE')
    pdf.add_page()
    
    # Introduction
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 8, 'What is an ATS (Applicant Tracking System)?', ln=1)
    pdf.set_font('Arial', '', 11)
    intro = """An ATS is software that 90% of Fortune 500 companies use to scan, rank, and filter resumes before a human ever sees them. If your resume isn't ATS-friendly, it gets rejected automatically - even if you're qualified."""
    pdf.multi_cell(0, 6, intro)
    pdf.ln(5)
    
    # Section 1
    pdf.chapter_title('1. USE STANDARD HEADINGS')
    content1 = """ATS systems look for specific section names. Use these exact headings:

CORRECT HEADINGS:
- Professional Experience (or Work Experience)
- Education
- Skills (or Technical Skills)
- Certifications
- Professional Summary (or Summary)

AVOID CREATIVE HEADINGS:
- "My Journey" instead of Professional Experience
- "What I Know" instead of Skills
- "Where I Learned" instead of Education

WHY IT MATTERS: ATS software searches for standard keywords. Creative headings confuse the system and your resume gets a low score."""
    pdf.chapter_body(content1)
    
    # Section 2
    pdf.chapter_title('2. SPELL OUT ACRONYMS (First Mention)')
    content2 = """Always write the full term followed by the acronym in parentheses the FIRST time you use it.

EXAMPLES:
- Customer Relationship Management (CRM)
- Electronic Health Records (EHR)
- Key Performance Indicators (KPIs)
- Search Engine Optimization (SEO)
- Human Resources Information System (HRIS)

AFTER FIRST MENTION: You can use just the acronym.

Example in Resume:
"Managed Customer Relationship Management (CRM) system for 500+ clients. Updated CRM daily with sales activity and client feedback."

WHY IT MATTERS: ATS searches for both full terms AND acronyms. If you only write "CRM," you might miss matches for "Customer Relationship Management" in the job description."""
    pdf.chapter_body(content2)
    
    # Section 3
    pdf.chapter_title('3. NO TABLES, COLUMNS, OR TEXT BOXES')
    content3 = """ATS systems read documents line-by-line from left to right. Complex formatting breaks this flow.

AVOID:
- Two-column layouts
- Tables for organizing work experience
- Text boxes for skills or contact info
- Headers/footers with important information
- Images or graphics (except your name as text)

USE INSTEAD:
- Single-column layout
- Clear line breaks between sections
- Simple bullet points (dashes or asterisks)
- Text-based formatting only

SAFE FORMATTING:
- Bold text for headings
- Italics for company names or dates
- Standard bullet points: - or *

WHY IT MATTERS: When ATS reads a table, it might scramble the information. Your dates could end up in the job description field, making your resume unreadable."""
    pdf.chapter_body(content3)
    
    # Section 4
    pdf.add_page()
    pdf.chapter_title('4. USE .DOCX OR .PDF (Not .PNG or .JPG)')
    content4 = """File format determines whether ATS can extract your text.

BEST FORMATS:
1. .DOCX (Microsoft Word) - Most compatible
2. .PDF - Good, but save as "text-based PDF" not scanned image

NEVER USE:
- .PNG or .JPG (image files - ATS cannot read text)
- Scanned PDFs (unless you use OCR)
- .PAGES (Mac-only format)
- Password-protected files

HOW TO CHECK YOUR PDF:
1. Open the PDF
2. Try to highlight and copy text
3. If you CAN copy text = Good PDF
4. If you CANNOT copy text = Bad PDF (it's an image)

FILE NAMING:
Good: FirstName_LastName_Resume.pdf
Bad: Resume.pdf or Document1.pdf

WHY IT MATTERS: Image files look like blank documents to ATS. The system sees nothing and auto-rejects you."""
    pdf.chapter_body(content4)
    
    # Section 5
    pdf.chapter_title('5. KEYWORDS: Copy 5-7 from Job Description')
    content5 = """ATS ranks your resume based on keyword matches with the job description.

STEP-BY-STEP PROCESS:
1. Read the job description carefully
2. Highlight 5-7 specific skills, tools, or requirements
3. Insert those EXACT words into your resume (if true)
4. Place keywords in: Skills section, Professional Summary, and Work Experience

EXAMPLE JOB DESCRIPTION:
"Looking for a Marketing Manager with experience in Google Analytics, SEO, content strategy, email campaigns, and A/B testing. Must have led a team of 3+ people."

KEYWORDS TO USE:
- Google Analytics
- SEO (Search Engine Optimization)
- Content strategy
- Email campaigns
- A/B testing
- Team leadership (3+ direct reports)

WHERE TO PLACE THEM:

Skills Section:
"Google Analytics, SEO, Content Strategy, Email Marketing, A/B Testing, Team Leadership"

Professional Summary:
"Marketing Manager with 5+ years leading content strategy and email campaigns using Google Analytics and SEO optimization."

Work Experience:
"- Led team of 4 in developing content strategy that increased organic traffic 40% via SEO
- Launched 12 email campaigns using A/B testing, improving open rates by 25%"

PRO TIP: Don't keyword stuff (repeating words unnaturally). Use them naturally in context.

WHY IT MATTERS: ATS scores you on keyword density. More matches = higher ranking = human sees your resume."""
    pdf.chapter_body(content5)
    
    # Checklist
    pdf.add_page()
    pdf.chapter_title('ATS-PROOF CHECKLIST')
    checklist = """Before submitting your resume, verify:

[ ] Standard headings used (Professional Experience, Education, Skills)
[ ] All acronyms spelled out on first mention
[ ] No tables, columns, or text boxes
[ ] Single-column layout
[ ] File saved as .DOCX or text-based .PDF
[ ] 5-7 keywords from job description included naturally
[ ] Contact info in main body (not header/footer)
[ ] Simple bullet points (- or *) used
[ ] Can copy/paste text from PDF (if using PDF)
[ ] File named: FirstName_LastName_Resume.pdf

BONUS TIP: Use online ATS scanners to test your resume:
- Jobscan.co
- Resumeworded.com
- VMock.com (free for students)"""
    pdf.chapter_body(checklist)
    
    # Footer
    pdf.ln(10)
    pdf.set_text_color(0, 255, 157)
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 8, 'Need a Resume Review? Reply "ROAST" on X @talkswelizabeth', ln=1, align='C')
    pdf.set_text_color(0, 0, 0)
    pdf.set_font('Arial', '', 9)
    pdf.cell(0, 5, 'Live Resume Roasts: Every Thursday 7 PM WAT', ln=1, align='C')
    
    pdf.output("1_ATS_Proof_Formatting_Guide.pdf")
    print("✅ PDF 1 Generated: 1_ATS_Proof_Formatting_Guide.pdf")

# =====================================================
# PDF 2: SKILL GAP SCANNER
# =====================================================
def generate_skill_gap_guide():
    pdf = PDF('SKILL GAP SCANNER')
    pdf.subtitle = 'Self-Audit to Identify Resume Weaknesses'
    pdf.add_page()
    
    # Introduction
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 8, 'What Are Skill Gaps?', ln=1)
    pdf.set_font('Arial', '', 11)
    intro = """Skill gaps are missing qualifications that prevent your resume from competing with other candidates. This guide helps you identify and fix 4 critical gaps that most resumes have."""
    pdf.multi_cell(0, 6, intro)
    pdf.ln(5)
    
    # GAP 1
    pdf.chapter_title('GAP 1: LEADERSHIP')
    content1 = """AUDIT QUESTION: Do you manage people, budgets, or projects?

WHY IT MATTERS:
Employers pay more for leadership. Even entry-level roles value team coordination, training others, or owning a project from start to finish.

DO YOU HAVE LEADERSHIP EXPERIENCE?
Check YES if you've done any of these:
- Trained new employees or interns
- Led a project or initiative
- Managed a budget (even $500)
- Coordinated a team (2+ people)
- Made decisions that affected others
- Supervised daily operations
- Mentored junior colleagues

BEFORE (Weak - No Leadership):
"Answered customer emails and processed returns daily"

AFTER (Strong - Shows Leadership):
"Trained 3 new team members on customer service protocols, reducing response time by 30%"

HOW TO ADD LEADERSHIP:
1. Did you help onboard anyone? -> "Trained X employees"
2. Did you own a process? -> "Led initiative to improve X"
3. Did you make decisions? -> "Managed vendor relationships worth $X"
4. Did you teach someone? -> "Mentored junior staff on X"

LEADERSHIP ACTION VERBS:
Led, Managed, Supervised, Trained, Coordinated, Directed, Mentored, Delegated, Oversaw, Facilitated, Spearheaded, Championed

IF YOU TRULY HAVE NO LEADERSHIP:
- Volunteer to train the next new hire
- Ask to lead a small project
- Propose a process improvement
- Mentor someone informally
Then add it to your resume!"""
    pdf.chapter_body(content1)
    
    # GAP 2
    pdf.add_page()
    pdf.chapter_title('GAP 2: METRICS (Numbers & Results)')
    content2 = """AUDIT QUESTION: Can you say "increased X by Y%" or "reduced X by Y%"?

WHY IT MATTERS:
Hiring managers want proof you deliver results. Numbers = credibility.

DO YOU HAVE METRICS?
Check your resume for:
- Percentages (increased sales 25%)
- Dollar amounts (managed $50K budget)
- Time saved (reduced processing time by 2 hours/day)
- Volume (processed 100+ orders daily)
- Rankings (top 10% of sales team)

BEFORE (Weak - No Metrics):
"Responsible for social media accounts"

AFTER (Strong - Has Metrics):
"Grew Instagram following from 2K to 15K (650% increase) in 6 months, driving 40% more website traffic"

HOW TO FIND YOUR METRICS:
1. Volume: How many? (emails, clients, projects, reports)
2. Speed: How fast? (reduced time from X to Y)
3. Money: How much? (saved $X, managed $X budget, generated $X revenue)
4. Quality: How good? (increased accuracy from 85% to 98%)
5. Growth: How much bigger? (grew team from 3 to 7)

FORMULAS TO USE:
- "Increased [metric] by [%] through [action]"
- "Reduced [problem] by [%] via [solution]"
- "Managed [number] of [things] resulting in [outcome]"
- "Achieved [ranking] out of [total] for [metric]"

EXAMPLES BY ROLE:

Customer Service:
- Maintained 98% customer satisfaction rating across 500+ interactions
- Resolved 50+ tickets daily, 20% above team average

Administrative:
- Processed 100+ invoices weekly with 99.5% accuracy
- Reduced scheduling conflicts by 40% through new calendar system

Sales:
- Exceeded quota by 35% for 6 consecutive quarters
- Generated $250K in new business revenue

Marketing:
- Increased email open rates from 18% to 31% via A/B testing
- Managed $15K monthly ad budget across 3 platforms

Healthcare:
- Maintained 100% HIPAA compliance across 200+ patient records
- Reduced patient wait times by 25% through improved scheduling

Tech:
- Resolved 95% of tickets within SLA timeframe
- Reduced system downtime by 30% via proactive monitoring

IF YOU DON'T HAVE EXACT NUMBERS:
Use ranges or estimates:
- "Managed 20-30 projects simultaneously"
- "Responded to 50+ daily inquiries"
- "Reduced processing time by approximately 25%"

PRO TIP: Ask your manager for metrics during performance reviews. Track your own numbers going forward."""
    pdf.chapter_body(content2)
    
    # GAP 3
    pdf.add_page()
    pdf.chapter_title('GAP 3: SYSTEMS & TOOLS')
    content3 = """AUDIT QUESTION: Do you list specific software, platforms, or tools you use?

WHY IT MATTERS:
Employers search for candidates with specific technical skills. "Microsoft Excel" gets 10x more searches than "spreadsheet software."

DO YOU LIST TOOLS?
Your resume should include:
- Software you use weekly
- Platforms you're trained in
- Industry-specific systems
- Technical skills

COMMON TOOLS BY FIELD:

BUSINESS/ADMIN:
Microsoft Office Suite (Excel, Word, PowerPoint), Google Workspace, Slack, Zoom, Salesforce, SAP, Oracle, QuickBooks, Asana, Trello, Monday.com

MARKETING:
Google Analytics, HubSpot, Mailchimp, Hootsuite, Canva, Adobe Creative Suite, WordPress, SEMrush, Facebook Ads Manager, Google Ads

SALES:
Salesforce, HubSpot CRM, Pipedrive, ZoomInfo, LinkedIn Sales Navigator, DocuSign, Outreach, SalesLoft

HEALTHCARE:
Epic, Cerner, Meditech, Allscripts, HIPAA Compliance Software, Electronic Health Records (EHR), Medical Billing Software

CUSTOMER SERVICE:
Zendesk, Freshdesk, Intercom, Salesforce Service Cloud, LiveChat, Help Scout

DATA/ANALYTICS:
Excel (Advanced), SQL, Python, R, Tableau, Power BI, Google Analytics, SPSS

HR:
Workday, BambooHR, ADP, Lever, Greenhouse, LinkedIn Recruiter

FINANCE:
QuickBooks, SAP, Oracle Financial Services, Bloomberg Terminal, Excel (Advanced Functions)

TECH/IT:
Jira, GitHub, AWS, Azure, SQL, Python, JavaScript, Linux, Docker, Jenkins

HOW TO ORGANIZE YOUR SKILLS SECTION:

Option 1 - By Category:
Technical Skills: Excel (Advanced), Salesforce, SQL
Tools & Platforms: Google Analytics, HubSpot, Tableau
Soft Skills: Project Management, Team Leadership, Client Relations

Option 2 - Simple List (Best for ATS):
Skills
Excel (Advanced Functions: Pivot Tables, VLOOKUP, Macros), Salesforce CRM, SQL, Google Analytics, HubSpot, Project Management, Team Leadership, Client Relations

BEFORE (Weak):
"Computer skills: Microsoft Office"

AFTER (Strong):
"Excel (Advanced): Pivot Tables, VLOOKUP, Macros, Data Visualization
Salesforce CRM (Certified), Google Analytics, HubSpot Marketing, SQL (Intermediate)"

PRO TIP: If you use a tool at work but aren't an expert, still list it! "Proficient in X" or "Working knowledge of Y" is better than nothing."""
    pdf.chapter_body(content3)
    
    # GAP 4
    pdf.add_page()
    pdf.chapter_title('GAP 4: RESULTS vs DUTIES')
    content4 = """AUDIT QUESTION: Does your resume describe what you DID or what you ACHIEVED?

WHY IT MATTERS:
Duties = What you're supposed to do (boring, expected)
Results = What you actually accomplished (impressive, memorable)

DUTY vs RESULT:

DUTY (Weak): "Managed social media accounts"
RESULT (Strong): "Grew Instagram following 650% in 6 months, generating 2,000+ website visits"

DUTY (Weak): "Handled customer complaints"
RESULT (Strong): "Resolved escalated complaints with 95% satisfaction rate, reducing refund requests by 30%"

DUTY (Weak): "Responsible for team schedules"
RESULT (Strong): "Optimized team scheduling, reducing overtime costs by $12K annually"

THE TRANSFORMATION FORMULA:
[Action Verb] + [What You Did] + [How It Helped/Result]

EXAMPLES:

Administrative:
- DUTY: "Answered phones and emails"
- RESULT: "Streamlined communication workflows, reducing response time from 24 hours to 4 hours"

Sales:
- DUTY: "Made sales calls to potential clients"
- RESULT: "Closed 45 new accounts worth $300K, ranking top 5% of 80-person sales team"

Marketing:
- DUTY: "Created content for blog"
- RESULT: "Published 24 SEO-optimized articles, driving 10K monthly organic visitors (200% increase)"

Healthcare:
- DUTY: "Assisted patients with check-in"
- RESULT: "Improved patient check-in efficiency by 35%, reducing wait times and increasing satisfaction scores to 4.8/5"

Customer Service:
- DUTY: "Processed customer returns"
- RESULT: "Handled 200+ returns monthly with 98% accuracy, implementing new process that reduced errors by 40%"

PROJECT MANAGEMENT:
- DUTY: "Coordinated project timelines"
- RESULT: "Delivered 8 projects on time and under budget, saving company $50K in Q3"

HOW TO REWRITE YOUR BULLETS:
1. Identify the task (what you did)
2. Ask: "What happened because I did this?"
3. Add the result/impact

POWERFUL ACTION VERBS FOR RESULTS:
Increased, Reduced, Improved, Streamlined, Optimized, Generated, Delivered, Achieved, Exceeded, Accelerated, Eliminated, Launched, Transformed

RED FLAGS (Remove These):
- "Responsible for..."
- "Duties included..."
- "Tasked with..."
- "Helped with..."

These phrases signal you're listing duties, not results."""
    pdf.chapter_body(content4)
    
    # Worksheet
    pdf.add_page()
    pdf.chapter_title('SKILL GAP SELF-AUDIT WORKSHEET')
    worksheet = """Score your resume on each gap (0-10):

[ ] GAP 1 - LEADERSHIP
Score: ___/10
Do I show management of people, budgets, or projects?
Action needed: ____________________________________

[ ] GAP 2 - METRICS
Score: ___/10
Do I have numbers (%, $, volume, time) in my bullets?
Action needed: ____________________________________

[ ] GAP 3 - SYSTEMS/TOOLS
Score: ___/10
Do I list specific software/platforms by name?
Action needed: ____________________________________

[ ] GAP 4 - RESULTS > DUTIES
Score: ___/10
Do my bullets show achievements instead of responsibilities?
Action needed: ____________________________________

TOTAL SCORE: ___/40

SCORING GUIDE:
35-40: Excellent - Resume is competitive
25-34: Good - Minor improvements needed
15-24: Fair - Significant gaps to address
0-14: Needs Work - Major revision required

PRIORITY ACTION PLAN:
1. Fix lowest-scoring gap first
2. Add 2-3 metrics to every job
3. List 8-12 technical tools in Skills section
4. Rewrite all duty-based bullets to result-based

DEADLINE: Complete revisions within 7 days"""
    pdf.chapter_body(worksheet)
    
    # Footer
    pdf.ln(10)
    pdf.set_text_color(0, 255, 157)
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 8, 'Get Your Resume Roasted - Reply "ROAST" on X @talkswelizabeth', ln=1, align='C')
    pdf.set_text_color(0, 0, 0)
    pdf.set_font('Arial', '', 9)
    pdf.cell(0, 5, 'Live Resume Reviews: Every Thursday 7 PM WAT | Free Feedback', ln=1, align='C')
    
    pdf.output("2_Skill_Gap_Scanner_Guide.pdf")
    print("✅ PDF 2 Generated: 2_Skill_Gap_Scanner_Guide.pdf")

# =====================================================
# MAIN EXECUTION
# =====================================================
if __name__ == "__main__":
    print("🚀 Generating comprehensive resume guides...")
    print("-" * 50)
    
    generate_ats_guide()
    generate_skill_gap_guide()
    
    print("-" * 50)
    print("✅ ALL PDFS GENERATED SUCCESSFULLY!")
    print("\nFiles created:")
    print("  1. 1_ATS_Proof_Formatting_Guide.pdf")
    print("  2. 2_Skill_Gap_Scanner_Guide.pdf")