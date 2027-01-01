from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

# Each row: Rank, Org, Type, Website, Career, Research, Current Vacancies,
#           Roles, Fresh Grad, Salary, Email, Direct CV, Notes
rows = [
    # ==================== COMPANIES & STARTUPS (61) ====================
    # --- Original AI/Tech Companies (7-10, 15-19, 29-34) ---
    [7, "Advanced AI Lab Ltd.", "Private AI Research Company", "https://advancedailab.com",
     "https://bdjobs.com/h/details/1558349", "https://advancedailab.com/research",
     "Yes: Applied AI Engineer (LLM RAG agents)", "AI Engineer / Applied Researcher",
     "Yes (strong portfolio matters)",
     "Not disclosed; benefits include provident fund medical", "Via Bdjobs", "Yes",
     "Fundamental AI research + product company; Bangla NLP a plus."],

    [8, "Riseup Labs", "Private AI Innovation Company", "https://riseuplabs.com",
     "https://riseuplabs.com/jobs/", "https://riseuplabs.com/ai-ml/",
     "Yes: AI Engineer (LLM NLP Voice AI)", "AI Engineer / ML Engineer",
     "Yes (but 3+ yrs experience preferred for current role)",
     "Negotiable; comprehensive benefits", "Via career page / CV drop", "Yes",
     "AI-first transformation; custom LLM and RAG pipelines."],

    [9, "Flyte Solutions Ltd.", "Private Enterprise AI Company", "https://flytesolutions.com",
     "https://jobs.smartrecruiters.com/FlyteSolutionsLtd", "https://flytesolutions.com/ai-ml/",
     "Yes: AI/ML Engineer (LLM & NLP)", "AI/ML Engineer",
     "Experience required (3–4 yrs) but strong fresh grads with portfolio may apply",
     "Competitive; not disclosed", "career@flytesolutions.com", "Yes",
     "Enterprise AI; BanglaBERT fine-tuning; RAG pipelines."],

    [10, "Code Studio AI Research Lab", "Research Wing of Tech Company",
     "https://code-studio4.com", "https://code-studio4.com/careers",
     "https://code-studio4.com/research",
     "General application (AI Research Intern)", "AI Research Intern / Researcher",
     "Yes (undergraduate/fresh graduates)",
     "Small performance-based stipend (below BDT 5 000 initially)",
     "Via LinkedIn / Google Form", "Yes",
     "Research-focused; publication opportunities; hybrid Rajshahi."],

    [15, "Labaid AI Ltd.", "Private Healthcare AI Company", "https://labaid.ai",
     "https://bdjobs.com/h/details/1511566", "https://labaid.ai/research",
     "Yes: ML Engineer — Training Pipelines", "ML Engineer / Research Engineer",
     "Experience 1–3 yrs; strong fresh grads may apply", "Negotiable",
     "Via Bdjobs", "Yes",
     "Medical LLM Bangla NLP medical imaging; model-factory role."],

    [16, "Enerzyz", "Private AI Research Company", "https://enerzyz.com",
     "https://nextjobz.com.bd", "https://enerzyz.com/research",
     "Yes: ML Research Intern (paid)", "ML Research Intern", "Yes",
     "Not disclosed", "Via job board", "Yes",
     "RL time-series control theory physics-informed ML CV."],

    [17, "GenMD", "Healthcare AI Company (Stanford spin-off)",
     "https://genmd.ai", "https://www.crawljobs.com", "https://genmd.ai/research",
     "Yes: AI Research Scientist", "AI Research Scientist",
     "Experience preferred but strong fresh grads may apply",
     "BDT 70 000 – 120 000/month", "Via job board", "Yes",
     "AI and data infrastructure for healthcare."],

    [18, "Tether Operations Limited", "Global Crypto/AI Company (Remote)",
     "https://tether.to", "https://tether.recruitee.com", "https://tether.to/research",
     "Yes: AI Research Engineer (LLM & Multi-Modal)", "AI Research Engineer",
     "Experience required (deep expertise)", "Not disclosed", "Via Recruitee",
     "Yes", "100% remote; Chittagong-based candidates eligible."],

    [19, "GAO Group / GAOTECK Inc.", "AI & IoT Venture Studio",
     "https://gaogroup.com", "https://jobbeeper.com", "https://gaogroup.com/research",
     "Yes: Postdoctoral Researcher AI & IoT", "Postdoctoral Researcher",
     "PhD or final-year PhD preferred", "Not disclosed", "Via job board",
     "No (PhD required)", "AI IoT computer vision robotics; remote."],

    [29, "Cloudly Infotech Limited", "Private Tech Company",
     "https://cloudlyinfotech.com",
     "https://www.linkedin.com/company/cloudly-infotech",
     "https://cloudlyinfotech.com/research",
     "Yes: AI/ML Intern (Paid 6 months)", "AI/ML Intern", "Yes",
     "Paid internship (amount not disclosed)", "Via LinkedIn", "Yes",
     "Full-cycle AI/ML projects MLOps model deployment."],

    [30, "Innospace Infotech Ltd.", "Private Tech Company",
     "https://innospace.com.bd", "https://www.fresherzjob.com",
     "https://innospace.com.bd/research",
     "Yes: AI Research Intern", "AI Research Intern",
     "Yes (final-year or fresh graduate)", "Not disclosed", "Via job board",
     "Yes", "LLM development model evaluation retrieval pipelines."],

    [31, "Rippleworks", "Global Nonprofit (Bangladesh projects)",
     "https://rippleworks.org", "https://careers.rippleworks.org",
     "https://rippleworks.org/ai",
     "General application (AI/ML for agriculture)",
     "AI/ML Engineer / Data Scientist", "Yes (fresh graduates encouraged)",
     "Not disclosed", "Via career portal", "Yes",
     "Bangla AI solutions like AgriGPT; satellite data."],

    [32, "nextED Advisors", "Consultancy & AI R&D", "https://nexted.com.bd",
     "https://bdjobslive.com", "https://nexted.com.bd/research",
     "Yes: Intern (Software Engineer — AI R&D)", "AI R&D Intern", "Yes",
     "Not disclosed", "Via job board", "Yes",
     "AI research & development automation transformation."],

    [33, "Madina Group", "Conglomerate (AI Skilled Intern)",
     "https://madinaGroup.com", "https://bdjobs.com", "https://madinaGroup.com/ai",
     "Yes: Intern (AI Skilled)", "AI Intern",
     "Yes (final year or fresh graduates)", "Not disclosed", "Via Bdjobs",
     "Yes", "AI productivity tools; business problem solving."],

    [34, "AI Cines (Bangladesh/Global)", "AI Video/Image Company",
     "https://aicines.com", "https://my.prosple.com", "https://aicines.com/research",
     "Yes: ML Engineer (Intern Jr Grads)", "ML Engineer Intern", "Yes",
     "USD 400–800/month", "Via Prosple", "Yes",
     "Fine-tuning generative models for AI video/image pipeline."],

    # --- 30 Dhaka Software Companies (35-64) ---
    [35, "Brain Station 23 PLC", "Software Development (Fintech, Healthcare, AI)",
     "https://brainstation-23.com", "https://brainstation-23.com/career/",
     "https://brainstation-23.com/ai/ (verify)",
     "Active: Multiple engineering roles", "Associate Software Engineer, Trainee",
     "Yes", "৳32k–45k (Associate SWE)", "career@brainstation-23.com", "Yes",
     "Largest tech company in BD, CMMI Level 3, strong AI wing."],

    [36, "BJIT Ltd.", "Global IT & Enterprise Software",
     "https://www.bjitgroup.com", "https://www.bjitgroup.com/career/",
     "https://www.bjitgroup.com/ai/ (verify)",
     "Active: Cloud/DevOps, D365 Engineer", "Software Engineer, DevOps",
     "Yes", "Not disclosed", "career@bjitgroup.com", "Yes",
     "750+ engineers, Fortune 500 clients, AI/ML projects."],

    [37, "Enosis Solutions", "Software Development & QA (US Clients)",
     "https://www.enosisbd.com", "https://www.enosisbd.com/career/",
     "https://www.enosisbd.com/services/ (verify)",
     "Active: Senior DevOps, QA", "Software Engineer L1, QA Engineer L1",
     "Yes", "৳50k–60k (SWE L1); ৳40k–50k (QA L1)", "Via career page", "Yes",
     "Premier offshore software company, strong QA practice."],

    [38, "Therap (BD) Ltd.", "Healthcare SaaS Product",
     "https://therapbd.com", "https://therapbd.com/career/",
     "https://therapbd.com/research/ (verify)",
     "Active: Platform Engineer, SRE", "Software Engineer, Platform Engineer",
     "Yes (UIU pipeline)", "Competitive, not disclosed", "Via career page", "Yes",
     "US-based SaaS, strong UIU hiring history, ML for LLMs."],

    [39, "Cefalo Bangladesh Ltd.", "Norwegian MNC (Software Services)",
     "https://www.cefalo.com", "https://career.cefalo.com",
     "https://www.cefalo.com/tech/ (verify)",
     "Active: Junior C++ Developer", "Software Engineer, DevOps",
     "Yes (junior talent)", "Competitive; ৳80k+ (mid-level)", "Via career portal", "Yes",
     "Top-paying company, strong engineering culture."],

    [40, "Field Nation", "US Product Company (Dhaka Hub)",
     "https://www.fieldnation.com", "https://www.fieldnation.com/careers",
     "https://www.fieldnation.com/engineering (verify)",
     "Active: Engineering roles", "Software Engineer, Platform Engineer",
     "Yes", "৳170k–220k (Senior); entry varies", "Via careers page", "Yes",
     "US product company, high salary, hybrid work."],

    [41, "Optimizely", "Global Digital Experience Platform",
     "https://www.optimizely.com", "https://careers.optimizely.com",
     "https://www.optimizely.com/engineering (verify)",
     "Active: Developer, Product Manager", "Software Engineer, QA",
     "Yes (early-career roles)", "Not disclosed", "Via careers page", "Yes",
     "Global product company, Dhaka hub, hybrid."],

    [42, "ShopUp (SILQ Group)", "B2B Commerce & Fintech Startup",
     "https://shopup.com.bd", "https://careers.speedinvest.com",
     "https://shopup.com.bd/technology (verify)",
     "Active: Fast Track Internship, QA Engineer", "Software Engineer, QA",
     "Yes (Fast Track for fresh grads)", "Junior ৳50k–70k (top startups)",
     "Via job board", "Yes",
     "Leading startup, Fast Track program for fresh graduates."],

    [43, "Pathao", "Ride-sharing, Logistics, Fintech",
     "https://pathao.com", "https://careers.pathao.com",
     "https://pathao.com/engineering (verify)",
     "Active: AIM Internship 2026", "Software Engineer, Data Analyst",
     "Yes (AIM internship)", "Not disclosed", "Via careers page", "Yes",
     "Top startup, flagship internship program for young talent."],

    [44, "bKash Ltd.", "Fintech / Mobile Financial Services",
     "https://www.bkash.com", "https://www.bkash.com/careers",
     "https://www.bkash.com/technology (verify)",
     "Active: bHive, bTechWhiz, GenNext", "Software Engineer, SRE",
     "Yes (graduate programs)", "Competitive, not disclosed", "Via careers page", "Yes",
     "No. 1 employer, structured programs for fresh graduates."],

    [45, "SELISE Bangladesh", "Swiss Enterprise Software",
     "https://selisegroup.com", "https://selisegroup.com/careers",
     "https://selisegroup.com/engineering (verify)",
     "Active: Support Analyst, SecOps", "Frontend Engineer, Support Analyst",
     "Yes", "Not disclosed", "Via careers page", "Yes",
     "Swiss MNC, Dhaka engineering hub, React roles."],

    [46, "Ollyo", "WordPress/Web Products (Eden, Thrive)",
     "https://ollyo.com", "https://ollyo.com/careers",
     "https://ollyo.com/engineering (verify)",
     "Active: Full-stack, Tech Support", "Full-stack Developer, Tech Support",
     "Yes (entry-level roles)", "৳60k–80k (Full-stack); ৳25k–30k (Support)",
     "Via career page", "Yes",
     "Product company, clear salary ranges for entry roles."],

    [47, "Pridesys IT Ltd.", "ERP Product, CMMI Level 3",
     "https://pridesys.com", "https://pridesys.com/career/",
     "https://pridesys.com/research/ (verify)",
     "Active: DBA, Angular SWE, QA", "Software Engineer (Angular), QA",
     "Yes", "Negotiable; festival bonus", "career@pridesys.com", "Yes",
     "Established ERP company, CMMI Level 3 certified."],

    [48, "Invento Software Ltd.", "Custom Software, Web/Mobile, ERP",
     "https://invento.com.bd", "https://invento.com.bd/career/",
     "https://invento.com.bd/services/ (verify)",
     "Active: Junior Python Developer", "Junior Python Developer, BA",
     "Yes (0–2 yrs accepted)", "৳30k–40k (Junior Python)", "Via LinkedIn / career page", "Yes",
     "Explicitly hires fresh graduates for Python roles."],

    [49, "Dynamic Solution Innovators (DSi)", "Software Engineering (300+ Engineers)",
     "https://www.dsinnovators.com", "https://www.dsinnovators.com/career/",
     "https://www.dsinnovators.com/services/ (verify)",
     "Active: Junior SWE, Junior SQA, Trainee", "Junior Software Engineer, Junior SQA",
     "Yes", "৳30k–40k (Junior SQA)", "Via career page", "Yes",
     "Large engineering team, campus recruitment at BRAC University."],

    [50, "E Soft Limited", "Web, E-commerce, Software Solutions",
     "https://esoft.com.bd", "https://esoft.com.bd/career/",
     "https://esoft.com.bd/services/ (verify)",
     "General application", "Python/FastAPI Developer, QA",
     "Yes", "Not disclosed", "Via career page", "Yes",
     "Tech stack includes Python, FastAPI, Streamlit."],

    [51, "Millennium Information Solution Ltd. (MISL)", "Islamic Core Banking Software",
     "https://www.mislbd.com", "https://www.mislbd.com/career/",
     "https://www.mislbd.com/research/ (verify)",
     "Active: Trainee/Assistant SWE, QA", "Trainee Software Engineer, QA",
     "Yes (fresh graduates encouraged)", "Negotiable; yearly review, 2 festival bonuses",
     "career@mislbd.com", "Yes",
     "Fintech product company, hires fresh graduates."],

    [52, "Polygon Technology", "Digital Product Studio",
     "https://polygontech.com", "https://polygontech.com/careers",
     "https://polygontech.com/engineering (verify)",
     "Active: BA Intern, Cloud/DevOps", "Business Analyst Intern, Frontend Engineer",
     "Yes (internships for recent grads)", "Not disclosed", "Via careers page", "Yes",
     "Product studio, internships for recent graduates."],

    [53, "DevXHub", "Global Software Development",
     "https://www.devxhub.com", "https://www.devxhub.com/career/",
     "https://www.devxhub.com/services/ (verify)",
     "Active: Flutter Intern, WordPress Dev", "Flutter Developer Intern, BA",
     "Yes (internships)", "Not disclosed", "Via career page", "Yes",
     "AI/ML solutions, DevOps, internships available."],

    [54, "ReliSource", "Software & QA Services, Healthcare IT",
     "https://www.relisource.com", "https://www.relisource.com/careers",
     "https://www.relisource.com/ai/ (verify)",
     "Active: SQA Automation, Project Coordinator", "SQA Engineer (Automation)",
     "Yes", "Not disclosed", "career@relisource.com", "Yes",
     "AI/ML projects, mentorship-driven culture."],

    [55, "MazeGeek Technologies BD Ltd.", "Web, Mobile, Cloud, DevOps",
     "https://mazegeek.com", "https://careers.smartrecruiters.com/MazeGeek",
     "https://mazegeek.com/services/ (verify)",
     "Active: Backend SWE (4 positions), AWS Architect", "Software Engineer (Backend)",
     "Yes", "Competitive; 2 festival bonuses", "Via SmartRecruiters", "Yes",
     "AI-based platform for beauty/fashion, backend roles."],

    [56, "Bdtask Limited", "SaaS Products (POS, HRM, School Mgmt)",
     "https://www.bdtask.com", "https://www.bdtask.com/career/",
     "https://www.bdtask.com/research/ (verify)",
     "Active: Junior SWE (Python/Django), AWS", "Junior Software Engineer (Python/Django)",
     "Yes (6 months experience accepted)", "Not disclosed; provident fund, performance bonus",
     "hr@bdtask.com", "Yes",
     "SaaS product company, junior Python/Django roles."],

    [57, "Systech Digital Ltd.", "CMMI Level 3, HRIS/ERP Software",
     "https://www.systechdigital.com", "https://www.systechdigital.com/career/",
     "https://www.systechdigital.com/research/ (verify)",
     "General application", "Software Engineer, Business Development",
     "Yes", "Not disclosed", "Via career page", "Yes",
     "23+ years experience, CMMI Level 3, global clients."],

    [58, "Dcastalia Limited", "Software Development, Web, E-commerce",
     "https://dcastalia.com", "https://dcastalia.com/career/",
     "https://dcastalia.com/services/ (verify)",
     "Active: WordPress Developer", "WordPress Developer, Business Dev",
     "Yes (hires freshers/interns)", "৳35k–60k (WordPress)", "career@dcastalia.com", "Yes",
     "Hires freshers and interns, clear salary range."],

    [59, "Kaz Software", "Custom Software Development (Award-winning)",
     "https://www.kaz.com.bd", "https://www.kaz.com.bd/career",
     "https://www.kaz.com.bd/services/ (verify)",
     "General application; early-career program", "Software Engineer, SQA",
     "Yes (internships & entry-level)", "Internship ~৳15k–18k", "hr@kaz.com.bd", "Yes",
     "Early careers program for students and fresh graduates."],

    [60, "Grameenphone Ltd.", "Telecom; Large Tech & Analytics Teams",
     "https://www.grameenphone.com", "https://www.grameenphone.com/careers",
     "https://www.grameenphone.com/technology (verify)",
     "Active: NBL, Nextern Internship", "Software Engineer, Data Analyst",
     "Yes (fresh graduate programs)", "Competitive; not disclosed",
     "Via careers page", "Yes",
     "Next Business Leader program for fresh graduates."],

    [61, "Robi Axiata PLC", "Telecom; IT, Data, Digital Services",
     "https://www.robi.com.bd", "https://www.robi.com.bd/careers",
     "https://www.robi.com.bd/technology (verify)",
     "Active hiring", "Software Engineer, SQA, Business Analyst",
     "Yes", "Competitive, not disclosed", "Via careers page", "Yes",
     "Second-largest telecom, large IT and data teams."],

    [62, "Samsung R&D Institute Bangladesh", "Global R&D Center (Software & AI)",
     "https://research.samsung.com", "https://research.samsung.com/careers",
     "https://research.samsung.com/ai (verify)",
     "General application / competitive", "Software Engineer, AI Researcher",
     "Yes (top-tier)", "Competitive; not disclosed", "Via careers page", "Yes",
     "World-class R&D center, advanced software and AI roles."],

    [63, "Genex Infosys Limited", "BPO, IT Services, Digital Solutions",
     "https://genexinfosys.com", "https://genexinfosys.com/career/",
     "https://genexinfosys.com/research/ (verify)",
     "General application", "Software Engineer, IT Support, Data Analyst",
     "Yes", "Not disclosed", "Via career page", "Yes",
     "Established IT services company."],

    [64, "Ixora Solution", "Software Development, Web/Mobile",
     "https://ixorasolution.com", "https://ixorasolution.com/career/",
     "https://ixorasolution.com/services/ (verify)",
     "General application", "SQA Engineer, Software Engineer",
     "Yes", "৳50k–60k (SQA reported)", "Via career page", "Yes",
     "Software development company, SQA roles."],

    # --- New 16 Dhaka Companies (65-80) ---
    [65, "DataFluent Analytics", "AI & ML Data Solutions Company",
     "https://datafluentanalytics.com", "https://datafluentanalytics.com/careers/ (verify)",
     "https://datafluentanalytics.com/research/ (verify)",
     "General application", "Data Scientist, ML Engineer, Data Analyst",
     "Yes", "Not disclosed", "info@datafluentanalytics.com (verify)", "Yes",
     "End-to-end AI/ML business solutions; relevant to data science profile."],

    [66, "Singularity Limited", "Software & AI Solutions Company",
     "https://singularity.com.bd", "https://singularity.com.bd/career/ (verify)",
     "https://singularity.com.bd/research/ (verify)",
     "General application", "Software Engineer, AI/ML Developer",
     "Yes", "Not disclosed", "Via career page", "Yes",
     "Next-gen web solutions and AI; Dhaka-based."],

    [67, "Brain Machine.Ai", "AI/ML Startup (Image Processing & Analytics)",
     "https://brainmachine.ai", "https://brainmachine.ai/careers/ (verify)",
     "https://brainmachine.ai/research/ (verify)",
     "General application", "ML Engineer, Computer Vision Engineer",
     "Yes (portfolio matters)", "Not disclosed", "Via website / LinkedIn", "Yes",
     "US-based startup with Dhaka presence; AI for image processing & data analytics."],

    [68, "Ishraak Solutions Limited", "AI/ML Integrated Business Solutions",
     "https://ishraak.com", "https://ishraak.com/career/ (verify)",
     "https://ishraak.com/research/ (verify)",
     "General application", "Software Engineer, AI/ML Engineer",
     "Yes", "Not disclosed", "Via career page", "Yes",
     "AI/ML integrated solutions for business."],

    [69, "CodersBucket", "AI-Powered Software Company",
     "https://codersbucket.com", "https://codersbucket.com/career/ (verify)",
     "https://codersbucket.com/research/ (verify)",
     "General application", "Software Engineer, AI Developer",
     "Yes", "Not disclosed", "Via career page", "Yes",
     "Builds AI-powered software to help businesses scale."],

    [70, "Sigma Solutions", "Research & Software Development Firm",
     "https://sigmasolutions.com.bd", "https://sigmasolutions.com.bd/career/ (verify)",
     "https://sigmasolutions.com.bd/research/ (verify)",
     "General application", "Software Engineer, Researcher",
     "Yes", "Not disclosed", "Via career page", "Yes",
     "Research and software development; business challenges."],

    [71, "VISIE", "Machine Learning Startup",
     "https://visie.ai", "https://visie.ai/careers/ (verify)",
     "https://visie.ai/research/ (verify)",
     "General application", "ML Engineer, Computer Vision Engineer",
     "Yes (strong CV/portfolio)", "Not disclosed", "Via LinkedIn / website", "Yes",
     "Cutting-edge ML startup in Dhaka; CV/ML focus."],

    [72, "Strativ BD Ltd.", "Software Development Company",
     "https://strativ.com", "https://strativ.com/careers/",
     "https://strativ.com/engineering/ (verify)",
     "Active: Junior Software Engineer roles", "Junior Software Engineer, SQA",
     "Yes", "৳25k–35k (Junior SWE)", "Via career page", "Yes",
     "Hires junior software engineers; clear entry salary range."],

    [73, "Bitmorpher Ltd.", "Software Development Company",
     "https://bitmorpher.com", "https://bitmorpher.com/career/ (verify)",
     "https://bitmorpher.com/services/ (verify)",
     "General application", "Software Engineer, Web Developer",
     "Yes", "৳20k–30k (Software Engineer reported)", "Via career page", "Yes",
     "Dhaka-based software company; entry-level roles."],

    [74, "Braincraft Limited", "Technology Company (Mohakhali DOHS)",
     "https://braincraft.io", "https://braincraft.io/careers/ (verify)",
     "https://braincraft.io/research/ (verify)",
     "General application", "Software Engineer, AI/ML Engineer",
     "Yes", "Not disclosed", "Via career page", "Yes",
     "Mohakhali DOHS, Dhaka; technology products."],

    [75, "REVE Systems", "Telecom & VoIP Software (R&D in BD)",
     "https://www.revesoft.com", "https://www.revesoft.com/career/",
     "https://www.revesoft.com/rnd/ (verify)",
     "Active hiring", "Software Engineer, DevOps, QA",
     "Yes", "Not disclosed", "Via career page", "Yes",
     "Singapore HQ with large R&D centers in Bangladesh."],

    [76, "KONA Software Lab", "Payments & Card Technology R&D",
     "https://konasoftwarelab.com", "https://konasoftwarelab.com/careers/ (verify)",
     "https://konasoftwarelab.com/research/ (verify)",
     "General application", "Software Engineer, QA Engineer",
     "Yes", "Not disclosed", "Via career page", "Yes",
     "Dhaka R&D center of South Korea's KONA I; fintech/payments."],

    [77, "TigerIT", "Identity Management & Biometric Solutions (CV)",
     "https://www.tigerit.com", "https://www.tigerit.com/careers/ (verify)",
     "https://www.tigerit.com/research/ (verify)",
     "General application", "Software Engineer, Computer Vision Engineer",
     "Yes", "Not disclosed", "Via career page", "Yes",
     "Large-scale biometric/identity solutions; computer vision relevance."],

    [78, "DataSoft", "IT/ITES Exporter, Deep-Tech & AI",
     "https://datasoft-bd.com", "https://datasoft-bd.com/career/ (verify)",
     "https://datasoft-bd.com/research/ (verify)",
     "General application", "Software Engineer, AI/ML Engineer",
     "Yes", "Not disclosed", "Via career page", "Yes",
     "Major IT/ITES exporter; deep-tech and AI teams."],

    [79, "Embedded Logic Operations (ELO)", "Software Development (Remote-First)",
     "https://elo.com.bd", "https://elo.com.bd/careers/",
     "https://elo.com.bd/engineering/ (verify)",
     "General application", "Software Engineer, Full-stack Developer",
     "Yes", "Not disclosed", "Via career page", "Yes",
     "Remote-first company; React, Node, Firebase, Flutter stack."],

    [80, "Computer Network Systems Limited (CNS)", "Software Products & Enterprise Solutions",
     "https://www.cns-bd.com", "https://www.cns-bd.com/career/",
     "https://www.cns-bd.com/research/ (verify)",
     "General application", "Software Engineer, QA Engineer",
     "Yes", "Not disclosed", "Via career page", "Yes",
     "Leading software solutions provider to private and public sectors."],

    # ==================== RESEARCH LABS & INSTITUTES (5) ====================
    [6, "BIAI", "Research Institute", "https://biai.org.bd",
     "Via LinkedIn jobs", "https://biai.org.bd/research",
     "Yes: AI Engineer (full-time on-site Dhaka)", "AI Engineer / Researcher",
     "Yes (Bachelor's or Master's)", "Not disclosed", "Via LinkedIn / website",
     "Yes", "Focus on NLP pattern recognition and neural networks."],

    [11, "Arché Intelligence Lab", "Student-led Research Initiative",
     "https://archeintelligencelab.org", "Via email",
     "https://archeintelligencelab.org/research",
     "General application", "Research Collaborator / Volunteer (paid roles possible)",
     "Yes", "Not disclosed", "archeintelligencelab@gmail.com", "Yes",
     "Spans AI NLP CV robotics; send CV + GitHub."],

    [20, "Global Public Health Research Foundation", "Research Foundation",
     "https://gphrf.org", "https://gphrf.org/careers", "https://gphrf.org/research",
     "General application (ML/DL research)", "Research Assistant / Data Scientist",
     "Yes", "Not disclosed", "Via website", "Yes",
     "ML/DL for health data; Python scikit-learn."],

    [21, "a2i (Aspire to Innovate)", "Government Innovation Lab",
     "https://a2i.gov.bd", "https://a2i.gov.bd/careers", "https://a2i.gov.bd/projects",
     "General application (consultant/Young Professional)",
     "Data Scientist / ML Consultant", "Yes", "Government grade salary",
     "Via a2i HR", "Yes",
     "AI-driven governance; health data exchange; RAG."],

    [28, "Skill Morph Research Lab", "Research Lab (independent)",
     "https://skillmorph.org", "Via email", "https://skillmorph.org/research",
     "General application", "Research Collaborator", "Yes", "Not disclosed",
     "Via website", "Yes",
     "AI ML DL federated learning data science."],

    # ==================== EDUCATIONAL INSTITUTIONS (14) ====================
    [1, "BUET CSE", "Public University Research Lab", "https://cse.buet.ac.bd",
     "https://cse.buet.ac.bd/web/index.php/job-opportunities",
     "https://cse.buet.ac.bd/web/index.php/research",
     "Yes: 2 full-time Research Assistants (Graph ML + LLMs project)",
     "RA", "Yes", "Grade 9 (with allowances) — amount not disclosed",
     "headcse@cse.buet.ac.bd", "Yes",
     "Collaboration with Tohoku University. Deadline: July 12 2026."],

    [2, "UIU IRIIC", "Private University Research Center", "https://iriic.uiu.ac.bd",
     "https://iriic.uiu.ac.bd/life-at-iriic/career/",
     "https://iriic.uiu.ac.bd/research/",
     "Yes: Research Associate (AI-Driven Clinical Documentation)",
     "Research Engineer / Data Scientist", "Yes (roles for new graduates)",
     "Not disclosed", "Via career page", "Yes",
     "Active projects in AI health NLP and BCI."],

    [3, "IUB RIoT", "Private University Research Center", "https://iub.ac.bd",
     "https://iub.ac.bd/news-and-events/jobs-at-iub",
     "https://iub.ac.bd/academics/institutes-centers-and-cells/center/specific/riot",
     "Yes: 3 Research Assistants (Medical Imaging ML IoT)", "RA", "Yes",
     "Negotiable; not disclosed", "Via Bdjobs online application", "Yes",
     "3 contractual RA positions; strong CV-building opportunity."],

    [4, "DU CARS", "Public University Research Center", "https://www.cars.du.ac.bd",
     "https://www.cars.du.ac.bd/careers", "https://www.cars.du.ac.bd/research",
     "General application", "Research Scientist / Lab Engineer", "Yes",
     "Not disclosed", "Via website contact", "Yes",
     "IoT & Robotics Lab led by Dr. Nazifa Tasnim Hia; AI in healthcare."],

    [5, "AIUB", "Private University Research Lab", "https://www.aiub.edu",
     "https://www.aiub.edu/career", "https://www.aiub.edu/ai-supercomputing-lab",
     "General application", "Research Assistant / Lab Engineer", "Yes",
     "Not disclosed", "Via HR office", "Yes",
     "AI Supercomputing Lab with NVIDIA DGX Spark; Bangla LLM initiative."],

    [12, "Mirai Lab (University of Dhaka)", "Cross-departmental Research Lab",
     "https://labmirai.org", "https://labmirai.org/join", "https://labmirai.org/research",
     "General application (student recruitment)", "Research Assistant / Student Researcher",
     "Yes (students and collaborators welcome)", "Not disclosed", "Via website", "Yes",
     "Machine Intelligence & Reasoning for Analytics & Informatics."],

    [13, "Daffodil International University (EEE Dept)",
     "Private University Research Lab", "https://daffodilvarsity.edu.bd",
     "https://daffodilvarsity.edu.bd/career", "https://daffodilvarsity.edu.bd/research",
     "General application (RA positions in AI/ML/DL)", "Research Assistant", "Yes",
     "Not disclosed", "Via department circular", "Yes",
     "RA positions in AI/ML/DL and Hardware/IoT."],

    [14, "Southeast University CAIR", "Private University Research Center",
     "https://seu.edu.bd", "https://seu.edu.bd/career", "https://seu.edu.bd/cair",
     "General application (internships)", "Research Intern / RA", "Yes",
     "Internship counted as RA experience", "director.cair@seu.edu.bd", "Yes",
     "Computer Vision & Robotics; email CV."],

    [22, "BRAC University CRBLP", "Private University Research Center",
     "https://www.bracu.ac.bd", "https://www.bracu.ac.bd/career",
     "https://www.bracu.ac.bd/research/crblp",
     "General application", "Research Assistant", "Yes", "Not disclosed",
     "Via CSE department", "Yes", "Bangla Language Processing since 2004."],

    [23, "CUET NLP Lab", "Public University Research Lab", "https://cuet.ac.bd",
     "https://cuet.ac.bd/career", "https://cuet.ac.bd/nlp-lab",
     "General application", "Research Assistant", "Yes", "Not disclosed",
     "Via CSE department", "Yes",
     "Bangla NLP; founding director Prof. Mohammed Moshiul Hoque."],

    [24, "SUST CSE", "Public University Research Group", "https://www.sust.edu",
     "https://www.sust.edu/career", "https://www.sust.edu/cse/research",
     "General application", "Research Assistant / Thesis Student", "Yes",
     "Not disclosed", "Via CSE department", "Yes",
     "NLP machine translation speech recognition."],

    [25, "IUT", "Public University Research Lab", "https://www.iutoic-dhaka.edu",
     "https://www.iutoic-dhaka.edu/career", "https://www.iutoic-dhaka.edu/cse/research",
     "General application", "Research Assistant", "Yes", "Not disclosed",
     "hasank@iut-dhaka.edu", "Yes",
     "Systems and Software Lab; Bangla NLP speech emotion recognition."],

    [26, "KUET CIRG", "Public University Research Group", "https://kuet.ac.bd",
     "https://kuet.ac.bd/career", "https://kuet.ac.bd/cse/research",
     "General application", "Research Assistant", "Yes", "Not disclosed",
     "Via CSE department", "Yes",
     "Computational intelligence ML/DL biomedical signal processing."],

    [27, "NSU MILAB", "Private University Research Lab",
     "https://www.northsouth.edu", "https://www.northsouth.edu/career",
     "https://www.northsouth.edu/research/milab",
     "General application", "Research Assistant", "Yes", "Not disclosed",
     "Via ECE department", "Yes",
     "Swarm intelligence complex systems ML."],
]

