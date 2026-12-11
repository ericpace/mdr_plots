import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
import matplotlib.patches as mpatches
from src import plotting


df = pd.read_csv("data/data_clean_options.csv")

# fig-demographics
# Respondent's relevant experiences, country of work, and staffing levels. Multiple specialties could be selected. CE=Clinical Engineering, CSC=Clinical Scientific Computing; NI=Non-Ionising; NRA=National Radiation Authority.
plotting.make_s1_barplot(df)


# fig-s2
# Quality management of in-house developed software. QMS=Quality Management System; VCS=Version Control System; RE=Regulatory Experts; QAD=Quality Assurance Department.
plotting.make_s2_barplot(df)


# Filter to only show responses where in-house software is actually developed.
s3s4_df = df.copy()

s3_plot_cols = ['S3Motivation', 'S3CommercialAlt', 'S3DevFreq', 'S3DIRApp', 'S3RTApp', 'S3NMApp', 'S3CommercialDev', 'S3Share']
s4_plot_cols = ['S4Permission', 'S4AuthProc', 'S4Motivation', 'S4CommercialAlt', 'S4CEMark', 'S4DevFreq', 'S4DIRApp', 'S4DIRAppMDSW', 'S4RTApp', 'S4RTAppMDSW', 'S4NMApp', 'S4NMAppMDSW', 'S4MDRClass', 'S4MDRRule', 'S4MDSWType', 'S4Share']

s3s4_df.loc[s3s4_df['S3DevFreq'].isin(['Never', np.nan]), s3_plot_cols] = np.nan
s3s4_df.loc[s3s4_df['S4DevFreq'].isin(['Never', np.nan]), s4_plot_cols] = np.nan


# fig-s3s4-1
# Part 1. In-house software development for clinical and academic use. Data filtered to only show responses where in-house software is actually developed, i.e. where the answer to the question 'How often do you develop in-house software' was either 'often' or 'rarely'.
plotting.make_s3s4_barplot_1(s3s4_df)

# fig-s3s4-2
# Part 2. In-house software development for clinical and academic use. Data filtered to only show responses where in-house software is actually developed, i.e. where the answer to the question 'How often do you develop in-house software' was either 'often' or 'rarely'.
plotting.make_s3s4_barplot_2(s3s4_df)

# fig-s3s4-3
# Part 3. In-house software development for clinical and academic use. Data filtered to only show responses where in-house software is actually developed, i.e. where the answer to the question 'How often do you develop in-house software' was either 'often' or 'rarely'.
plotting.make_s3s4_barplot_3(s3s4_df)

# fig-s5-1
# Part 1. MDR Compliance for in-house MDSW.
plotting.make_s5_barplot_1(df)

# fig-s5-2
# Part 2. MDR Compliance for in-house MDSW.
plotting.make_s5_barplot_2(df)

# fig-s6
# MDR Compliance for in-house MDSW.
plotting.make_s6_barplot(df)

# fig-xt-qms-standard
# Cross tab of QMS and Standard implementation.
plotting.make_crosstab(df, 'HasStandards', 'HasQMS', "Has Standard", "Has QMS")

# fig-xt-qms-vcs
# Cross tab of QMS and Standard implementation.
plotting.make_crosstab(df, 'UsesVCS', 'HasQMS', "Uses VCS", "Has QMS")

# fig-xt-standard-vcs
# Cross tab of QMS and Standard implementation.
plotting.make_crosstab(df, 'UsesVCS', 'HasStandards', "Uses VCS", "Has Standard")