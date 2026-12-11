import pandas as pd
import numpy as np
from fields import NEWCOLS, REP_LABELS, REP_LABELS_REGEX, REP_LABELS_SINGLECHOICE


df = pd.read_csv("../data/survey4.csv", keep_default_na=False)

def rep_with_other(x, options):
    if isinstance(x, list):
        l = [opt if opt in options else 'Other' for opt in x]
        return ";".join(l)
    else:
        return x


# Add Response Number
df.insert(loc=0, column='ResponseNum', value=np.arange(len(df)))

# Column rename
df = df.rename(columns=NEWCOLS)

# Fix country names
df["Country"] = np.where(df["Country"] == "Other", df["CountryAlt"], df["Country"])
df["CountryCode"] = df["Country"]

# Replace labels
df = df.replace(REP_LABELS)
df = df.replace(REP_LABELS_REGEX, regex=True)


# Manual fix of some of the options

# row, column = new value
# df.loc[3, 'WhichStandards'] = np.nan
df.loc[71, 'TestMethods'] = "I don't know"

# Answered No to HasQMS but still provided response to QMSResp
df.loc[38, 'QMSResp'] = np.nan
df.loc[44, 'QMSResp'] = np.nan
df.loc[54, 'QMSResp'] = np.nan
df.loc[67, 'QMSResp'] = np.nan
df.loc[71, 'QMSResp'] = np.nan

# In Section 4, did not select option for software development, but then selected option as MDSW.
df.loc[18, 'S4RTApp'] = 'Auto-contouring;N/A'
df.loc[40, 'S4RTApp'] = 'Auto-contouring;Machine QC;Treatment plan calculation;Treatment plan QC;Data transfer verification;Data extraction;Treatment plan support'
df.loc[71, 'S4RTApp'] = 'Treatment plan QC'
df.loc[80, 'S4RTApp'] = 'Treatment plan support;Other'
df.loc[75, 'S4NMApp'] = 'Individual patient dose;Aggregate patient dose;Machine QC;IQ assessment;Libraries;Clinical feature extraction;Other'


# drop non-EFOMP countries

df = df.query("CountryCode != ['AM', 'LB']")



# special case for bracketed statements
df = df.replace(
    to_replace=r"Software for the determination of individual patient doses \(e.g. Monte Carlo tools, spreadsheet based\)",
    value="Individual patient dose",
    regex=True
)

df = df.replace(
    to_replace=r"Software that may be made available as libraries to be included as part of other software tools \(e.g. PyDICOM, Pylinac\)",
    value="Libraries",
    regex=True
)

df = df.replace(
    to_replace=r"Software that may be made available as libraries to be included as part of other software tools",
    value="Libraries",
    regex=True
)

df = df.replace(
    to_replace=r"influences/drives a medical device \(hardware\)",
    value="Influences medical devices",
    regex=True
)

df = df.replace(
    to_replace=r"can be integrated into other products \(software or hardware\)",
    value="Integrates into other products",
    regex=True
)

# Save clean data
df.to_csv("../data/data_clean.csv", index=False)


# Replace other options with "Other"
for col, opt_dict in REP_LABELS_REGEX.items():
    options = list(opt_dict.values())
    df[col] = df[col].str.split(";").apply(rep_with_other, options=options)


for col, opt_dict in REP_LABELS_SINGLECHOICE.items():
    options = list(opt_dict.values()) + [np.nan]
    df[col] = df[col].apply(lambda x: x if x in options else 'Other')

# Save clean options
df.to_csv("../data/data_clean_options.csv", index=False)