headers = [
    "Rank", "Organization Name", "Type", "Official Website",
    "Career/Job Page", "Research Lab/R&D Page", "Current Paid Research Positions",
    "RA/RE/ML/AI Researcher Opportunities", "Fresh Graduates Can Apply?",
    "Salary/Stipend (Public)", "Application Email/Contact", "Accepts Direct CV?",
    "Notes/Active Vacancies"
]

URL_COLUMNS = {3, 4, 5}

# Section grouping
company_ranks = (list(range(7, 11)) + list(range(15, 20)) +
                 list(range(29, 35)) + list(range(35, 65)) + list(range(65, 81)))
research_ranks = [6, 11, 20, 21, 28]
edu_ranks = [1, 2, 3, 4, 5, 12, 13, 14, 22, 23, 24, 25, 26, 27]

all_ranks = [r[0] for r in rows]
assert len(all_ranks) == len(set(all_ranks)) == 80, f"Expected 80 unique ranks, got {len(all_ranks)}"
assert set(all_ranks) == set(company_ranks + research_ranks + edu_ranks), "Rank section mismatch"

section_map = {
    "Company": company_ranks,
    "Research Lab / Institute": research_ranks,
    "Educational Institution": edu_ranks,
}

sections_order = [
    ("🏢  COMPANIES & STARTUPS  (Private AI / Tech / Software Companies) — 61 orgs", "Company", "1F4E78"),
    ("🔬  RESEARCH LABS & INSTITUTES  (Independent & Govt. Research Centers) — 5 orgs", "Research Lab / Institute", "2E7D32"),
    ("🎓  EDUCATIONAL INSTITUTIONS  (University Labs & Research Centers) — 14 orgs", "Educational Institution", "7030A0"),
]

