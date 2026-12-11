from countries import COUNTRIES

NEWCOLS = {
  # Section 1
  "1. Name:": "Name",
  "2. Place of work/Legal entity:": "Workplace",
  "3. Country of work:": "Country",
  "If your country does not appear in the drop-down menu above, please type here:": "CountryAlt",
  "4. Speciality (please select all that apply):": "Specialty",
  "5. Job title:": "Position",
  "6. Years of experience in medical physics after BSc:": "WorkExp",
  "7. Highest qualification:": "Qualification",
  "8. Prior training in software development?": "SoftwareExp",
  "9. Prior training in regulatory affairs?": "RegExp",
  "10. Number of medical physicists in your legal entity:": "Staffing",

  # Section 2
  "1. Has your organization implemented an appropriate quality management system (QMS) for in-house software development?": "HasQMS",
  "2. If you answered Yes in the previous question, who is responsible for the implementation of your QMS? (please select all that apply)": "QMSResp",
  "3. Has your organization implemented standards for in-house software development?": "HasStandards",
  "4. If you answered Yes in the question above, which standards have been implemented? (please select all that apply)": "WhichStandards",
  "5. Do you use a Version Control System (VCS) for in-house software development?": "UsesVCS",
  "6. What method does your organization follow to test in-house software? (please select all that apply)": "TestMethods",
  "7. Does your organization have dedicated resources for in-house software development?": "HasResources",
  "If you answered Yes in the previous question, please specify what type of resources are allocated to software development:": "ResourceType",

  # Section 3
  "1. What is your motivation for developing/using in-house software? (please select all that apply)": "S3Motivation",
  "2. If there are commercial alternatives available, how often do you use them?": "S3CommercialAlt",
  "3. How often do you develop in-house software?": "S3DevFreq",
  "4. If you develop in-house software for research use in Diagnostic & Interventional Radiology, which category does it fall under? (please select all that apply)": "S3DIRApp",
  "5. If you develop in-house software for research use in Radiotherapy, which category does it fall under? (please select all that apply)": "S3RTApp",
  "6. If you develop in-house software for research use in Nuclear Medicine, which category does it fall under?(please select all that apply)": "S3NMApp",
  "7. Do you develop in-house software for commercial purposes?": "S3CommercialDev",
  "8. Would you consider sharing your in-house software outside your legal entity for clinical use?": "S3Share",
  "If you answered Yes in the previous question, please give some information on how you might go about that": "S3ShareHow",

  # Section 4
  "1. Does your hospital permit the development/use of in-house software?": "S4Permission",
  "2. Does your hospital require a specific internal or external authorization process for the development and use of in-house software?": "S4AuthProc",
  "If you answered Yes in the previous question, please explain the process:": "S4AuthProcHow",
  "3. What is your motivation for developing/using in-house software? (please select all that apply)": "S4Motivation",
  "4. If there are commercial alternatives available, how often do you use them?": "S4CommercialAlt",
  "5. Do you research for CE-marked products before developing in-house software?": "S4CEMark",
  "If you answered Yes in the previous question, please explain how you achieve this:": "S4CEMarkHow",
  "6. How often do you develop in-house software for clinical use?": "S4DevFreq",
  "7. How do you decide if an in-house software is a medical device?": "S4MDSWHow",
  "8a. If you develop in-house software for clinical use in Diagnostic & Interventional Radiology, which category does it fall under?": "S4DIRApp",
  "8b. If any of the software examples you indicated in the previous question are MDSW, please specify in which category they are:": "S4DIRAppMDSW",
  "9a. If you develop in-house software for clinical use in Radiotherapy, which category does it fall under? (please select all that apply)": "S4RTApp",
  "9b. If any of the software examples you indicated in the previous question are MDSW, please specify in which category they are:": "S4RTAppMDSW",
  "10a. If you develop in-house software for clinical use in Nuclear Medicine, which category does it fall under? (please select all that apply)": "S4NMApp",
  "10b. If any of the software examples you indicated in the previous question are MDSW, please specify in which category they are:": "S4NMAppMDSW",
  "11. If you use in-house MDSW clinically, under which MDR class does your software fall? (for support in classification please refer to the guidance section in the beginning of the questionnaire)": "S4MDRClass",
  "12. Which classification rule(s) of Annex VIII of the MDR do you apply in the categorisation of your clinical in-house MDSW? (please select all that apply)": "S4MDRRule",
  "13. Your clinical MDSW (please select all that apply):": "S4MDSWType",
  "14. Would you consider sharing your in-house MDSW outside your legal entity for clinical use?": "S4Share",
  "If you answered Yes in the previous question, please give some details of how you would do so.": "S4ShareHow",

  # Section 5
  "1. How do you inform potential users of your in-house MDSW of its intended purpose, proper use and of any precautions to be taken?": "Inform",
  "2. Is your in-house MDSW developed using a third-party toolkit/application, such as but not limited to, AI tools?": "ExtLib",
  "If you answered Yes in the previous question, please specify which third-party toolkit/application you use:": "ExtLibWhich",
  "3. Does your in-house MDSW meet the general safety and performance requirements of Annex I of the MDR?": "Annex1Compliant",
  "4. Is your in-house MDSW accompanied by a publicly available declaration (e.g. according to Annex A of MDCG 2023-1) ?": "HasDeclaration",
  "5. Is any of your organization's in-house MDSW CE-marked according to Article 20 of the MDR?": "HasCEMark",
  "6. Has your organization justified in its documentation that the target patient group's specific needs cannot be met, or cannot be met at the appropriate level of performance by an equivalent device available on the market?": "Justification",
  "7. Is your in-house MDSW accompanied by documentation that addresses manufacturing facility, manufacturing process, design, performance, intended purpose, etc.?": "Documentation",
  "8. Does your organization perform a conformity assessment of the MDSW according to Article 52?": "Conformity",
  "9. Does your organization perform clinical evaluations of in-house MDSW?": "ClinicalEval",
  "10. Does your organization document and review experience gained from clinical use of the in-house MDSW?": "ReviewExp",
  "11. Does your organization have a system for recording and reporting incidents and corrective actions for in-house MDSW?": "IncidentReport",

  # Section 6
  "1. Do you feel you have received sufficient training/information to apply the MDR to your work?": "TrainingSufficient",
  "If you answered No in the previous question, which areas would you like to receive more training on?": "TrainingNeeds",
  "2. Who does the software development in your organization? (please select all that apply)": "DevTeam",
  "3. Does your legal entity employ a Regulatory Affairs expert/team to ensure MDR compliance of your in-house software?": "RAExpert",
  "4. Are there any national guidelines or initiatives, such as working groups or forums, to help you implement the MDR?": "NatGuide",
  "5. If you have answered Yes in the previous section, which national guidelines or initiatives help you implement the MDR?": "NatGuideWhich",

  # Section 7
  "1. What is your general impression of the MDR?": "Impression",
  "2. Has the MDR affected your day-to-day workflow and if so, how?": "Impact",
  "3. If you could change any section of the MDR, what amendments would you suggest?": "Changes",
  "4. How do you feel about the cost/resources required to implement the MDR in your organization so far?": "Resources",
  "5.  Do you feel Medical Physicists should be the main point of contact when it comes to implementing the MDR?": "ContactPerson",
  "6. How to you envisage the impact the MDR might have on your work in the future?": "Future",
  "7. Any other thoughts or suggestions, please write here:": "Thoughts"

}

