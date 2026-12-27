"""Everything you would normally want to edit lives in this file."""

USER = "notrickyadams"
MEDIUM = "lojanefarouk"
NAME = ("LOJAN", "FAROUK")

INTRO = [
    "DevSecOps · computer engineering @ AASTMT",
    "ex-IBM DevSecOps intern · Formula Student driverless lead",
    "automating everything, securely, with docs",
]

# name, note, done?
PIPELINE = [
    ("checkout", "CE @ AASTMT", True),
    ("build", "Python · TS · C++", True),
    ("test", "1st, Replit '26", True),
    ("scan", "0 secrets in git", True),
    ("package", "lojan:latest", True),
    ("deploy", "ETA Jun 2028", False),
]

# file name, label, handle, url, icon (from icons.json, or None for the envelope)
LINKS = [
    ("portfolio", "Portfolio", "live on vercel", "https://lojan-s-personal-port.vercel.app/", "vercel"),
    ("linkedin", "LinkedIn", "in/lojan-essam", "https://www.linkedin.com/in/lojan-essam-farouk-8a244b207", "linkedin"),
    ("medium", "Medium", "@lojanefarouk", "https://medium.com/@lojanefarouk", "medium"),
    ("contact", "Contact", "I reply fast", "https://lojan-s-personal-port.vercel.app/#contact", None),
]

# name, ready, status, note
PODS = [
    ("driverless-localization", "1/1", "Running", "Formula Student: where is the car?"),
    ("ai-research", "1/1", "Running", "Intelligent Systems Labs"),
    ("devops-mentorship", "1/1", "Running", "Deloitte NextStep, 1:1 with the pros"),
    ("aks-cluster-ibm", "0/1", "Completed", "shipped, handed over, still proud"),
    ("easmun", "0/1", "Completed", "150+ attendees, zero rollbacks"),
]

# big number, label, detail, detail
IMPACT = [
    ("-70%", "release time", "IBM · 40 to 12 min", "11 microservices"),
    ("30+", "secrets vaulted", "IBM · Azure Key Vault", "synced into AKS"),
    ("92%", "detection accuracy", "AI research · from 81%", "25,000 images"),
    ("<10cm", "localization error", "Driverless · ROS 2, EKF", "in simulation"),
]

# file name, title, tag, lines, tech, repo
PROJECTS = [
    ("closed-loop", "Closed Loop", "DEVSECOPS",
     ["A pipeline that learns from attacks:", "every confirmed one becomes a test", "that runs on each pull request."],
     "GitHub Actions · Python · Docker", "closed-loop"),
    ("pharmamrp", "PharmaMRP", "1ST PLACE · REPLIT '26",
     ["Photograph a prescription. The AI", "flags medication problems and the", "pharmacist makes every decision."],
     "Next.js · TypeScript · Gemini", "PharmaMRT-Builder"),
    ("life-agent", "Life Agent", "RUNS LOCALLY",
     ["Reads my calendar and classroom,", "then writes the day's plan to Notion.", "Checks its own summary for lies."],
     "Python · SQLite · Ollama", "life-agent-using-AGENTIC-AI"),
    ("cpp-compiler", "cpp-compiler", "FROM SCRATCH",
     ["Lexer to real x86 for a small C++", "subset. Every error explains its", "cause, a fix, and how it was found."],
     "C++ · x86 assembly", "cpp-compiler"),
    ("daftar", "Daftar", "HACKATHON",
     ["A smart notebook for Egypt's corner", "shops: say a sale out loud in Arabic", "and it lands in the ledger."],
     "Next.js · TypeScript · Claude", "Daftar"),
    ("questpet", "QuestPet", "DESKTOP PET",
     ["A pixel pet that floats on Windows", "and turns your to-do list into", "quests, XP and loot."],
     "JavaScript · Obsidian", "Questy-"),
]

STACK = [
    ("cloud", ["Azure", "AKS", "Key Vault", "Azure DevOps"]),
    ("ship", ["Kubernetes", "Docker", "Git", "GitHub Actions"]),
    ("secure", ["Gitleaks", "Semgrep", "Trivy", "Workload Identity"]),
    ("code", ["Python", "TypeScript", "C++", "Java", "C#"]),
    ("script", ["Bash", "PowerShell", "Linux"]),
    ("build", ["Next.js", "PyTorch", "ROS 2", "Flutter", "Supabase"]),
]

DOCKERFILE = [
    ("FROM", "curiosity:latest"),
    ("LABEL", 'certified="AZ-900"'),
    ("ENV", "MOOD=automate-everything"),
    ("RUN", "learn --by=breaking-things"),
    ("", "    --where=staging --never=prod"),
    ("RUN", 'automate --if="I did it twice"'),
    ("COPY", "./hackathon-trophy /shelf/"),
    ("HEALTHCHECK", "CMD coffee || brew --more"),
    ("CMD", '["ship", "--secure", "--with-docs"]'),
]

SLOS = [
    ("secrets committed to git", "0"),
    ("manual steps tolerated twice", "1"),
    ("deployed on a Friday", "0 (usually)"),
    ("curiosity uptime", "99.99%"),
]