rank_to_row = {row[0]: row for row in rows}

wb = Workbook()
ws = wb.active
ws.title = "Bangladesh AI & Tech Orgs"

header_fill = PatternFill("solid", fgColor="1F4E78")
header_font = Font(bold=True, color="FFFFFF", size=12)
thin_border = Border(
    left=Side(style="thin", color="CCCCCC"),
    right=Side(style="thin", color="CCCCCC"),
    top=Side(style="thin", color="CCCCCC"),
    bottom=Side(style="thin", color="CCCCCC"),
)
zebra = PatternFill("solid", fgColor="F2F2F2")
section_font = Font(bold=True, color="FFFFFF", size=12)

ws.append(headers)
for col_idx in range(1, len(headers) + 1):
    c = ws.cell(row=1, column=col_idx)
    c.fill = header_fill
    c.font = header_font
    c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    c.border = thin_border
ws.row_dimensions[1].height = 40

ordered = []
for title, key, color in sections_order:
    ordered.append(("SECTION", title, color))
    for rank in section_map[key]:
        ordered.append(("DATA", rank_to_row[rank], None))
    ordered.append(("GAP", None, None))

current_row = 2
zebra_counter = 0

for item_type, payload, extra in ordered:
    if item_type == "SECTION":
        ws.merge_cells(start_row=current_row, start_column=1,
                       end_row=current_row, end_column=len(headers))
        cell = ws.cell(row=current_row, column=1, value=payload)
        cell.font = section_font
        cell.fill = PatternFill("solid", fgColor=extra)
        cell.alignment = Alignment(horizontal="center", vertical="center")
        ws.row_dimensions[current_row].height = 30
        current_row += 1
        zebra_counter = 0

    elif item_type == "DATA":
        for c_idx, value in enumerate(payload, start=1):
            cell = ws.cell(row=current_row, column=c_idx, value=value)
            cell.border = thin_border
            cell.alignment = Alignment(vertical="top", wrap_text=True)

            if (c_idx - 1) in URL_COLUMNS and isinstance(value, str) and value.startswith("http"):
                cell.hyperlink = value
                cell.font = Font(color="0563C1", underline="single")

            if zebra_counter % 2 == 1:
                cell.fill = zebra
        zebra_counter += 1
        current_row += 1

    elif item_type == "GAP":
        ws.row_dimensions[current_row].height = 10
        current_row += 1