YNI = {
  "Yes": "Yes",
  "No": "No",
  "I don't know": "I don't know"
}

YNIN = {
  "Yes": "Yes",
  "No": "No",
  "I don't know": "I don't know",
  "N/A": "N/A"
}

S1_EXPLODES = [
    "Specialty"
]


S2_EXPLODES = [
    "Who is responsible",
    "Which standards",
    "Testing methods",
]

S3_EXPLODES = [
    "S3 Motivation",
    "S3 DIR applications",
    "S3 RT applications",
    "S3 NM applications",
]

S4_EXPLODES = [
    "S4 Motivation",
    "S4 DIR Dev category",
    "S4 MDSW DIR Dev category",
    "S4 RT Dev category",
    "S4 MDSW RT Dev category",
    "S4 NM Dev category",
    "S4 MDSW NM Dev category",
    "S4 MDR Rule",
    "S4 MDSW type",
]

S6_EXPLODES = [
    "Dev team"
]

EXPLODEFIELDS = [
    "Specialty",
    "Who is responsible",
    "Which standards",
    "Testing methods",
    "S3 Motivation",
    "S3 DIR applications",
    "S3 RT applications",
    "S3 NM applications",
    "S4 Motivation",
    "S4 DIR Dev category",
    "S4 MDSW DIR Dev category",
    "S4 RT Dev category",
    "S4 MDSW RT Dev category",
    "S4 NM Dev category",
    "S4 MDSW NM Dev category",
    "S4 MDR Rule",
    "S4 MDSW type",
    "Dev team"
]

