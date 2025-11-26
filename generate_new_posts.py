import json

def generate_new_career_posts():
    posts_data = {}

    # Metadata can be adapted if needed, but for now, keep it simple
    posts_data['metadata'] = {
        "plan_duration": "28 days",
        "posts_per_day": 7,
        "posting_times_wat": ["08:00", "10:00", "12:00", "15:00", "17:00", "19:00", "21:00"],
        "platforms": ["X/Twitter", "LinkedIn", "Instagram (adapt with visuals)"],
        "themes": {
            "week1": "Foundations of a Strong Application (Resume & Cover Letter)",
            "week2": "Mastering the Interview Process",
            "week3": "Strategic Career Growth & Skill Development",
            "week4": "Advanced Job Search & Negotiation"
        }
    }

    # Day 1: Resume Basics - Tailoring for Impact
    posts_data['1'] = [
        ["🚨 Your resume has just seconds to make an impression. It's not about listing duties, but showcasing impact tailored to each role.\n\nHere's why generic resumes fail & how to make yours stand out. 🧵1/5\n\n#ResumeTips #JobSearch"],
        ["Poll: What's the BIGGEST obstacle when tailoring your resume?\n\nA) Identifying keywords\nB) Quantifying achievements\nC) Customizing each time\nD) Not sure where to start\n\nVote & share your thoughts! 👇\n\n#CareerAdvice #ResumeHelp", "poll"],
        ["🎥 LIVE DEMO: Tailoring Your Resume in Career Stack!\n\nWatch how our 'Job Match Analyzer' instantly highlights key skills from a job description and suggests powerful action verbs for your resume.\n\n[Show screen recording of feature]\n\n#CareerStack #ResumeBuilder"],
        ["Returning Moms: Your project management skills from running a household are gold. New Grads: Your academic projects demonstrate initiative. Career Switchers: Translate your past achievements into the language of your target industry. Your resume is your story of value.",
         "#ReturnToWork #NewGrad #CareerChange"],
        ["Real talk: Your resume is a marketing document, not a biography. Every line must sell your value. Focus on: Problem solved, Action taken, Result achieved (PAR).\n\nReply with ONE of your resume bullets & I'll show you the PAR method in action! 👇\n\n#ResumeWriting #CareerManagement"],
        ["🎁 FREE: Career Stack's Resume Power-Up Guide\n\nIncludes:\n✓ 50+ action verbs\n✓ Quantifying achievement examples\n✓ Targeted resume templates\n\nDM 'RESUMEPOWER' to get yours! 🚀\n\n#Freebie #CareerTools"],
        ["Monday Motivation: Don't just apply. Impress. Your resume is your first handshake. Make it firm, confident, and unforgettable.\n\n#JobApplication #ProfessionalDevelopment"]
    ]

    # Day 2: ATS Mastery & Keyword Optimization
    posts_data['2'] = [
        ["🧵 Ever feel like your resume vanishes into a black hole? It's likely the Applicant Tracking System (ATS).\n\nHere's how to beat the bots and get your resume seen by human eyes. 1/6\n\n#ATS #ResumeHack"],
        ["Poll: How confident are you that your resume is ATS-friendly?\n\nA) Very confident! 💪\nB) Somewhat, I try to add keywords\nC) Not at all 😬\nD) What is ATS?! 🧐\n\n#JobSeeker #CareerTech", "poll"],
        ["🎥 LIVE DEMO: ATS Check in Career Stack!\n\nSee how our 'ATS Scanner' instantly scores your resume's compatibility with a job description and suggests missing keywords. Stop guessing, start passing!\n\n[Show screen recording of feature]\n\n#CareerStack #ATSFriendly"],
        ["For Job Seekers & Upskillers: Identify the core skills required for your target roles. Use these exact terms in your resume. Context is king for ATS. Don't use synonyms; use keywords.\n\n#KeywordOptimization #Upskill"],
        ["Quick Tip: Plain text is often best for ATS. Avoid complex graphics, tables, or unusual fonts that can confuse the system. Focus on clear headings and bullet points for readability.\n\nReply with a common resume mistake you've seen (or made!) 👇\n\n#ResumeTips #CareerManagement"],
        ["🎁 FREE: Career Stack's ATS Cheat Sheet\n\nLearn:\n✓ Top 10 ATS-friendly fonts\n✓ Formatting do's and don'ts\n✓ How to find hidden keywords\n\nDM 'ATSCHEAT' for instant access! 🔐\n\n#JobApplication #FreeResources"],
        ["Tuesday Thought: You're not just writing for people; you're writing for machines first. Optimize for both, and unlock more interview opportunities.\n\n#SmartJobSearch #CareerGrowth"]
    ]

    # Day 3: Quantifying Achievements & Impact Metrics
    posts_data['3'] = [
        ["🧵 'Responsible for X' doesn't cut it. Recruiters want to know the IMPACT you made.\n\nHere's how to transform your bland bullets into powerful, quantifiable achievements. 1/7\n\n#ImpactMetrics #ResumeWriting"],
        ["Poll: What's harder to quantify on a resume?\n\nA) Leadership skills\nB) Communication skills\nC) Creative work\nD) All of the above! 😩\n\n#QuantifyResults #CareerDevelopment", "poll"],
        ["🎥 LIVE DEMO: Quantify Your Experience with Career Stack!\n\nOur 'Achievement Builder' feature guides you through turning everyday tasks into measurable results. See how 'managed a team' becomes 'Led a team of 5 to increase project delivery efficiency by 15%'.\n\n[Show screen recording of feature]\n\n#CareerStack #AchievementUnlocked"],
        ["Career Switchers & New Grads: Think about projects, volunteer work, or even academic achievements. How did you save time, money, or improve processes? What was the outcome of your efforts? Every action has a measurable result.\n\n#CareerChange #NewGradTips"],
        ["Pro Tip: Use numbers! Percentages, dollar amounts, frequencies, numbers of people, deadlines met. If you can't find a hard number, estimate, but state it's an estimate. 'Grew social media by approx. 20%'.\n\nReply with a non-quantified achievement from your resume 👇\n\n#ResumeTips #CareerAdvice"],
        ["🎁 FREE: Career Stack's 'Quantify Your Value' Workbook\n\nWalks you step-by-step through:\n✓ Identifying key achievements\n✓ Attaching metrics\n✓ Crafting powerful statements\n\nDM 'QUANTIFY' to get started! 📈\n\n#Worksheet #CareerBoost"],
        ["Wednesday Wisdom: Numbers speak louder than words on a resume. Don't just tell them what you did; show them the difference you made.\n\n#CareerManagement #ResultsDriven"]
    ]

    # Day 4: Overcoming Career Gaps & Reframing Experience
    posts_data['4'] = [
        ["🧵 A career gap is NOT a career killer. Whether it was for family, health, or exploration, it's an opportunity to showcase resilience, new skills, and unique perspectives.\n\nHere's how to confidently address and leverage your career gap. 1/5\n\n#CareerGap #ReturnToWork"],
        ["Poll: What's your biggest concern about a career gap on your resume?\n\nA) Recruiters seeing it as a negative\nB) Explaining it in interviews\nC) Feeling 'behind'\nD) Don't know how to frame new skills\n\n#CareerBreak #JobSeeker", "poll"],
        ["🎥 LIVE DEMO: Framing Your Gap with Career Stack!\n\nOur 'Gap Reframer' tool helps you identify transferable skills gained during non-traditional experiences and suggests professional language to integrate them seamlessly into your resume & LinkedIn.\n\n[Show screen recording of feature]\n\n#CareerStack #ReframingSkills"],
        ["Returning Moms & Career Switchers: Frame your time as skill development. Project management from parenting, research from personal projects, resilience from navigating new life stages. These are valuable assets. Don't apologize; articulate.\n\n#ParentalLeave #CareerPivot"],
        ["Quick Tip: Create a functional resume or include a strong summary section that highlights your most relevant skills and achievements first, before chronological experience. This draws attention to your capabilities, not just your timeline.\n\nReply with a skill you gained during your 'gap' that you never considered professional 👇\n\n#TransferableSkills #ResumeHelp"],
        ["🎁 FREE: Career Stack's 'Gap-to-Growth' Resume & Cover Letter Pack\n\nIncludes:\n✓ Sample narratives for common gaps\n✓ Confidence-building statements\n✓ Reframing exercises\n\nDM 'GAPGROWTH' to reclaim your story! ✨\n\n#CareerComeback #Freebie"],
        ["Thursday Thought: Every experience shapes you. A career gap can be a testament to your adaptability, problem-solving, and growth. Own your narrative. It's powerful.\n\n#SelfEmpowerment #CareerJourney"]
    ]

    # Day 5: Crafting Compelling Summaries & Professional Profiles
    posts_data['5'] = [
        ["🧵 Your resume summary or LinkedIn 'About' section isn't just filler. It's your elevator pitch, designed to hook recruiters instantly. Make every word count.\n\nHere's how to write a summary that demands attention. 1/6\n\n#ResumeSummary #LinkedInProfile"],
        ["Poll: Do you have a customized summary/about section for each job application/platform?\n\nA) Yes, always!\nB) Sometimes, if I have time\nC) No, I use one general version\nD) I skip it entirely 😅\n\n#ProfessionalBranding #CareerTips", "poll"],
        ["🎥 LIVE DEMO: Crafting Your Profile with Career Stack!\n\nOur 'Profile Writer' uses your key achievements and target roles to generate compelling summary statements for your resume and LinkedIn, ensuring keywords and impact are front and center.\n\n[Show screen recording of feature]\n\n#CareerStack #ProfileOptimization"],
        ["Upskillers & Job Seekers: Highlight your career goals and how your skills align with them. For Upskillers, emphasize your commitment to continuous learning and newly acquired competencies. For Job Seekers, clearly state your target role and value proposition.\n\n#Upskilling #JobSearchStrategy"],
        ["Pro Tip: Start your summary with your strongest selling point. Are you a proven leader? A technical expert? A creative problem-solver? Lead with what makes you uniquely valuable to the employer.\n\nReply with your current resume summary (or a draft) 👇\n\n#ResumeAdvice #CareerDevelopment"],
        ["🎁 FREE: Career Stack's 'Magnetic Summary' Template Pack\n\nContains:\n✓ Fill-in-the-blank templates\n✓ Examples for diverse roles\n✓ Checklist for impact\n\nDM 'SUMMARYPACK' to elevate your first impression! 🎯\n\n#FreeResources #CareerTools"],
        ["Friday Focus: Your summary is the trailer to your professional movie. Make it exciting, intriguing, and leave them wanting to see the full feature (your interview!).\n\n#ProfessionalSummary #CareerGoals"]
    ]

    # Day 6: Audience-Specific - Return Moms
    posts_data['6'] = [
        ["🧵 Returning to work after a break is a superpower, not a setback. Your unique journey as a mom has cultivated invaluable skills.\n\nHere's how to confidently translate your experience into professional assets. 1/7\n\n#ReturnMoms #Mompreneur"],
        ["Poll for Returning Moms: What's your biggest challenge re-entering the workforce?\n\nA) Updating skills\nB) Explaining the career break\nC) Finding flexible roles\nD) Confidence/Imposter Syndrome\n\n#MomInTech #WorkLifeBalance", "poll"],
        ["🎥 LIVE DEMO: Career Stack for Returning Moms!\n\nOur 'Transferable Skills Mapper' helps identify and articulate skills gained during parenting, volunteering, or home management, seamlessly integrating them into your professional profile. Turn \"managing a household\" into \"Advanced Logistics & Budget Management\"!\n\n[Show screen recording of feature]\n\n#CareerStack #ReturnToWork"],
        ["Advice: Focus on the 'how' and 'what' of your non-traditional experiences. How did you organize complex schedules? What problems did you solve? How did you manage competing priorities? These are leadership, project management, and problem-solving skills.\n\n#MomSupport #CareerChange"],
        ["Quick Tip: Highlight any recent upskilling, certifications, or volunteer work. This demonstrates initiative and a proactive approach to re-entry. Look for companies with strong parental support programs.\n\nReply with one skill you've honed as a mom you want to highlight 👇\n\n#UpskillingMoms #CareerAdvice"],
        ["🎁 FREE: Career Stack's 'Return-to-Work Confidence' Bundle for Moms\n\nIncludes:\n✓ Resume & LinkedIn templates for career breaks\n✓ Interview scripts for explaining gaps\n✓ Resources for finding family-friendly workplaces\n\nDM 'MOMBACK' for your bundle! 💖\n\n#Freebie #WomenInLeadership"],
        ["Saturday Shine: Your journey is unique, valuable, and inspiring. Don't underestimate the power of your experience. The professional world needs your perspective. Go get it!\n\n#EmpoweredWomen #CareerJourney"]
    ]

    # Day 7: Audience-Specific - New Grads
    posts_data['7'] = [
        ["🧵 Transitioning from campus to career? Your academic journey has equipped you with more than just knowledge.\n\nHere's how to translate your university projects, internships, and coursework into compelling professional experience. 1/6\n\n#NewGrad #FirstJob"],
        ["Poll for New Grads: What's your biggest hurdle in landing your first professional role?\n\nA) Lack of 'experience'\nB) Networking\nC) Interview skills\nD) Finding relevant entry-level jobs\n\n#CampusToCareer #EntryLevel", "poll"],
        ["🎥 LIVE DEMO: Career Stack for New Grads!\n\nOur 'Academic Project Transformer' feature helps you break down your university projects into quantifiable achievements and relevant skills for your resume, making your academic work shine in a professional context.\n\n[Show screen recording of feature]\n\n#CareerStack #StudentSuccess"],
        ["Advice: Detail your projects! What was the problem? What was your role? What tools did you use? What was the outcome? Even group projects can showcase teamwork, leadership, and problem-solving. Every experience counts.\n\n#GradLife #CareerTips"],
        ["Pro Tip: Focus on transferable skills. Critical thinking, research, presentation skills, teamwork, and time management are highly valued. Connect these directly to job description requirements.\n\nReply with one academic project you're proud of 👇\n\n#AcademicAchievements #CareerAdvice"],
        ["🎁 FREE: Career Stack's 'New Grad Kickstart' Job Search Kit\n\nIncludes:\n✓ Entry-level resume templates\n✓ Networking email scripts\n✓ Interview question guide\n\nDM 'GRADSTART' to launch your career! 🚀\n\n#Freebie #JobSearch"],
        ["Sunday Success: Your fresh perspective and eagerness to learn are powerful assets. Don't underestimate your potential. The professional world is ready for your innovation.\n\n#FutureLeaders #CareerJourney"]
    ]

    # Day 8: Interview Prep - The "Tell Me About Yourself"
    posts_data['8'] = [
        ["🧵 The 'Tell me about yourself' question isn't about your life story. It's your first chance to sell your value and fit for the role.\n\nHere's a winning formula that makes recruiters lean in. 1/5\n\n#InterviewTips #ElevatorPitch"],
        ["Poll: How do you usually answer 'Tell me about yourself'?\n\nA) Chronological work history\nB) Focused on relevant skills\nC) Briefly mention personal interests\nD) I just wing it! 😬\n\n#InterviewSkills #JobInterview", "poll"],
        ["🎥 LIVE DEMO: Crafting Your Pitch with Career Stack!\n\nOur 'Pitch Perfector' tool helps you structure your \"tell me about yourself\" answer using a proven 'Present-Past-Future' framework, ensuring it's concise, compelling, and relevant.\n\n[Show screen recording of feature]\n\n#CareerStack #InterviewPrep"],
        ["Job Seekers & Career Switchers: Tailor your answer to the specific role and company. Highlight achievements relevant to *their* needs. For switchers, connect your past experience to the new role's requirements.\n\n#CareerChange #JobSearchStrategy"],
        ["Pro Tip: Practice until it feels natural, not rehearsed. Record yourself and listen back. Are you confident? Clear? Engaging? The goal is to open a dialogue, not deliver a monologue.\n\nReply with one key skill you'd highlight in your pitch 👇\n\n#InterviewPractice #SelfMarketing"],
        ["🎁 FREE: Career Stack's 'Interview Opener' Guide\n\nIncludes:\n✓ Present-Past-Future framework\n✓ 5 sample pitches for different roles\n✓ Common pitfalls to avoid\n\nDM 'PITCHPERFECT' for instant confidence! 🎤\n\n#Freebie #InterviewSkills"],
        ["Monday Momentum: Your first impression in an interview is crucial. Master your opening, and set the tone for a successful conversation.\n\n#CareerSuccess #InterviewReady"]
    ]

    # Day 9: Behavioral Interviews - STAR Method
    posts_data['9'] = [
        ["🧵 'Tell me about a time you failed...' Behavioral questions trip up many. But with the STAR method, you can turn challenges into compelling success stories.\n\nUnlock the secret to acing behavioral interviews. 1/6\n\n#STARMethod #BehavioralInterview"],
        ["Poll: How confident are you using the STAR method in interviews?\n\nA) Expert! ✨\nB) I know it, but need practice\nC) I understand the concept, but struggle to apply\nD) What's STAR? 😅\n\n#InterviewPrep #CareerAdvice", "poll"],
        ["🎥 LIVE DEMO: Practicing STAR with Career Stack!\n\nOur 'STAR Coach' feature provides interactive prompts for common behavioral questions and helps you structure your answers into Situation, Task, Action, Result. Get instant feedback on clarity and impact!\n\n[Show screen recording of feature]\n\n#CareerStack #MockInterview"],
        ["New Grads & Upskillers: Reflect on academic projects, internships, or even volunteer experiences. Identify situations where you faced a challenge, outline your actions, and quantify the positive results. Every experience can be a STAR story.\n\n#NewGrad #Upskill #InterviewSkills"],
        ["Pro Tip: Don't just narrate; emphasize what you LEARNED. Recruiters want to see growth mindset and self-awareness. Even failures can become powerful learning moments when framed correctly.\n\nReply with a challenging situation you overcame (work or personal!) 👇\n\n#GrowthMindset #InterviewStrategy"],
        ["🎁 FREE: Career Stack's 'STAR Method Mastery' Workbook\n\nIncludes:\n✓ 20 common behavioral questions\n✓ Fill-in-the-blank STAR templates\n✓ Examples of strong & weak answers\n\nDM 'STARMASTER' to shine bright! ⭐\n\n#Freebie #CareerTools"],
        ["Tuesday Tip: Your stories are your data in behavioral interviews. Make them compelling, concise, and focused on the positive outcome. Practice makes perfect!\n\n#InterviewSuccess #JobSearch"]
    ]

    # Day 10: Technical Interviews (General)
    posts_data['10'] = [
        ["🧵 Technical interviews can be daunting, but they're also an opportunity to showcase your problem-solving skills and critical thinking.\n\nHere's a strategy to approach technical challenges with confidence. 1/5\n\n#TechnicalInterview #ProblemSolving"],
        ["Poll: What aspect of technical interviews causes you the most anxiety?\n\nA) Coding challenges\nB) System design\nC) Explaining my thought process\nD) All of it! 😱\n\n#TechJobs #InterviewAnxiety", "poll"],
        ["🎥 LIVE DEMO: Whiteboarding with Career Stack!\n\nOur 'Tech Interview Simulator' offers interactive whiteboarding features for coding challenges and guides you through structuring your system design answers, helping you vocalize your thought process effectively.\n\n[Show screen recording of feature]\n\n#CareerStack #CodingInterview"],
        ["Upskillers & Career Switchers: Focus on understanding fundamental concepts. For upskillers, demonstrate how your new skills apply to real-world problems. For switchers, highlight how your transferable problem-solving skills are relevant.\n\n#Upskill #CareerChange #TechInterview"],
        ["Pro Tip: Always clarify the question before you start. Ask about constraints, edge cases, and expected scale. This shows thoughtful problem-solving and can save you from going down the wrong path.\n\nReply with a technical interview tip that helped you 👇\n\n#InterviewStrategy #TechSkills"],
        ["🎁 FREE: Career Stack's 'Technical Interview Navigator'\n\nIncludes:\n✓ Common technical question types\n✓ Strategy for coding & system design\n✓ How to ask clarifying questions\n\nDM 'TECHNAV' to confidently tackle any challenge! 🧭\n\n#Freebie #CareerTools"],
        ["Wednesday Wisdom: Technical interviews assess how you think, not just what you know. Showcase your process, your logic, and your ability to learn.\n\n#InterviewSuccess #GrowthMindset"]
    ]

    # Day 11: Interview Follow-up & Thank You Notes
    posts_data['11'] = [
        ["🧵 The interview isn't over until you send the follow-up. A well-crafted thank-you note can reinforce your interest and leave a lasting positive impression.\n\nHere's how to write a thank-you note that stands out. 1/4\n\n#ThankYouNote #InterviewTips"],
        ["Poll: How long after an interview do you send a thank-you note?\n\nA) Within 24 hours\nB) Within 48 hours\nC) A few days later\nD) I don't usually send one 😬\n\n#JobSearchEtiquette #CareerAdvice", "poll"],
        ["🎥 LIVE DEMO: Crafting Follow-ups with Career Stack!\n\nOur 'Follow-up Assistant' generates personalized thank-you note templates, incorporating specific points from your interview conversation to make your message memorable and impactful.\n\n[Show screen recording of feature]\n\n#CareerStack #JobSearchTools"],
        ["Job Seekers & New Grads: Reiterate your enthusiasm for the role and briefly mention how your skills directly address a need discussed in the interview. This shows active listening and reinforces your fit.\n\n#JobSearchStrategy #NewGradTips"],
        ["Pro Tip: Send individual thank-you notes to each person you interviewed with. Reference specific points discussed with them. Generic notes are easily forgotten. Personalization is key.\n\nReply with one unique thing you always include in your thank-you notes 👇\n\n#InterviewFollowUp #Professionalism"],
        ["🎁 FREE: Career Stack's 'Post-Interview Power-Up' Kit\n\nIncludes:\n✓ Thank-you note templates (personalized)\n✓ Follow-up email schedule\n✓ Rejection response strategies\n\nDM 'FOLLOWUP' to seal the deal! 💌\n\n#Freebie #CareerTools"],
        ["Thursday Thought: The little things make a big difference. A thoughtful follow-up shows professionalism, attention to detail, and genuine interest – qualities every employer values.\n\n#CareerSuccess #JobApplication"]
    ]

    # Day 12: Salary Research & Understanding Your Value
    posts_data['12'] = [
        ["🧵 'What are your salary expectations?' A loaded question. But knowing your worth before you negotiate is your superpower.\n\nHere's how to research market rates and confidently articulate your value. 1/6\n\n#SalaryNegotiation #KnowYourWorth"],
        ["Poll: How do you typically research salary ranges for a new role?\n\nA) Glassdoor/LinkedIn Salary\nB) Industry contacts/network\nC) Professional recruiters\nD) I just pick a number! 🤷‍♀️\n\n#Compensation #CareerAdvice", "poll"],
        ["🎥 LIVE DEMO: Salary Research with Career Stack!\n\nOur 'Salary Insights' tool aggregates real-time market data for your target role, industry, and location, giving you a clear range to inform your negotiation strategy.\n\n[Show screen recording of feature]\n\n#CareerStack #SalaryResearch"],
        ["Job Seekers & Career Switchers: Research not just your role, but your industry and location. Cost of living varies wildly. For switchers, find roles that value your transferable skills, and use that as leverage.\n\n#CareerChange #JobSearchStrategy"],
        ["Pro Tip: Don't give a specific number early on. Always provide a range, or state you're looking for compensation commensurate with your experience and the market rate for the role.\n\nReply with your favorite (or least favorite!) salary negotiation tip 👇\n\n#NegotiationTips #CareerManagement"],
        ["🎁 FREE: Career Stack's 'Salary Navigator' Worksheet\n\nIncludes:\n✓ Market research checklist\n✓ Calculating your total compensation\n✓ Practice negotiation scripts\n\nDM 'SALARYNAV' to unlock your earning potential! 💰\n\n#Freebie #CareerTools"],
        ["Friday Focus: Your value isn't just your current salary; it's what you bring to the table. Arm yourself with data, and advocate for what you deserve.\n\n#SalaryTalk #ProfessionalDevelopment"]
    ]

    # Day 13: Mock Interviews & Feedback
    posts_data['13'] = [
        ["🧵 Practice makes perfect, especially for interviews. But not all practice is equal. Targeted feedback is the secret weapon.\n\nHere's how mock interviews can elevate your performance from good to outstanding. 1/5\n\n#MockInterview #InterviewPrep"],
        ["Poll: How do you prepare for interviews?\n\nA) Solo practice/mirror\nB) With a friend/mentor\nC) Online mock interview tools\nD) I just prepare answers mentally\n\n#InterviewSkills #CareerGrowth", "poll"],
        ["🎥 LIVE DEMO: Get Feedback with Career Stack!\n\nOur 'Mock Interview Platform' records your practice sessions and provides AI-powered feedback on your delivery, content, and even non-verbal cues. Pinpoint areas for improvement instantly!\n\n[Show screen recording of feature]\n\n#CareerStack #InterviewFeedback"],
        ["New Grads & Upskillers: Focus on mock interviews for common questions and industry-specific scenarios. For new grads, practice articulating academic projects. For upskillers, rehearse explaining how your new skills apply.\n\n#NewGrad #Upskill #InterviewPractice"],
        ["Pro Tip: Treat mock interviews like the real thing. Dress professionally, find a quiet space, and take notes. The more realistic your practice, the better prepared you'll be for game day.\n\nReply with one interview question you always struggle with 👇\n\n#InterviewStrategy #JobSearchTips"],
        ["🎁 FREE: Career Stack's 'Interview Feedback Framework'\n\nIncludes:\n✓ Self-assessment checklist\n✓ Peer review guide\n✓ Common feedback areas & how to address them\n\nDM 'FEEDBACK' to refine your skills! 🎯\n\n#Freebie #CareerTools"],
        ["Saturday Success: Confidence isn't born; it's built through preparation. Every mock interview, every piece of feedback, brings you closer to your dream job.\n\n#InterviewReady #CareerManagement"]
    ]

    # Day 14: Post-Interview Reflection & Next Steps
    posts_data['14'] = [
        ["🧵 The interview is done, but your work isn't. Reflecting on your performance and strategizing next steps is crucial for continuous improvement.\n\nHere's how to turn every interview into a learning opportunity. 1/4\n\n#InterviewReflection #ContinuousImprovement"],
        ["Poll: After an interview, do you usually...\n\nA) Review your answers & performance\nB) Just wait for news\nC) Start prepping for the next one\nD) Try to forget it! 😅\n\n#JobSearchStrategy #CareerDevelopment", "poll"],
        ["🎥 LIVE DEMO: Interview Analysis in Career Stack!\n\nOur 'Interview Debriefer' helps you systematically review your interview, log questions asked, self-assess your responses, and identify areas for improvement, turning every experience into actionable insights.\n\n[Show screen recording of feature]\n\n#CareerStack #InterviewAnalysis"],
        ["All Audiences: Did you clearly articulate your value? Did you answer the questions directly? What could you have done better? Use these reflections to refine your approach for future opportunities.\n\n#JobSearchTips #LearningJourney"],
        ["Pro Tip: If you receive a rejection, politely ask for feedback. Not all companies provide it, but those that do offer invaluable insights that can accelerate your learning and future success.\n\nReply with one thing you learned from a past interview experience 👇\n\n#FeedbackLoop #CareerGrowth"],
        ["🎁 FREE: Career Stack's 'Interview Reflection Journal' Template\n\nIncludes:\n✓ Structured prompts for self-assessment\n✓ Space to log questions & answers\n✓ Action plan for next steps\n\nDM 'REFLECT' to maximize your learning! 📝\n\n#Freebie #CareerTools"],
        ["Sunday Reset: Every interview, successful or not, is a step forward. Embrace the learning, refine your strategy, and stay resilient. Your next opportunity is waiting.\n\n#Resilience #JobSearchMotivation"]
    ]

    # Day 15: Identifying & Closing Skill Gaps
    posts_data['15'] = [
        ["🧵 The skills market is constantly evolving. Staying competitive means proactively identifying and closing your skill gaps.\n\nHere's how to assess your current abilities and build a strategic upskilling plan. 1/6\n\n#SkillGap #Upskilling"],
        ["Poll: What's your biggest challenge in upskilling?\n\nA) Knowing what skills are in demand\nB) Finding reliable learning resources\nC) Lack of time/motivation\nD) Cost of courses/certifications\n\n#CareerDevelopment #Learning", "poll"],
        ["🎥 LIVE DEMO: Skill Gap Analysis with Career Stack!\n\nOur 'Skill Analyzer' compares your current skill set to your target roles and identifies critical gaps. It then recommends personalized learning resources to help you bridge those gaps effectively.\n\n[Show screen recording of feature]\n\n#CareerStack #SkillDevelopment"],
        ["Upskillers & Career Switchers: Focus on skills that are both in-demand and align with your interests. For upskillers, consider adjacent skills that complement your existing expertise. For switchers, prioritize foundational skills for your new field.\n\n#CareerChange #Upskill #LearningJourney"],
        ["Pro Tip: Prioritize 'T-shaped' skills. Deep expertise in one area (the vertical bar) combined with broad foundational knowledge across related fields (the horizontal bar) makes you highly adaptable and valuable.\n\nReply with one skill you want to acquire this year 👇\n\n#FutureOfWork #SkillSet"],
        ["🎁 FREE: Career Stack's 'Personalized Learning Roadmap' Template\n\nIncludes:\n✓ Skill assessment framework\n✓ Resource curation guide\n✓ Progress tracking sheet\n\nDM 'LEARNROADMAP' to master your future! 🗺️\n\n#Freebie #CareerTools"],
        ["Monday Motivation: Invest in yourself. Your skills are your greatest asset, and continuous learning is the currency of career growth. Stay curious, stay competitive.\n\n#LifelongLearning #CareerGrowth"]
    ]

    # Day 16: Mentorship vs. Sponsorship
    posts_data['16'] = [
        ["🧵 Mentors offer advice, but sponsors open doors. Understanding the difference and cultivating both relationships is crucial for career acceleration.\n\nHere's how to build a powerful support network. 1/5\n\n#Mentorship #Sponsorship"],
        ["Poll: Do you have a mentor?\n\nA) Yes, formal mentor\nB) Yes, informal mentor\nC) No, but I'm looking\nD) No, and not sure I need one\n\n#CareerNetworking #ProfessionalDevelopment", "poll"],
        ["🎥 LIVE DEMO: Tracking Your Network with Career Stack!\n\nOur 'Network Navigator' feature helps you identify potential mentors and sponsors within your existing connections, track your interactions, and strategically nurture these vital relationships for long-term career support.\n\n[Show screen recording of feature]\n\n#CareerStack #NetworkingTools"],
        ["All Audiences: Mentors provide guidance and share wisdom. Sponsors, however, actively advocate for you, putting your name forward for opportunities. Seek both to truly accelerate your career trajectory.\n\n#CareerAdvice #NetworkingStrategy"],
        ["Pro Tip: Don't explicitly ask someone to be your mentor/sponsor initially. Focus on building a genuine relationship, seeking advice, and demonstrating your potential. The relationship will evolve naturally.\n\nReply with one quality you look for in a mentor 👇\n\n#CareerSupport #ProfessionalGrowth"],
        ["🎁 FREE: Career Stack's 'Mentor/Sponsor Outreach' Kit\n\nIncludes:\n✓ Outreach email templates\n✓ Conversation starters\n✓ Relationship nurturing tips\n\nDM 'GUIDANCE' to build your circle of influence! 🤝\n\n#Freebie #CareerTools"],
        ["Tuesday Thought: You don't have to navigate your career alone. A strong network, built on genuine relationships, is your secret weapon for growth and opportunity.\n\n#Community #CareerJourney"]
    ]

    # Day 17: Personal Branding & Online Presence
    posts_data['17'] = [
        ["🧵 Your personal brand is what people say about you when you're not in the room. In today's digital world, that 'room' is online.\n\nHere's how to cultivate an authentic and impactful professional online presence. 1/6\n\n#PersonalBranding #LinkedInTips"],
        ["Poll: How often do you update your LinkedIn profile?\n\nA) Monthly/Quarterly\nB) Annually\nC) Only when job searching\nD) Never! 🙈\n\n#OnlinePresence #CareerMarketing", "poll"],
        ["🎥 LIVE DEMO: Optimize Your Brand with Career Stack!\n\nOur 'Brand Builder' feature helps you define your unique value proposition, suggests keywords for your LinkedIn profile, and provides content ideas to showcase your expertise and attract opportunities.\n\n[Show screen recording of feature]\n\n#CareerStack #LinkedInOptimization"],
        ["All Audiences: Consistency is key. Ensure your resume, LinkedIn, and any other professional platforms tell a cohesive story. Your online presence should reflect your career aspirations and highlight your unique strengths.\n\n#CareerAdvice #ProfessionalDevelopment"],
        ["Pro Tip: Engage thoughtfully on professional platforms. Share insightful articles, comment on industry posts, and connect with peers and leaders. Active engagement boosts visibility and establishes you as a thought leader.\n\nReply with one word that describes your ideal personal brand 👇\n\n#ThoughtLeadership #OnlineNetworking"],
        ["🎁 FREE: Career Stack's 'Personal Brand Blueprint'\n\nIncludes:\n✓ Personal branding workbook\n✓ LinkedIn headline formulas\n✓ Content creation prompts\n\nDM 'BRANDME' to stand out! ✨\n\n#Freebie #CareerTools"],
        ["Wednesday Wisdom: Your online presence is your 24/7 advocate. Invest in it, nurture it, and let it open doors for your career.\n\n#DigitalFootprint #CareerSuccess"]
    ]

    # Day 18: Strategic Career Pivoting & Transition
    posts_data['18'] = [
        ["🧵 Considering a career pivot? It's not about starting over, but strategically leveraging your existing skills in a new direction.\n\nHere's a roadmap for making a successful career transition. 1/7\n\n#CareerPivot #CareerChange"],
        ["Poll: What's your biggest fear about pivoting careers?\n\nA) Losing salary/seniority\nB) Lack of relevant experience\nC) The unknown/starting fresh\nD) Not sure if it's the right move\n\n#CareerTransition #NewBeginnings", "poll"],
        ["🎥 LIVE DEMO: Mapping Your Pivot with Career Stack!\n\nOur 'Pivot Planner' tool helps you identify transferable skills from your current role to your target industry, suggests relevant upskilling paths, and connects you with professionals who've made similar transitions.\n\n[Show screen recording of feature]\n\n#CareerStack #TransitionStrategist"],
        ["Career Switchers & Upskillers: Identify the core competencies of your target role. What skills do you already possess that are foundational? What new skills do you need to acquire? Create a bridge between your past and future.\n\n#Upskill #CareerChangeTips"],
        ["Pro Tip: Conduct informational interviews with people in your target role/industry. Learn about their day-to-day, challenges, and required skills. This intelligence is invaluable for validating your pivot and refining your strategy.\n\nReply with one industry you're curious about pivoting into 👇\n\n#InformationalInterview #CareerAdvice"],
        ["🎁 FREE: Career Stack's 'Pivot Success Playbook'\n\nIncludes:\n✓ Transferable skills worksheet\n✓ Industry research template\n✓ Small-step action plan\n\nDM 'PIVOT' to confidently make your move! 🚀\n\n#Freebie #CareerTools"],
        ["Thursday Thought: A career pivot isn't a retreat; it's a strategic advance. Embrace the challenge, plan your steps, and build the career that truly fulfills you.\n\n#Fulfillment #CareerJourney"]
    ]

    # Day 19: Managing Up & Building Influence
    posts_data['19'] = [
        ["🧵 Building influence isn't about authority; it's about strategic communication and adding value.\n\nHere's how to effectively 'manage up' and become an indispensable asset in any organization. 1/5\n\n#ManagingUp #CareerGrowth"],
        ["Poll: What's your biggest challenge in influencing decision-makers?\n\nA) Getting my ideas heard\nB) Aligning with their priorities\nC) Navigating office politics\nD) Lack of confidence\n\n#LeadershipSkills #ProfessionalDevelopment", "poll"],
        ["🎥 LIVE DEMO: Stakeholder Mapping with Career Stack!\n\nOur 'Influence Mapper' helps you identify key stakeholders, understand their priorities, and strategize communication approaches to effectively build rapport and gain buy-in for your initiatives.\n\n[Show screen recording of feature]\n\n#CareerStack #InfluenceBuilder"],
        ["All Audiences: Understand your manager's priorities and challenges. How can you proactively support them? Anticipate needs, provide solutions, and communicate effectively. This builds trust and demonstrates your strategic value.\n\n#CareerAdvice #CommunicationSkills"],
        ["Pro Tip: Focus on solutions, not just problems. When presenting an issue, always come prepared with potential solutions and their potential impact. This positions you as a problem-solver and a strategic thinker.\n\nReply with one way you've successfully influenced a decision at work 👇\n\n#ProblemSolving #WorkplaceTips"],
        ["🎁 FREE: Career Stack's 'Influence & Impact' Blueprint\n\nIncludes:\n✓ Stakeholder analysis worksheet\n✓ Communication strategy guide\n✓ Value-add framework\n\nDM 'INFLUENCE' to amplify your voice! 🗣️\n\n#Freebie #CareerTools"],
        ["Friday Focus: Your career trajectory is often shaped by your ability to influence. Master this skill, and unlock new levels of impact and leadership.\n\n#LeadershipJourney #CareerSuccess"]
    ]

    # Day 20: Work-Life Integration & Burnout Prevention
    posts_data['20'] = [
        ["🧵 Work-life balance is a myth; work-life integration is the reality. Creating harmony between your professional and personal life is key to sustained success and preventing burnout.\n\nHere's how to design a life that supports both your career and well-being. 1/6\n\n#WorkLifeIntegration #BurnoutPrevention"],
        ["Poll: How would you rate your current work-life integration?\n\nA) Harmonious! 😊\nB) Room for improvement\nC) Constantly juggling 😫\nD) What balance?! Send help! 🚨\n\n#Wellbeing #CareerSustainability", "poll"],
        ["🎥 LIVE DEMO: Personal Energy Audit with Career Stack!\n\nOur 'Wellbeing Tracker' helps you identify your energy drains and boosts, allowing you to optimize your schedule for peak performance and personal fulfillment. Track work hours, personal time, and energy levels.\n\n[Show screen recording of feature]\n\n#CareerStack #SelfCare"],
        ["Returning Moms & All Audiences: Boundaries are crucial. Clearly define work hours and personal time. Communicate these boundaries to colleagues and family. Prioritize self-care rituals to recharge.\n\n#ReturnToWork #Boundaries #SelfCareTips"],
        ["Pro Tip: Batch similar tasks. Dedicate specific blocks of time for emails, meetings, deep work, and creative tasks. This minimizes context switching and boosts efficiency, freeing up mental space.\n\nReply with one self-care practice that helps you recharge 👇\n\n#ProductivityHack #MentalHealth"],
        ["🎁 FREE: Career Stack's 'Burnout Buster' Workbook\n\nIncludes:\n✓ Energy audit worksheet\n✓ Boundary setting guide\n✓ Self-care idea bank\n\nDM 'BURNOUT' to reclaim your peace! 🧘‍♀️\n\n#Freebie #Wellbeing"],
        ["Saturday Reset: Your career is a marathon, not a sprint. Prioritize your well-being, integrate your life, and build a sustainable path to success. You deserve both achievement and peace.\n\n#SustainableCareer #Mindfulness"]
    ]

    # Day 21: Week 3 Review & Future Planning
    posts_data['21'] = [
        ["🧵 Week 3 Recap: We've dived deep into strategic career growth, skill development, mentorship, personal branding, pivoting, and work-life integration. \n\nNow, let's consolidate your learnings and plan for an impactful Week 4. 1/4\n\n#WeeklyReview #CareerPlanning"],
        ["Poll: What was your BIGGEST takeaway from Week 3?\n\nA) Importance of upskilling\nB) Power of mentorship/sponsorship\nC) Impact of personal branding\nD) Value of work-life integration\n\n#LearningJourney #CareerGrowth", "poll"],
        ["🎥 LIVE DEMO: Progress Review in Career Stack!\n\nOur 'Growth Dashboard' provides a visual overview of your skill development, networking efforts, and goal progression. See how far you've come and set clear objectives for the week ahead.\n\n[Show screen recording of feature]\n\n#CareerStack #ProgressTracker"],
        ["All Audiences: Take time this Sunday to review your notes, update your Career Stack goals, and reflect on how these strategies apply to your unique situation. Continuous self-assessment is key to sustained growth.\n\n#SelfReflection #CareerDevelopment"],
        ["Pro Tip: Don't just plan; schedule. Block out time in your calendar for skill development, networking activities, and personal branding efforts. What gets scheduled gets done!\n\nReply with one goal you're setting for Week 4 👇\n\n#GoalSetting #ProductivityTips"],
        ["🎁 FREE: Career Stack's 'Week Ahead Planner' Template\n\nIncludes:\n✓ Daily career action checklist\n✓ Weekly goal setting prompts\n✓ Reflection questions\n\nDM 'PLANNER' to make Week 4 your best yet! 🗓️\n\n#Freebie #CareerTools"],
        ["Sunday Recharge: A clear plan fuels confident action. Take a moment to celebrate your progress, then set your sights on the next stage of your career journey.\n\n#CareerJourney #Motivation"]
    ]

    # Day 22: Advanced Networking Strategies
    posts_data['22'] = [
        ["🧵 Networking isn't about collecting business cards; it's about building genuine relationships that fuel your career.\n\nHere's how to move beyond superficial connections and cultivate a powerful, authentic network. 1/7\n\n#NetworkingStrategy #AuthenticConnections"],
        ["Poll: What's your preferred method for professional networking?\n\nA) In-person events/conferences\nB) LinkedIn/online platforms\nC) Informational interviews\nD) Through mutual connections/referrals\n\n#CareerNetworking #RelationshipBuilding", "poll"],
        ["🎥 LIVE DEMO: Relationship Nurturing with Career Stack!\n\nOur 'Network CRM' helps you track interactions, set follow-up reminders, and log key insights about your connections, ensuring you build meaningful relationships, not just contacts.\n\n[Show screen recording of feature]\n\n#CareerStack #NetworkingCRM"],
        ["All Audiences: Approach networking with a 'give first' mindset. How can you offer value to others? Share relevant resources, make introductions, or offer support. Reciprocity is the foundation of strong relationships.\n\n#GiveFirst #ProfessionalConnections"],
        ["Pro Tip: Follow up promptly and personalize your messages. Referencing a specific point from your conversation shows attentiveness and respect. Avoid generic \"checking-in\" messages.\n\nReply with your favorite networking success story 👇\n\n#NetworkingTips #CareerAdvice"],
        ["🎁 FREE: Career Stack's 'Networking Masterclass' Guide\n\nIncludes:\n✓ Strategies for introverts\n✓ Conversation starters for any event\n✓ Long-term relationship building techniques\n\nDM 'NETWORKPRO' to become a master connector! 🤝\n\n#Freebie #CareerTools"],
        ["Monday Motivation: Your network is your net worth. Invest time and effort into cultivating genuine connections, and watch your career opportunities multiply.\n\n#CareerSuccess #RelationshipGoals"]
    ]

    # Day 23: The Art of Informational Interviews
    posts_data['23'] = [
        ["🧵 Informational interviews are your secret weapon for career exploration, validation, and unlocking hidden opportunities.\n\nHere's how to conduct them effectively to gain invaluable insights and expand your network. 1/6\n\n#InformationalInterview #CareerExploration"],
        ["Poll: Have you ever conducted an informational interview?\n\nA) Yes, regularly!\nB) Yes, a few times\nC) No, but I'm curious\nD) No, and I'm intimidated by them 😬\n\n#CareerDiscovery #NetworkingTips", "poll"],
        ["🎥 LIVE DEMO: Prepping for Info Interviews with Career Stack!\n\nOur 'Interview Question Generator' creates thoughtful, open-ended questions based on your target industry and the interviewee's profile, ensuring you make the most of every conversation.\n\n[Show screen recording of feature]\n\n#CareerStack #InterviewPrep"],
        ["New Grads & Career Switchers: These are invaluable for gaining industry insights, understanding day-to-day realities, and identifying potential career paths. It's about learning, not asking for a job directly.\n\n#NewGrad #CareerChange #CareerInsights"],
        ["Pro Tip: Do your homework! Research the person and their company thoroughly. Ask specific, insightful questions that show you've invested time and are genuinely interested. This leaves a strong impression.\n\nReply with one question you'd love to ask a professional in your dream role 👇\n\n#ResearchSkills #CareerAdvice"],
        ["🎁 FREE: Career Stack's 'Informational Interview Blueprint'\n\nIncludes:\n✓ Outreach templates\n✓ 20 insightful questions to ask\n✓ Follow-up strategy\n\nDM 'INFOBP' to open new doors! 🚪\n\n#Freebie #CareerTools"],
        ["Tuesday Tip: The best way to predict your career future is to go out and meet the people living it. Informational interviews are your roadmap to clarity and connection.\n\n#CareerPlanning #NetworkingSuccess"]
    ]

    # Day 24: Advanced Salary Negotiation Tactics
    posts_data['24'] = [
        ["🧵 Salary negotiation isn't just about getting more money; it's about confidently articulating your value and securing fair compensation.\n\nHere are advanced tactics to maximize your earning potential and secure the package you deserve. 1/8\n\n#SalaryNegotiation #KnowYourWorth"],
        ["Poll: What's your biggest fear during salary negotiation?\n\nA) Sounding greedy\nB) Getting the offer rescinded\nC) Not knowing my market value\nD) Just being uncomfortable! 😩\n\n#Compensation #CareerAdvancement", "poll"],
        ["🎥 LIVE DEMO: Negotiation Prep with Career Stack!\n\nOur 'Offer Analyzer' helps you compare different job offers, break down total compensation (salary, bonus, benefits, equity), and generates a personalized counter-offer strategy based on market data.\n\n[Show screen recording of feature]\n\n#CareerStack #OfferNegotiation"],
        ["Job Seekers & Upskillers: Focus on the *total compensation package*, not just base salary. Consider health benefits, retirement plans, equity, PTO, and professional development opportunities. Everything is negotiable.\n\n#JobSearchTips #TotalCompensation"],
        ["Pro Tip: Never accept the first offer immediately. Express enthusiasm, then ask for time to review the details. This creates space for thoughtful consideration and a well-prepared counter-offer.\n\nReply with one non-monetary benefit you'd negotiate for 👇\n\n#NegotiationTactics #CareerAdvice"],
        ["🎁 FREE: Career Stack's 'Advanced Negotiation Playbook'\n\nIncludes:\n✓ Counter-offer scripts\n✓ Benefit comparison worksheet\n✓ Handling lowball offers\n\nDM 'NEGOTIATEPRO' to seal your dream deal! 💸\n\n#Freebie #CareerTools"],
        ["Wednesday Wisdom: Negotiation is a conversation about value. Understand yours, articulate it clearly, and confidently advocate for the compensation that reflects it.\n\n#ValueProposition #CareerSuccess"]
    ]

    # Day 25: Long-Term Career Planning & Goal Setting
    posts_data['25'] = [
        ["🧵 Your career isn't a destination; it's a journey. Strategic long-term planning ensures you're always moving towards your ultimate vision, adapting to new opportunities along the way.\n\nHere's how to map out your career trajectory. 1/6\n\n#CareerPlanning #GoalSetting"],
        ["Poll: How often do you formally review and update your long-term career goals?\n\nA) Annually\nB) Every few years\nC) Never, it feels too overwhelming\nD) Only when prompted by a job change\n\n#LongTermGoals #CareerStrategy", "poll"],
        ["🎥 LIVE DEMO: Your Career Roadmap with Career Stack!\n\nOur 'Career Planner' helps you define short-term milestones and long-term aspirations, identifying necessary skills, experiences, and connections for each stage, creating a visual roadmap to your dream career.\n\n[Show screen recording of feature]\n\n#CareerStack #CareerRoadmap"],
        ["All Audiences: Start with your 'why'. What impact do you want to make? What values drive you? This clarity forms the foundation of a meaningful career. Break your big vision into smaller, actionable steps.\n\n#PurposeDrivenCareer #VisionBoard"],
        ["Pro Tip: Your career plan should be flexible. Life happens, industries shift, and new opportunities emerge. Regularly review and adjust your roadmap to stay agile and responsive.\n\nReply with one big career goal you have for the next 5 years 👇\n\n#AgileCareer #FuturePlanning"],
        ["🎁 FREE: Career Stack's 'Ultimate Career Planning Workbook'\n\nIncludes:\n✓ Vision setting exercises\n✓ SMART goal templates\n✓ Skill development trackers\n\nDM 'CAREERMAP' to chart your course! 🧭\n\n#Freebie #CareerTools"],
        ["Thursday Thought: The best way to predict the future is to create it. With a clear vision and a flexible plan, your career journey will be intentional and fulfilling.\n\n#IntentionalLiving #CareerFulfillment"]
    ]

    # Day 26: Financial Literacy for Career Stability
    posts_data['26'] = [
        ["🧵 Financial literacy isn't just for investors; it's a cornerstone of career stability and empowerment.\n\nUnderstanding your money empowers your career choices and builds resilience. 1/5\n\n#FinancialLiteracy #CareerStability"],
        ["Poll: How confident are you in managing your personal finances for career changes/breaks?\n\nA) Very confident! 💰\nB) Somewhat, I have a basic plan\nC) Not confident at all 😬\nD) I avoid looking at my bank account! 😂\n\n#FinancialWellness #CareerResilience", "poll"],
        ["🎥 LIVE DEMO: Budgeting for Career Growth with Career Stack!\n\nOur 'Financial Planner' helps you visualize how career moves (e.g., taking a lower-paying role for skill acquisition, a sabbatical) impact your finances, ensuring you make informed decisions.\n\n[Show screen recording of feature]\n\n#CareerStack #FinancialPlanning"],
        ["All Audiences: An emergency fund is non-negotiable. Aim for 3-6 months of living expenses. This cushion provides invaluable security during job searches, career pivots, or unexpected life events, reducing financial stress.\n\n#EmergencyFund #FinancialFreedom"],
        ["Pro Tip: Automate your savings and investments. 'Pay yourself first' ensures your financial goals are met consistently, building wealth and providing stability that supports bolder career moves.\n\nReply with one financial habit you want to adopt this year 👇\n\n#MoneyManagement #Investment"],
        ["🎁 FREE: Career Stack's 'Career Finance Toolkit'\n\nIncludes:\n✓ Budgeting templates for career transitions\n✓ Emergency fund calculator\n✓ Resources for financial wellness\n\nDM 'FINANCEFIT' to empower your career! 📈\n\n#Freebie #WealthBuilding"],
        ["Friday Focus: Your career and finances are deeply intertwined. Building financial strength provides the freedom and flexibility to pursue your ideal career path, without compromise.\n\n#FinancialHealth #CareerEmpowerment"]
    ]

    # Day 27: Personal Development & Continuous Learning
    posts_data['27'] = [
        ["🧵 Your greatest competitive advantage is your ability to learn and grow. Personal development isn't a luxury; it's a necessity for thriving in any career.\n\nHere's how to make continuous learning a cornerstone of your professional journey. 1/6\n\n#PersonalDevelopment #ContinuousLearning"],
        ["Poll: What's your preferred method for continuous learning?\n\nA) Online courses/certifications\nB) Reading books/articles\nC) Mentorship/Coaching\nD) Learning on the job/projects\n\n#Upskilling #GrowthMindset", "poll"],
        ["🎥 LIVE DEMO: Tracking Your Growth with Career Stack!\n\nOur 'Learning Log' helps you track new skills acquired, courses completed, and insights gained from mentors or projects. Visualize your growth journey and identify your next learning objective.\n\n[Show screen recording of feature]\n\n#CareerStack #LearningTracker"],
        ["Upskillers & All Audiences: Be intentional about your learning. Don't just consume information; apply it. Seek opportunities to practice new skills, whether in projects, volunteer work, or your current role. Application solidifies learning.\n\n#SkillApplication #LearningByDoing"],
        ["Pro Tip: Dedicate a small, consistent amount of time each day or week to learning. Even 15-30 minutes can add up significantly over time. Consistency beats intensity for long-term growth.\n\nReply with one new thing you learned recently (career or personal!) 👇\n\n#MicroLearning #LifelongLearner"],
        ["🎁 FREE: Career Stack's 'Growth Mindset Workbook'\n\nIncludes:\n✓ Self-reflection prompts\n✓ Learning objective templates\n✓ Habit tracker for continuous growth\n\nDM 'GROWTHSET' to unlock your full potential! 🌱\n\n#Freebie #PersonalGrowth"],
        ["Saturday Wisdom: The most successful professionals are lifelong learners. Embrace curiosity, seek new knowledge, and continuously evolve. Your career will thank you.\n\n#EvolveOrRepeat #CareerSuccess"]
    ]

    # Day 28: Celebrating Your Journey & Next Steps
    posts_data['28'] = [
        ["🧵 We've journeyed through 28 days of career transformation. From resume hacks to negotiation tactics, you've gained invaluable insights.\n\nNow, it's time to celebrate your progress and plan your powerful next steps! 1/4\n\n#CareerJourney #Transformation"],
        ["Poll: What was the MOST impactful insight or tool you discovered in these 28 days?\n\nA) Resume tailoring/ATS\nB) Interview strategies\nC) Networking/Mentorship\nD) Career Stack features\n\n#CareerGrowth #Learnings", "poll"],
        ["🎥 LIVE DEMO: Your 28-Day Career Stack Review!\n\nSee your comprehensive progress dashboard – all your updated resumes, interview practices, networking logs, and skill developments in one place. Your journey, visualized!\n\n[Show screen recording of feature]\n\n#CareerStack #ProgressReport"],
        ["All Audiences: Take a moment to acknowledge your effort and progress. Celebrate the small wins, the new skills, and the connections you've made. This positive reinforcement fuels future success.\n\n#CelebrateSuccess #SelfAppreciation"],
        ["Pro Tip: Don't let this momentum fade. Choose 1-2 key strategies from the past 28 days to consistently implement over the next month. Small, consistent actions lead to significant results.\n\nReply with your #1 career goal for the next 30 days 👇\n\n#GoalSetting #ActionPlan"],
        ["🎁 FREE: Career Stack's 'Next 30 Days Action Plan' Template\n\nIncludes:\n✓ Monthly goal planner\n✓ Habit tracker for career activities\n✓ Resource list for continued learning\n\nDM 'NEXTSTEPS' to keep the momentum going! 🚀\n\n#Freebie #CareerTools"],
        ["Sunday Finale: Your career is a living entity, constantly evolving. Continue to learn, adapt, and proactively shape your path. The journey is yours to command. Go forth and thrive!\n\n#CareerMastery #FutureIsYours"]
    ]


    final_data = {"metadata": posts_data['metadata']}
    for i in range(1, 29): # Loop from day 1 to day 28
        final_data[str(i)] = posts_data[str(i)]

    return final_data

# Generate the content
new_posts = generate_new_career_posts()

# Save to a new JSON file
output_file_path = 'career_posts_28_days_new.json'
with open(output_file_path, 'w', encoding='utf-8') as f:
    json.dump(new_posts, f, indent=2, ensure_ascii=False)

print(f"New career posts generated and saved to {output_file_path}")
