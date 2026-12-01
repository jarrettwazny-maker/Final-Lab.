"""student_record.py
Student data for the Degree Progress Tracker.
Source: DegreeWorks audit, Bachelor of Applied Science,
Integrated Digital Manufacturing Engineering.

Valid statuses: "completed", "in_progress", "not_started"
"""

student_record = {
    "name": "Jarrett",
    "program": "BAS - Integrated Digital Manufacturing Engineering",
    "courses": [
        # ---------- General Education: completed ----------
        {"code": "ENG1010",  "title": "College Composition I",          "credits": 3, "status": "completed"},
        {"code": "ENG2151",  "title": "Technical Writing",              "credits": 3, "status": "completed"},
        {"code": "MATH1530", "title": "College Algebra",                "credits": 4, "status": "completed"},
        {"code": "ANTH1210", "title": "Human Evolution",                "credits": 4, "status": "completed"},
        {"code": "PHYS1210", "title": "College Physics I",              "credits": 4, "status": "completed"},
        {"code": "PSY1050",  "title": "Intro Industrial/Organiz Psych", "credits": 3, "status": "completed"},
        {"code": "HIST1010", "title": "History of Civilization I",      "credits": 3, "status": "completed"},
        {"code": "PHIL2020", "title": "Ethics",                         "credits": 3, "status": "completed"},
        {"code": "HUM1020",  "title": "The Individual in Society",      "credits": 3, "status": "completed"},
        {"code": "ESCI1050", "title": "Introduction to Ocean Studies",  "credits": 3, "status": "completed"},
        {"code": "GEOG1010", "title": "World Regional Geography",       "credits": 3, "status": "completed"},

        # ---------- Major: completed ----------
        {"code": "EET1220",  "title": "Circuits and Electronics",       "credits": 3, "status": "completed"},
        {"code": "MET1120",  "title": "Comp Application & Programming", "credits": 2, "status": "completed"},
        {"code": "MET1230",  "title": "Drawing & AutoCAD",              "credits": 3, "status": "completed"},
        {"code": "MET1640",  "title": "Robotics and PLCs in Proc Auto", "credits": 5, "status": "completed"},
        {"code": "ISET1301", "title": "Mechanical/Electrical Print Re", "credits": 3, "status": "completed"},
        {"code": "MET1340",  "title": "Intro to Indus 4.0-Vision Sys",  "credits": 4, "status": "completed"},
        {"code": "MET2601",  "title": "3D Solid Modeling",              "credits": 3, "status": "completed"},
        {"code": "EET1600",  "title": "Industrial Networking",          "credits": 2, "status": "completed"},
        {"code": "ISET1320", "title": "Fundamentals of Fluid Power",    "credits": 2, "status": "completed"},
        {"code": "ISET2200", "title": "Industrial Motor Controls",      "credits": 3, "status": "completed"},
        {"code": "MET1410",  "title": "CNC-Computer Aided Manufacture", "credits": 3, "status": "completed"},
        {"code": "EET1620",  "title": "Machine Connectivity",           "credits": 3, "status": "completed"},
        {"code": "MET2450",  "title": "Robotics and Auto in Smart Mfg", "credits": 4, "status": "completed"},
        {"code": "MET2460",  "title": "Applied PLCs and Mech Systems",  "credits": 5, "status": "completed"},
        {"code": "ISET3100", "title": "Elec & Mech Sys for Smart Mfg",  "credits": 3, "status": "completed"},
        {"code": "MET3100",  "title": "Appl Smart Mfg Processes",       "credits": 3, "status": "completed"},
        {"code": "EET3100",  "title": "Manufacturing Network Devices",  "credits": 3, "status": "completed"},
        {"code": "EET3200",  "title": "IIoT Fund and Cybersecurity",    "credits": 4, "status": "completed"},
        {"code": "EET3210",  "title": "CyberOps for Manufacturing",     "credits": 4, "status": "completed"},
        {"code": "EET4200",  "title": "Cloud Security for Mfg",         "credits": 3, "status": "completed"},
        {"code": "EET4100",  "title": "Network Security Manufacturing", "credits": 4, "status": "completed"},
        {"code": "MATH1480", "title": "Modern Math for Bus/Soc Sci II", "credits": 4, "status": "completed"},

        # ---------- Major: in progress (Fall 2026) ----------
        {"code": "EET3300",  "title": "App Prog for Smart Mfg",         "credits": 3, "status": "in_progress"},
        {"code": "EET3310",  "title": "Ind Software App Development",   "credits": 4, "status": "in_progress"},

        # ---------- Major: not started ----------
        {"code": "MET3830",  "title": "Smart Mfg Internship I",         "credits": 1, "status": "not_started"},
        {"code": "MET3840",  "title": "Smart Mfg Internship II",        "credits": 1, "status": "not_started"},
        {"code": "MET4210",  "title": "Smart Manufacturing ERP System", "credits": 4, "status": "not_started"},
        {"code": "MET4990",  "title": "IDM Project",                    "credits": 3, "status": "not_started"},
        {"code": "EET4210",  "title": "Big Data Analytics Smart Mfg",   "credits": 3, "status": "not_started"},
    ],
}
print(student_record)