"""
SECTION 1
"""

S1_COLS = [
  "ResponseNum",
  "Timestamp",
  "Username",
  "Name",
  "Workplace",
  "Country",
  "CountryCode",
  "Specialty",
  "Position",
  "WorkExp",
  "Qualification",
  "SoftwareExp",
  "RegExp",
  "Staffing",
]

EXPERIENCE = {
  "No": "No",
  "Yes, informal/personal initiative": "Yes, informal",
  "Yes, formally-agreed Continuing Professional Development (CPD)": "Yes, CPD",
  "Yes, academic (BSc, MSc, PhD)": "Yes, formal"
}

WORKEXPERIENCE = {
  "< 5 years": "<5y",
  "5-10 years": "5-10y",
  "11-20 years": "11-20y",
  "> 20 years": ">20y"
}

HRQTY = {
  "< 5": "<5",
  "5-10": "5-10",
  "11-20": "11-20",
  "> 20": ">20"
}

S1_SPECIALTIES = {
  "Medical Physics": "MP",
  "Clinical Engineering": "CE",
  "Clinical Scientific Computing": "CSC",
  "Diagnostic Radiology": "DIR",
  "Non-ionising": "NI",
  "Nuclear Medicine": "NM",
  "Radiation Protection/Safety": "RP",
  "National Radiation Authority": "NRA",
  "IT": "IT",
  "University": "University",
  "Research": "Research",
  "Radiotherapy": "RT"
}



"""
SECTION 2
"""


S2_COLS = [
  "ResponseNum",
  "HasQMS",
  "QMSResp",
  "HasStandards",
  "WhichStandards",
  "UsesVCS",
  "TestMethods",
  "HasResources",
  "ResourceType",
]


S2_RESPONSIBLES = {
  'Medical physicists': 'MP', 
  'IT experts': 'IT',
  'The team who develops the code': 'Devs',
  'Regulatory experts': 'RE',
  'Quality Assurance Department': 'QAD',
  'Engineers': 'Eng',
  "I don't know": "I don't know",
  "": ""
}

S2_STANDARDS = {
 'ISO 13485: "Quality Management Systems: Requirements for Regulatory Purposes in Medical Devices"': 'ISO13485',
 'ISO 14971: "Risk Management for Medical Devices: Application of Risk Management to Medical Devices"': 'ISO14971',
 'IEC 62304: "Software Development Lifecycle Processes for Medical Device Software"': 'IEC62304',
 'IEC 82304-1: "Health Software: General Requirements for Product Safety"': 'IEC82304-1',
 'ISO 81001-5-1: "Health Software Security: Framework for Security in Health Software"': 'ISO81001-5-1',
 'ISO/IEC 27001: "Information Security Management System"': 'ISO/IEC27001',
 'IEC 62366-1: "Usability Engineering for Medical Devices: Application of Usability Engineering to Medical Devices"': 'IEC62366-1',
 "N/A": "",
 "I don't know": "I don't know",
 "": ""
}


S2_TESTS = {
 'Manual testing': 'Manual',
 'Acceptance testing': 'Acceptance',
 'Usability testing': 'Usability',
 'System testing': 'System',
 'Automated testing': 'Automated',
 'Integration testing': 'Integration',
 'Unit testing': 'Unit',
 "I don't know": "I don't know"
 }



"""
SECTION 3
"""

S3_COLS = [
  "S3Motivation",
  "S3CommercialAlt",
  "S3DevFreq",
  "S3DIRApp",
  "S3RTApp",
  "S3NMApp",
  "S3CommercialDev",
  "S3Share",
  "S3ShareHow"
]

S3_MOTIVATION = {
  "I don’t know if there is a commercial alternative": "Unsure if commercial alternative exists",
  "Commercial alternative does not exist": "No commercial alternative",
  "Commercial alternative is too expensive": "Commercial alternative is too expensive",
  "Commercial alternative does not fulfil 100% my needs": "Commercial alternative is not fully suitable"
}