widths = [6, 32, 34, 38, 44, 40, 40, 38, 30, 38, 32, 18, 60]
for i, w in enumerate(widths, start=1):
    ws.column_dimensions[get_column_letter(i)].width = w

ws.freeze_panes = "C2"

# ---------- Second sheet: Action Checklist ----------
ws2 = wb.create_sheet("Action Checklist")
checklist = [
    ["Priority", "Organization", "Action", "Contact", "Status"],
    ["High", "BUET CSE", "Apply to RA position (Graph ML / LLM project)", "headcse@cse.buet.ac.bd", "Not started"],
    ["High", "IUB RIoT", "Apply to 3 RA positions (Medical Imaging / ML / IoT)", "Bdjobs online", "Not started"],
    ["High", "UIU IRIIC", "Apply to Research Associate (AI Clinical Documentation)", "Career page", "Not started"],
    ["High", "Advanced AI Lab", "Apply to Applied AI Engineer (LLM RAG)", "Bdjobs", "Not started"],
    ["High", "Riseup Labs", "Apply to AI Engineer (LLM NLP Voice AI)", "riseuplabs.com/jobs", "Not started"],
    ["High", "Flyte Solutions", "Apply to AI/ML Engineer (LLM NLP)", "career@flytesolutions.com", "Not started"],
    ["High", "Labaid AI", "Apply to ML Engineer — Training Pipelines", "Bdjobs", "Not started"],
    ["High", "Cloudly Infotech", "Apply to paid AI/ML Intern (6 months)", "LinkedIn", "Not started"],
    ["High", "Brain Station 23", "Apply to Associate Software Engineer / Trainee", "career@brainstation-23.com", "Not started"],
    ["High", "BJIT Ltd.", "Apply to Software Engineer / DevOps", "career@bjitgroup.com", "Not started"],
    ["High", "Enosis Solutions", "Apply to Software Engineer L1 / QA L1", "Via career page", "Not started"],
    ["High", "Therap (BD)", "Apply to Software Engineer / Platform Engineer", "Via career page", "Not started"],
    ["High", "Cefalo Bangladesh", "Apply to Junior C++ Developer / Software Engineer", "career.cefalo.com", "Not started"],
    ["High", "ShopUp", "Apply to Fast Track Internship / QA Engineer", "careers.speedinvest.com", "Not started"],
    ["High", "Pathao", "Apply to AIM Internship 2026", "careers.pathao.com", "Not started"],
    ["High", "Brain Machine.Ai", "Apply for ML / Computer Vision Engineer", "brainmachine.ai (verify)", "Not started"],
    ["High", "VISIE", "Apply for ML / Computer Vision Engineer", "visie.ai / LinkedIn", "Not started"],
    ["Medium", "TigerIT", "Apply for Computer Vision / Software Engineer", "tigerit.com/careers", "Not started"],
    ["Medium", "REVE Systems", "Apply for Software Engineer / QA", "revesoft.com/career", "Not started"],
    ["Medium", "KONA Software Lab", "Apply for Software Engineer / QA", "konasoftwarelab.com", "Not started"],
    ["Medium", "DataSoft", "Apply for AI/ML or Software Engineer", "datasoft-bd.com", "Not started"],
    ["Medium", "Strativ BD", "Apply for Junior Software Engineer", "strativ.com/careers", "Not started"],
    ["Medium", "BRAC University CRBLP", "Email CV for RA openings in Bangla NLP", "CSE department", "Not started"],
    ["Medium", "CUET NLP Lab", "Email CV to Prof. Moshiul Hoque", "CSE department", "Not started"],
    ["Medium", "IUT", "Email CV to Dr. Hasan (Bangla NLP, emotion)", "hasank@iut-dhaka.edu", "Not started"],
    ["Medium", "Southeast University CAIR", "Email CV to director.cair@seu.edu.bd", "director.cair@seu.edu.bd", "Not started"],
    ["Medium", "Mirai Lab (DU)", "Apply via join page", "labmirai.org/join", "Not started"],
    ["Medium", "Arché Intelligence Lab", "Send CV + GitHub", "archeintelligencelab@gmail.com", "Not started"],
    ["Low", "Remaining organizations", "Send general-application CV with research statement", "See main sheet", "Not started"],
]

header_fill2 = PatternFill("solid", fgColor="2E7D32")
for col_idx, _ in enumerate(checklist[0], start=1):
    c = ws2.cell(row=1, column=col_idx, value=checklist[0][col_idx - 1])
    c.fill = header_fill2
    c.font = Font(bold=True, color="FFFFFF")
    c.alignment = Alignment(horizontal="center", vertical="center")
    c.border = thin_border

for r_idx, row in enumerate(checklist[1:], start=2):
    for c_idx, value in enumerate(row, start=1):
        cell = ws2.cell(row=r_idx, column=c_idx, value=value)
        cell.border = thin_border
        cell.alignment = Alignment(vertical="top", wrap_text=True)

for i, w in enumerate([10, 28, 50, 30, 15], start=1):
    ws2.column_dimensions[get_column_letter(i)].width = w

ws2.freeze_panes = "A2"

filename = "bangladesh_ai_research_orgs.xlsx"
wb.save(filename)
print(f"✅ Saved: {filename} (80 organizations)")