S3_FREQ = {
  "Often": "Often",
  "Rarely": "Rarely",
  "Never": "Never",
  "N/A": "N/A"
}

S3_DIRAPPS = {
  "Software for the determination of individual patient doses (e.g. Monte Carlo tools, spreadsheet based)": "Individual patient dose",
  "Software used in performing aggregate patient dose audits and statistics, Diagnostic Reference Levels and optimisation tools": "Aggregate patient dose",
  "Software used to manage and automate machine and device quality control": "Machine QC",
  "Software for image quality assessment": "IQ assessment",
  "Software that may be made available as libraries to be included as part of other software tools (e.g. PyDICOM, Pylinac)": "Libraries",
  "Software tools for extracting clinical features": "Clinical feature extraction",
  "N/A": ""
}

S3_RTAPPS = {
  "Software for auto-contouring": "Auto-contouring",
  "Software for quality check/quality assurance of treatment machines": "Machine QC",
  "Software for the calculation of treatment plans": "Treatment plan calculation",
  "Software for quality check/quality assurance of treatment plans": "Treatment plan QC",
  "Software for data transfer verification": "Data transfer verification",
  "Software for data extraction": "Data extraction",
  "Software that assists treatment planning, e.g. BED calculators": "Treatment plan support",
  "N/A": ""
}

S3_NMAPPS = {
  "Software for the determination of individual patient doses": "Individual patient dose",
  "Software used in performing aggregate patient dose audits and statistics": "Aggregate patient dose",
  "Software used to manage and automate machine and device quality control": "Machine QC",
  "Software for image quality assessment": "IQ assessment",
  "Software that may be made available as libraries to be included as part of other software tools": "Libraries",
  "Software tools for extracting clinical features": "Clinical feature extraction",
  "N/A": ""
}


"""
SECTION 4
"""

S4_COLS = [
  "ResponseNum",
  "S4Permission",
  "S4AuthProc",
  "S4AuthProcHow",
  "S4Motivation",
  "S4CommercialAlt",
  "S4CEMark",
  "S4CEMarkHow",
  "S4DevFreq",
  "S4MDSWHow",
  "S4DIRApp",
  "S4DIRAppMDSW",
  "S4RTApp",
  "S4RTAppMDSW",
  "S4NMApp",
  "S4NMAppMDSW",
  "S4MDRClass",
  "S4MDRRule",
  "S4MDSWType",
  "S4Share",
  "S4ShareHow"
]

S4_AUTH = {
  "Yes, internal authorization required for development and use of in-house software": "Internal authorisation for development, use",
  "Yes, internal authorization required for development only of in-house software": "Internal authorisation for development",
  "Yes, external authorization required for development of in-house software": "External authorisation for development",
  "Neither internal nor external authorization required for development of in-house software": "None for development",
  "No": "No",
  "I don't know": "I don't know",
  "N/A": "N/A"
}


S4_YSNIN = {
  "Yes": "Yes",
  "No": "No",
  "I don’t know how to search for CE-marked products": "I don't know how",
  "N/A": "N/A"
}


S4_DIRAPPS = {
  "Software for the determination of individual patient doses (e.g. Monte Carlo tools, spreadsheet based)": "Individual patient dose",
  "Software used in performing aggregate patient dose audits and statistics, Diagnostic Reference Levels and optimisation tools": "Aggregate patient dose",
  "Software used to manage and automate machine and device quality control": "Machine QC",
  "Software for image quality assessment": "IQ assessment",
  "Software that may be made available as libraries to be included as part of other software tools (e.g. PyDICOM, Pylinac)": "Libraries",
  "Software tools for extracting clinical features": "Clinical feature extraction",
  "N/A": ""
}

S4_RTAPPS = {
  "Software for auto-contouring": "Auto-contouring",
  "Software for quality check/quality assurance of treatment machines": "Machine QC",
  "Software for the calculation of treatment plans": "Treatment plan calculation",
  "Software for quality check/quality assurance of treatment plans": "Treatment plan QC",
  "Software for data transfer verification": "Data transfer verification",
  "Software for data extraction": "Data extraction",
  "Software that assists treatment planning, e.g. BED calculators": "Treatment plan support",
  "N/A": ""
}

S4_NMAPPS = {
  "Software for the determination of individual patient doses": "Individual patient dose",
  "Software used in performing aggregate patient dose audits and statistics": "Aggregate patient dose",
  "Software used to manage and automate machine and device quality control": "Machine QC",
  "Software for image quality assessment": "IQ assessment",
  "Software that may be made available as libraries to be included as part of other software tools": "Libraries",
  "Software tools for extracting clinical features": "Clinical feature extraction",
  "N/A": ""
}

S4_CLASS = {
  "Class I": "Class I",
  "Class IIa": "Class IIa",
  "Class IIb": "Class IIb",
  "Class III": "Class III",
  "I don’t know": "I don't know",
  "N/A": "N/A"
}

S4_RULE = {
  "Rule 9": "Rule 9",
  "Rule 10": "Rule 10",
  "Rule 11": "Rule 11",
  "I don't know": "I don't know",
  "N/A": "N/A"
}

S4_TYPE = {
  "is Standalone": "Is standalone",
  "influences/drives a medical device (hardware)": "Influences medical devices",
  "can be integrated into other products (software or hardware)": "Integrates into other products",
  "N/A": "N/A"
}




"""
SECTION 5
"""

S5_COLS = [
  "ResponseNum",
  "Inform",
  "ExtLib",
  "ExtLibWhich",
  "Annex1Compliant",
  "HasDeclaration",
  "HasCEMark",
  "Justification",
  "Documentation",
  "Conformity",
  "ClinicalEval",
  "ReviewExp",
  "IncidentReport",
]

S5_INFORM = {
  "in instructions for use which are part of the documentation of the MDSW": "Documentation",
  "in written instructions that I provide to my colleagues": "Written instructions",
  "by verbally informing my colleagues": "Verbally",
  "N/A": "N/A"
}



"""
SECTION 6
"""


S6_COLS = [
  "ResponseNum",
  "TrainingSufficient",
  "TrainingNeeds",
  "DevTeam",
  "RAExpert",
  "NatGuide",
  "NatGuideWhich",
]

S6_DEVS = {
  "Dedicated team": "Dedicated team",
  "IT experts": "IT",
  "Medical Physicists": "MP",
  "I don’t know": "I don’t know"
}





"""
SECTION 7
"""

S7_COLS = [
  "ResponseNum",
  "Impression",
  "Impact",
  "Changes",
  "Resources",
  "ContactPerson",
  "Future",
  "Thoughts"
]


REP_LABELS = {
    "CountryCode": COUNTRIES,
    "WorkExp": WORKEXPERIENCE,
    "SoftwareExp": EXPERIENCE,
    "RegExp": EXPERIENCE,
    "Staffing": HRQTY
}

REP_LABELS_REGEX = {
    "Specialty": S1_SPECIALTIES,
    "QMSResp": S2_RESPONSIBLES,
    "WhichStandards": S2_STANDARDS,
    "TestMethods": S2_TESTS,
    "S3Motivation": S3_MOTIVATION,
    "S3DIRApp": S3_DIRAPPS,
    "S3RTApp": S3_RTAPPS,
    "S3NMApp": S3_NMAPPS,
    "S4AuthProc": S4_AUTH,
    "S4Motivation": S3_MOTIVATION,
    "S4CEMark": S4_YSNIN,
    "S4DIRApp": S4_DIRAPPS,
    "S4DIRAppMDSW": S4_DIRAPPS,
    "S4RTApp": S4_RTAPPS,
    "S4RTAppMDSW": S4_RTAPPS,
    "S4NMApp": S4_NMAPPS,
    "S4NMAppMDSW": S4_NMAPPS,
    "S4MDSWType": S4_TYPE,
    "S4MDRClass": S4_CLASS,
    "S4Share": YNIN,
    "Inform": S5_INFORM,
    "DevTeam": S6_DEVS
}

REP_LABELS_SINGLECHOICE = {
  "ExtLib": YNIN,
  "Annex1Compliant": YNIN,
  "HasDeclaration": YNIN,
  "HasCEMark": YNIN,
  "Justification": YNIN,
  "Documentation": YNIN,
  "Conformity": YNIN,
  "ClinicalEval": YNIN,
  "ReviewExp": YNIN,
  "IncidentReport": YNIN
}