import pandas as pd
import numpy as np
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
import matplotlib.patches as mpatches
import matplotlib.ticker as mtick
import matplotlib as mpl
from matplotlib.colors import LinearSegmentedColormap
from src.countries import EFOMP_COUNTRIES

mpl.rcParams.update(mpl.rcParamsDefault)

mpl.rcParams['axes.spines.top'] = False
mpl.rcParams['axes.spines.right'] = False
mpl.rcParams['axes.spines.bottom'] = False
mpl.rcParams['xtick.major.top'] = False
mpl.rcParams['xtick.major.bottom'] = False
mpl.rcParams['xtick.minor.bottom'] = False

# orange = (0.93, 0.57, 0.42)
# lightorange = (0.96, 0.73, 0.64)
# green = (0.5, 0.75, 0.65)

lgr = (0.8, 0.83, 0.80)
gr = (0.59, 0.83, 0.73)
bl = (0.23, 0.58, 0.66)

bar_label_style = dict(boxstyle="square",lw=0, ec=(0.8,0.8,0.8), fc=(1,1,1), alpha=0.0)
title_props = dict(loc='left', weight='bold', fontsize=10)


def savefigure(fig, fn):

    for filetype in ['pdf']: # ['pdf', 'jpg', 'png']:
        path = Path('plots') / filetype / f"{fn}.{filetype}"

        if filetype == 'jpg':
            fig.savefig(path, bbox_inches='tight', dpi=150)
        else:
            fig.savefig(path, bbox_inches='tight', dpi=150)



def set_grid(ax, min=0, max=71, is_percentage=False):
    # gridstyle cannot be set in rcparams prior to 3.11.
    ax.grid(which="major", linestyle='-', color='silver', lw=0.5, alpha=0.9, axis='x')
    ax.grid(which="minor", linestyle='-', color='gainsboro', lw=0.4, alpha=0.9, axis='x')
    ax.xaxis.set_ticks(np.arange(min, max, 10))
    ax.xaxis.set_ticks(np.arange(min, max, 2), minor=True)

    # Add percent sign
    if is_percentage:
        ax.xaxis.set_major_formatter(
            mtick.FuncFormatter(lambda x, _: f"{x:.0f}%")
        )
    else:
        ax.xaxis.set_major_formatter(
            mtick.FuncFormatter(lambda x, _: f"{x:.0f}")
        )


def get_mp_involvement_crosstab(df, col):
    """
    Return a crosstab with separate columns for MP involvement and non-involvement
    """

    ndf = df[['ResponseNum', col]].copy(deep=False)
    ndf['isMP'] = 'No'
    ndf.loc[ndf[col].str.contains('MP', na=False), 'isMP'] = 'Yes'

    ndf[col] = ndf[col].str.split(";")
    ndf = ndf.explode(col)
    xt = pd.crosstab(ndf[col], ndf['isMP']).sort_values(by=['Yes', 'No'])

    return xt




def data_for_multibar(df_, include_na=False):

    """
    Takes columns in the following order with these names:

    ResponseNum: ResponseNum
    A: Section 3 count
    B: Section 3 count of MDSW
    C: Section 4
    D: Section 4 count of MDSW

    Prepares a crosstab in the format below:

    Section | Options | C1  | C2
    ----------------------------
    Academic| Often   | 5   | 2

    Where C1 is *Apps and C2 is *AppsMDSW
    """

    ndf = df_.melt(id_vars=['ResponseNum'], value_vars=['A', 'B', 'C', 'D'])
    ndf['value'] = ndf['value'].str.split(";")
    ndf = ndf.explode('value')
    ndf = pd.crosstab(ndf['value'], ndf['variable'], dropna=False).reset_index()
    ndf = ndf.dropna()


    ndf = ndf.rename(columns={"value": "Options"})
    ndf = ndf.melt(id_vars=['Options'])
    ndf['Section'] = 'Academic'
    ndf.loc[ndf['variable'].str.contains('C'), 'Section'] = 'Clinical'
    ndf.loc[ndf['variable'].str.contains('D'), 'Section'] = 'Clinical'

    rep_dict = {"A": "C1", "C": "C1", 
                "B": "C2", "D": "C2"}

    ndf['variable'] = ndf['variable'].replace(rep_dict)

    ndf = ndf[['Section', 'Options', 'variable', 'value']]
    ndf = ndf.pivot(index=['Section', 'Options'], columns='variable', values='value').reset_index()
    ndf = ndf.sort_values(by=['Section', 'C1'], ascending=[False, False])
    if not include_na:
        ndf = ndf[ndf['Options']!='N/A']

    return ndf


def multibar_plot(df_, ax, order=None):
    """
    Prepares a plot which is both stacked and categorical.

    Requires a dataframe in the format below:

    Section | Options | C1  | C2
    ----------------------------
    Academic| Often   | 5   | 2

    Where C1 is *Apps and C2 is *AppsMDSW

    """

    # Based on:
    # https://stackoverflow.com/questions/59922701/how-can-i-group-a-stacked-bar-chart

    df_.set_index(['Section', 'Options'], inplace=True)
    df0 = df_.reorder_levels(['Options', 'Section']).sort_index()
    df0 = df0.unstack(level=-1) # unstack the 'Section' column

    # Re-order
    if order is None:
        df0 = df0.sort_values(by=[('C1','Academic'),('C1','Academic')], ascending=[True, True])
    else:
        o = reversed(order)
        df0 = df0.reindex(o)

    (df0['C1']).plot(kind='barh', color=[bl, lgr], rot=0, ax=ax, width=0.8)
    # ax.bar_label(ax.containers[0], fmt='{:,.0f}%', padding=2, color='k', fontsize=5, fontweight='bold', bbox=bar_label_style)
    # ax.bar_label(ax.containers[1], fmt='{:,.0f}%', padding=2, color='k', fontsize=5, fontweight='bold', bbox=bar_label_style)

    df0['C2'].plot(kind='barh', color=[bl, gr], rot=0, ax=ax, width=0.8)
    # ax.bar_label(ax.containers[3], fmt='{:,.0f}%', padding=2, color='k', fontsize=5, fontweight='bold', bbox=bar_label_style)

    ax.get_legend().remove()
    
    # format_ax_style(ax)


def make_s1_barplot(df):
    plt.switch_backend('Agg')
    
    fig = plt.figure(figsize=(11.5, 8))

    gs1 = GridSpec(4, 2, top=0.97, bottom=0.45, right=0.98, wspace=0.218, width_ratios=[0.978,1], hspace=0.6)
    ax1 = fig.add_subplot(gs1[0,0])
    ax2 = fig.add_subplot(gs1[1,0])
    ax3 = fig.add_subplot(gs1[2,0])
    ax4 = fig.add_subplot(gs1[3,0])
    ax5 = fig.add_subplot(gs1[0:4, 1])

    gs2 = GridSpec(1, 1, top=0.38, bottom=0.05, right=0.972, hspace=0.05)
    ax6 = fig.add_subplot(gs2[:, :])


    responses = 81
    norm = 100 / responses
    cstm_years = {'<5y': 3, '5-10y': 2, '11-20y': 1, '>20y': 0}

    # Work Experience
    ax1.set_title('Work experience (n=81)', **title_props)
    ndf = df['WorkExp'].value_counts().reset_index().sort_values(by='WorkExp', key=lambda x: x.map(cstm_years)).set_index('WorkExp') * norm
    ndf.plot(kind="barh", color=gr, rot=0, ax=ax1, width=0.6)
    ax1.bar_label(ax1.containers[0], fmt='{:,.0f}%', padding=2, color='k', fontsize=7, fontweight='bold', bbox=bar_label_style)
    ax1.set_ylabel(None)
    ax1.tick_params(axis='x', pad=-3, labeltop=True)
    ax1.get_legend().remove()


    # Software Experience
    cstm_yn = {'No': 3, 'Yes, informal': 2, 'Yes, CPD': 1, 'Yes, formal': 0}
    ax2.set_title('Software experience (n=81)', **title_props)
    ndf = df['SoftwareExp'].value_counts().reset_index().sort_values(by='SoftwareExp', key=lambda x: x.map(cstm_yn)).set_index('SoftwareExp') * norm
    ndf.plot(kind="barh", color=gr, rot=0, ax=ax2, width=0.6)
    ax2.bar_label(ax2.containers[0], fmt='{:,.0f}%', padding=2, color='k', fontsize=7, fontweight='bold', bbox=bar_label_style)
    ax2.set_ylabel(None)
    ax2.get_legend().remove()


    # Regulatory Experience
    cstm_yn = {'No': 3, 'Yes, informal': 2, 'Yes, CPD': 1, 'Yes, formal': 0}
    ax3.set_title('Regulatory experience (n=81)', **title_props)
    ndf = df['RegExp'].value_counts().reset_index().sort_values(by='RegExp', key=lambda x: x.map(cstm_yn)).set_index('RegExp') * norm
    ndf.plot(kind="barh", color=gr, rot=0, ax=ax3, width=0.6)
    ax3.bar_label(ax3.containers[0], fmt='{:,.0f}%', padding=2, color='k', fontsize=7, fontweight='bold', bbox=bar_label_style)
    ax3.set_ylabel(None)
    ax3.get_legend().remove()


    # Staffing
    cstm_qty = {'<5': 3, '5-10': 2, '11-20': 1, '>20': 0}
    ax4.set_title('Staffing (n=81)', **title_props)
    ndf = df['Staffing'].value_counts().reset_index().sort_values(by='Staffing', key=lambda x: x.map(cstm_qty)).set_index('Staffing') * norm
    ndf.plot(kind="barh", color=gr, rot=0, ax=ax4, width=0.6)
    ax4.bar_label(ax4.containers[0], fmt='{:,.0f}%', padding=2, color='k', fontsize=7, fontweight='bold', bbox=bar_label_style)
    ax4.set_ylabel(None)
    ax4.tick_params(axis='x', pad=-2, labelbottom=True)
    ax4.get_legend().remove()


    # Set gridstyle and range
    plot_max = 51
    for ax in [ax1, ax2, ax3, ax4]:
        set_grid(ax, max=plot_max, is_percentage=True)
        ax.set_xlim(0, plot_max)


    # Country of work
    ax5.set_title('Country (n=81)', **title_props)
    ndf = df['CountryCode'].value_counts(ascending=True) * norm
    colors = [gr if cc in EFOMP_COUNTRIES else lgr for cc in list(ndf.index)]
    ndf.plot(kind="barh", color=colors, rot=0, ax=ax5, width=0.6)
    ax5.bar_label(ax5.containers[0], fmt='{:,.0f}%', padding=2, color='k', fontsize=7, fontweight='bold', bbox=bar_label_style)

    plot_max = 31
    set_grid(ax5, max=plot_max, is_percentage=True)
    ax5.set_xlim(0, plot_max)
    ax5.tick_params(axis='x', pad=-3, labeltop=True)
    ax5.tick_params(axis='x', pad=-2, labelbottom=True)
    ax5.set(xlabel=None, ylabel=None)


    # Specialty
    ax6.set_title('Specialty (n=81, MRQ)', **title_props)
    num_mp = df['Specialty'].str.split(";").explode().value_counts()['MP']
    num_not_mp = len(df) - num_mp

    xt = get_mp_involvement_crosstab(df, 'Specialty')
    xt['No'], xt['Yes'] = xt['No'] * norm, xt['Yes'] * norm
    (xt['No']+xt['Yes']).plot(kind='barh', color=lgr, rot=0, ax=ax6, width=0.67)
    xt['Yes'].plot(kind='barh', color=gr, rot=0, ax=ax6, width=0.67)
    ax6.bar_label(ax6.containers[0], fmt='{:,.0f}%', padding=3, color='k', fontsize=7, fontweight='bold', bbox=bar_label_style)
    plot_max = 101
    set_grid(ax6, max=plot_max, is_percentage=True)
    ax6.set_xlim(0, plot_max)
    ax6.set_ylabel(None)
    ax6.tick_params(axis='x', pad=-2, labelbottom=True)


    # Specialty Legend
    gr_patch = mpatches.Patch(color=gr, label=f"Also an MP (n={num_mp})")
    lgr_patch = mpatches.Patch(color=lgr, label=f"Not an MP (n={num_not_mp})")
    ax6.legend(title="Respondent was", 
                    handles=[gr_patch, lgr_patch], 
                    edgecolor='w', 
                    loc='center',
                    bbox_to_anchor=(0.33, 0.5))

    # fig.savefig('plots/pdf/s1_plot.pdf', bbox_inches='tight')
    # fig.savefig('plots/jpg/s1_plot.jpg', bbox_inches='tight', dpi=150)
    # fig.savefig('plots/png/s1_plot.png', bbox_inches='tight')

    savefigure(fig, 's1_plot')
    plt.close()
    

def make_s2_barplot(df):

    rows = 13
    cols = 1
    height_ratios = [3, 0, # plot, gap
                    7, 0,
                    3, 0,
                    10, 0,
                    3, 0,
                    9, 0,
                    3]

    fig = plt.figure(figsize=(9.5,12))
    gs = GridSpec(rows, cols,
                    height_ratios=height_ratios, 
                    hspace=0.5, wspace=0.45)

    axes = [
        fig.add_subplot(gs[0]),
        fig.add_subplot(gs[2]),
        fig.add_subplot(gs[4]),
        fig.add_subplot(gs[6]),
        fig.add_subplot(gs[8]),
        fig.add_subplot(gs[10]),
        fig.add_subplot(gs[12]),
    ]

    responses = 81
    norm = 100 / responses

    # QMS plot
    cstm_yn = {'No': 2, 'Yes': 1, "I don't know": 0}
    axes[0].set_title('Has your org implemented an appropriate QMS for in-house software development? (n=81)', **title_props)
    ndf = df['HasQMS'].value_counts().reset_index().sort_values(by='HasQMS', key=lambda x: x.map(cstm_yn)).set_index('HasQMS') * norm
    ndf.plot(kind="barh", color=gr, rot=0, ax=axes[0], width=0.6)
    axes[0].bar_label(axes[0].containers[0], fmt='{:,.1f}%', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)
    axes[0].tick_params(axis='x', pad=-3, labeltop=True)
    axes[0].get_legend().remove()


    # QMSResp plot
    num_answered = len(df) - int(df['QMSResp'].isna().sum())
    qmsr_norm = 100 / num_answered
    num_mp = df['QMSResp'].str.split(";").explode().value_counts()['MP']
    num_not_mp = num_answered - num_mp

    axes[1].set_title(f"If yes, who is responsible for the implementation of your QMS? (n={num_answered}, MRQ)", **title_props)

    xt = get_mp_involvement_crosstab(df, 'QMSResp')
    xt['No'], xt['Yes'] = xt['No'], xt['Yes']
    (xt['No']+xt['Yes']).plot(kind='barh', color=lgr, rot=0, ax=axes[1], width=0.67)
    xt['Yes'].plot(kind='barh', color=gr, rot=0, ax=axes[1], width=0.67)
    axes[1].bar_label(axes[1].containers[0], fmt='{:,.0f}', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)
    # axes[1].tick_params(axis='x', pad=-3, labeltop=True)


    # QMSResp legend
    gr_patch = mpatches.Patch(color=gr, label=f"MP shared resp. (n={num_mp})")
    lgr_patch = mpatches.Patch(color=lgr, label=f"MP did not share resp. (n={num_not_mp})")
    axes[1].legend(title="", 
                    handles=[gr_patch, lgr_patch], 
                    edgecolor='w', 
                    loc='center right',
                    bbox_to_anchor=(0.81, 0.5))



    # Standards plot
    axes[2].set_title("Has your org implemented standards for in-house software development? (n=81)", **title_props)
    ndf = df['HasStandards'].value_counts(ascending=True) * norm
    ndf.plot(kind="barh", color=gr, rot=0, ax=axes[2], width=0.6)
    axes[2].bar_label(axes[2].containers[0], fmt='{:,.1f}%', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)


    # What standard plot
    num_answered = len(df) - int(df['WhichStandards'].isna().sum())
    s_norm = 100 / num_answered
    standards = {'ISO13485': 8, 'ISO14971': 7, 'IEC62304': 6, 'ISO/IEC27001': 5, 'ISO81001-5-1': 4, 'IEC82304-1': 3, 'IEC62366-1': 2, 'Other': 1, "I don't know": 0}

    axes[3].set_title(f"If yes, which standards have been implemented? (n={num_answered}, MRQ)", **title_props)
    ndf = df["WhichStandards"].str.split(";").explode().value_counts().reset_index().sort_values(by='WhichStandards', key=lambda x: x.map(standards)).set_index('WhichStandards')
    ndf.plot(kind="barh", color=gr, rot=0, ax=axes[3], width=0.6)
    axes[3].bar_label(axes[3].containers[0], fmt='{:,.0f}', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)
    axes[3].get_legend().remove()
    # axes[3].tick_params(axis='x', pad=-3, labeltop=True)


    # VCS plot
    axes[4].set_title("Do you use a VCS for in-house software development? (n=81)", **title_props)
    ndf = df['UsesVCS'].value_counts(ascending=True) * norm
    ndf.plot(kind="barh", color=gr, rot=0, ax=axes[4], width=0.6)
    axes[4].bar_label(axes[4].containers[0], fmt='{:,.1f}%', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)


    # Testing method plot
    axes[5].set_title("What method does your org follow to test in-house software? (n=81, MRQ)", **title_props)
    ndf = df["TestMethods"].str.split(";").explode().value_counts(ascending=True) * norm
    ndf.plot(kind="barh", color=gr, rot=0, ax=axes[5], width=0.6)
    axes[5].bar_label(axes[5].containers[0], fmt='{:,.1f}%', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)


    # Resources plot
    axes[6].set_title("Does your org have dedicated resources for in-house software development? (n=81)", **title_props)
    ndf = df['HasResources'].value_counts(ascending=True) * norm
    ndf.plot(kind="barh", color=gr, rot=0, ax=axes[6], width=0.6)
    axes[6].bar_label(axes[6].containers[0], fmt='{:,.1f}%', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)
    axes[6].tick_params(axis='x', pad=-1, bottom=False, labelbottom=True)


    # Set gridstyle and range
    plot_max = 81
    for i in range(0,7):
        axes[i].set(xlabel=None, ylabel=None)
        set_grid(axes[i], max=plot_max, is_percentage=False)
        axes[i].set_xlim(0, plot_max)

    # set_grid(axes[1], max=31, is_percentage=False)
    # axes[1].set_xlim(0, 81)
    #
    # set_grid(axes[3], max=21, is_percentage=False)
    # axes[3].set_xlim(0, 81)
    
    # fig.savefig('plots/pdf/s2_plot.pdf', bbox_inches='tight')
    # fig.savefig('plots/jpg/s2_plot.jpg', bbox_inches='tight', dpi=150)
    # fig.savefig('plots/png/s2_plot.png', bbox_inches='tight')

    savefigure(fig, 's2_plot')
    plt.close()


def make_s3s4_barplot_1(df):
    rows = 9
    cols = 1

    height_ratios = [4, 0.0, # plot, gap
                    8, 0,
                    5*1.7, 0,
                    4*1.8, 0,
                    5]

    fig = plt.figure(figsize=(11.5,10.5))
    gs = GridSpec(rows, cols, 
                    height_ratios=height_ratios, 
                    hspace=0.5, wspace=0.75)

    axes = [
        fig.add_subplot(gs[0]),
        fig.add_subplot(gs[2]),
        fig.add_subplot(gs[4]),
        fig.add_subplot(gs[6]),
        fig.add_subplot(gs[8]),
    ]

    responses = 81
    norm = 100 / responses

    # Permission plot
    num_answered = len(df) - int(df['S4Permission'].isna().sum())
    cstm_yn = {'No': 3, 'Yes': 2, "I don't know": 1, "N/A": 0}
    axes[0].set_title(f"Does your hospital permit the development/use of in-house software? (n={num_answered})", **title_props)
    ndf = df['S4Permission'].value_counts().reset_index().sort_values(by='S4Permission', key=lambda x: x.map(cstm_yn)).set_index('S4Permission') * norm
    ndf.plot(kind="barh", color=gr, rot=0, ax=axes[0], width=0.7)  # colors[5]
    axes[0].bar_label(axes[0].containers[0], fmt='{:,.1f}%', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)
    axes[0].tick_params(axis='x', pad=-3, labeltop=True)
    axes[0].get_legend().remove()

    # Authorisation plot
    num_answered = len(df) - int(df['S4AuthProc'].isna().sum())
    cstm_auth_method = {'No': 7, 'None for development': 6, 'Internal authorisation for development': 5, 'Internal authorisation for development, use': 4, 'External authorisation for development': 3, "I don't know": 2, "Other": 1, "N/A": 0}
    axes[1].set_title(f"Does your hospital require internal/external authorization for development/use of in-house software? (n={num_answered})", **title_props)
    ndf = df['S4AuthProc'].value_counts().reset_index().sort_values(by='S4AuthProc', key=lambda x: x.map(cstm_auth_method)).set_index('S4AuthProc') * norm
    ndf.plot(kind="barh", color=gr, rot=0, ax=axes[1], width=0.7)
    axes[1].bar_label(axes[1].containers[0], fmt='{:,.1f}%', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)
    axes[1].get_legend().remove()

    # Motivation plot
    axes[2].set_title("What is your motivation for developing/using in-house software? (n=81, MRQ)", **title_props)
    ndf = pd.DataFrame(data={
        'ResponseNum': df['ResponseNum'].values,
        'A': df['S3Motivation'].values,
        'B': 0,
        'C': 0,
        'D': df['S4Motivation'].values,
    })
    ndf = data_for_multibar(ndf)
    ndf['C1'], ndf['C2'] = ndf['C1'] * norm, ndf['C2'] * norm
    multibar_plot(ndf, axes[2])
    axes[2].bar_label(axes[2].containers[0], fmt='{:,.1f}%', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)
    axes[2].bar_label(axes[2].containers[3], fmt='{:,.1f}%', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)

    # Legend
    gr_patch = mpatches.Patch(color=gr, label='Clinical use')
    bl_patch = mpatches.Patch(color=bl, label='Academic use')
    axes[2].legend(title="",
                    handles=[gr_patch, bl_patch],
                    edgecolor='w',
                    loc='center right',
                    bbox_to_anchor=(0.99, 0.1))

    # Commercial Alt plot
    axes[3].set_title("If there are commercial alternatives available, how often do you use them? (n=81)", **title_props)
    ndf = pd.DataFrame(data={
        'ResponseNum': df['ResponseNum'].values,
        'A': df['S3CommercialAlt'].values,
        'B': 0,
        'C': 0,
        'D': df['S4CommercialAlt'].values,
    })
    ndf = data_for_multibar(ndf, include_na=True)
    ndf['C1'], ndf['C2'] = ndf['C1'] * norm, ndf['C2'] * norm
    multibar_plot(ndf, axes[3], order=['Often', 'Rarely', 'Never', 'N/A'])
    axes[3].bar_label(axes[3].containers[0], fmt='{:,.1f}%', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)
    axes[3].bar_label(axes[3].containers[3], fmt='{:,.1f}%', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)

    # CE Mark plot
    cstm_yn = {'No': 4, 'Yes': 3, "I don't know how": 2, "Other": 1, "N/A": 0}
    axes[4].set_title("Do you research for CE-marked products before developing in-house software? (n=81)", **title_props)
    ndf = df['S4CEMark'].value_counts().reset_index().sort_values(by='S4CEMark', key=lambda x: x.map(cstm_yn)).set_index('S4CEMark') * norm
    ndf.plot(kind="barh", color=gr, rot=0, ax=axes[4], width=0.7)
    axes[4].bar_label(axes[4].containers[0], fmt='{:,.1f}%', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)
    axes[4].tick_params(axis='x', pad=-1, bottom=False, labelbottom=True)
    axes[4].get_legend().remove()

    # Set gridstyle and range
    plot_max = 71
    for i in range(0,5):
        axes[i].set(xlabel=None, ylabel=None)
        set_grid(axes[i], max=plot_max, is_percentage=False)
        axes[i].set_xlim(0, plot_max)
    
    # fig.savefig('plots/pdf/s34_1_plot.pdf', bbox_inches='tight')
    # fig.savefig('plots/jpg/s34_1_plot.jpg', bbox_inches='tight', dpi=150)
    # fig.savefig('plots/png/s34_1_plot.png', bbox_inches='tight')

    savefigure(fig, 's34_1_plot')
    plt.close()



def make_s3s4_barplot_2(df):
    rows = 5
    cols = 1


    height_ratios = [7, 0, # plot, gap
                    8, 0,
                    7]

    fig = plt.figure(figsize=(11.5,10))
    gs = GridSpec(rows, cols, 
                height_ratios=height_ratios, 
                hspace=0.25, wspace=0.75)

    axes = [
        fig.add_subplot(gs[0]),
        fig.add_subplot(gs[2]),
        fig.add_subplot(gs[4])
    ]

    responses_dir_academic = len(df) - int(df['S3DIRApp'].isna().sum())
    responses_dir_clinical = len(df) - int(df['S4DIRApp'].isna().sum())

    responses_nm_academic = len(df) - int(df['S3NMApp'].isna().sum())
    responses_nm_clinical = len(df) - int(df['S4NMApp'].isna().sum())
    
    responses_rt_academic = len(df) - int(df['S3RTApp'].isna().sum())
    responses_rt_clinical = len(df) - int(df['S4RTApp'].isna().sum())
    


    # DIR plot
    axes[0].set_title(f"If you develop in-house software for clinical or research use, which category does it fall under?\nDiagnostic & Interventional Radiology (Clinical n={responses_dir_clinical}, Academic n={responses_dir_academic}, MRQ)", **title_props)

    ndf = pd.DataFrame(data={
        'ResponseNum': df['ResponseNum'].values,
        'A': df['S3DIRApp'].values,
        'B': 0,
        'C': df['S4DIRApp'].values,
        'D': df['S4DIRAppMDSW'].values,
    })
    ndf = data_for_multibar(ndf)
    ndf['C1'], ndf['C2'] = ndf['C1'], ndf['C2']
    multibar_plot(ndf, axes[0], order=['IQ assessment', 'Machine QC', 'Libraries', 'Aggregate patient dose', 'Clinical feature extraction', 'Individual patient dose', 'Other'])
    axes[0].bar_label(axes[0].containers[0], fmt='{:,.0f}', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)
    axes[0].bar_label(axes[0].containers[1], fmt='{:,.0f}', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)

    # Legend
    gr_patch = mpatches.Patch(color=gr, label='Clinical use')
    lgr_patch = mpatches.Patch(color=lgr, label='Clinical use (not MDSW)')
    bl_patch = mpatches.Patch(color=bl, label='Academic use')
    axes[0].legend(title="",
                    handles=[gr_patch, lgr_patch, bl_patch], 
                    edgecolor='w', 
                    loc='center right',
                    bbox_to_anchor=(0.9, 0.5))
    axes[0].tick_params(axis='x', pad=-3, labeltop=True)

    # RT plot
    axes[1].set_title(f"If you develop in-house software for clinical or research use, which category does it fall under?\nRadiotherapy (Clinical n={responses_rt_clinical}, Academic n={responses_rt_academic}, MRQ)", **title_props)

    ndf = pd.DataFrame(data={
        'ResponseNum': df['ResponseNum'].values,
        'A': df['S3RTApp'].values,
        'B': 0,
        'C': df['S4RTApp'].values,
        'D': df['S4RTAppMDSW'].values,
    })
    ndf = data_for_multibar(ndf)
    ndf['C1'], ndf['C2'] = ndf['C1'], ndf['C2']
    multibar_plot(ndf, axes[1], order=['Machine QC', 'Data extraction', 'Treatment plan support', 'Treatment plan QC', 'Data transfer verification', 'Treatment plan calculation', 'Auto-contouring', 'Other'])
    axes[1].bar_label(axes[1].containers[0], fmt='{:,.0f}', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)
    axes[1].bar_label(axes[1].containers[1], fmt='{:,.0f}', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)

    # NM plot
    axes[2].set_title(f"If you develop in-house software for clinical or research use, which category does it fall under?\nNuclear Medicine (Clinical n={responses_nm_clinical}, Academic n={responses_nm_academic}, MRQ)", **title_props)

    ndf = pd.DataFrame(data={
        'ResponseNum': df['ResponseNum'].values,
        'A': df['S3NMApp'].values,
        'B': 0,
        'C': df['S4NMApp'].values,
        'D': df['S4NMAppMDSW'].values,
    })
    ndf = data_for_multibar(ndf)
    ndf['C1'], ndf['C2'] = ndf['C1'], ndf['C2']
    multibar_plot(ndf, axes[2], order=['Individual patient dose', 'IQ assessment', 'Machine QC', 'Libraries', 'Aggregate patient dose', 'Clinical feature extraction', 'Other'])
    axes[2].bar_label(axes[2].containers[0], fmt='{:,.0f}', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)
    axes[2].bar_label(axes[2].containers[1], fmt='{:,.0f}', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)
    axes[2].tick_params(axis='x', pad=-1, bottom=False, labelbottom=True)


    # Set gridstyle and range
    plot_max = 41
    for i in range(0,3):
        axes[i].set(xlabel=None, ylabel=None)
        set_grid(axes[i], max=plot_max, is_percentage=False)
        axes[i].set_xlim(0, plot_max)
    
    # fig.savefig('plots/pdf/s34_2_plot.pdf', bbox_inches='tight')
    # fig.savefig('plots/jpg/s34_2_plot.jpg', bbox_inches='tight', dpi=150)
    # fig.savefig('plots/png/s34_2_plot.png', bbox_inches='tight')

    savefigure(fig, 's34_2_plot')
    plt.close()


def make_s3s4_barplot_3(df):
    rows = 9
    cols = 1

    height_ratios = [6, 0.0, # plot, gap
                    5, 0,
                    4, 0,
                    4, 0,
                    5*1.8]

    fig = plt.figure(figsize=(11.5,9))
    gs = GridSpec(rows, cols, 
                height_ratios=height_ratios, 
                hspace=0.5, wspace=0.75)

    n = rows * cols


    axes = [
        fig.add_subplot(gs[0]),
        fig.add_subplot(gs[2]),
        fig.add_subplot(gs[4]),
        fig.add_subplot(gs[6]),
        fig.add_subplot(gs[8]),
    ]

    responses = 81
    norm = 100 / responses


    # MDR Class plot

    cstm_class = {'Class I': 5, 'Class IIa': 4, "Class IIb": 3, "Class III": 2, "I don't know": 1, "N/A": 0}

    axes[0].set_title('If you use in-house MDSW clinically, under which MDR class does your software fall? (n=81, MRQ)', **title_props)
    ndf = df['S4MDRClass'].str.split(";").explode().value_counts().reset_index().sort_values(by='S4MDRClass', key=lambda x: x.map(cstm_class)).set_index('S4MDRClass') * norm
    ndf.plot(kind="barh", color=gr, rot=0, ax=axes[0], width=0.7)
    axes[0].bar_label(axes[0].containers[0], fmt='{:,.1f}%', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)
    axes[0].tick_params(axis='x', pad=-3, labeltop=True)
    axes[0].get_legend().remove()


    # MDR Rule plot
    cstm_rules = {'Rule 9': 4, 'Rule 10': 3, "Rule 11": 2, "I don't know": 1, "N/A": 0}
    axes[1].set_title('Which MDR Annex VIII classification rules do you use to categorise your clinical in-house MDSW? (n=81, MRQ)', **title_props)
    ndf = df['S4MDRRule'].str.split(";").explode().value_counts().reset_index().sort_values(by='S4MDRRule', key=lambda x: x.map(cstm_rules)).set_index('S4MDRRule') * norm
    ndf.plot(kind="barh", color=gr, rot=0, ax=axes[1], width=0.7)
    axes[1].bar_label(axes[1].containers[0], fmt='{:,.1f}%', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)
    axes[1].get_legend().remove()


    # MDR Type plot
    cstm_type = {'Is standalone': 3, 'Integrates into other products': 2, "Influences medical devices": 1, "N/A": 0}
    axes[2].set_title('Your clinical MDSW (n=81, MRQ)', **title_props)
    ndf = df['S4MDSWType'].str.split(";").explode().value_counts().reset_index().sort_values(by='S4MDSWType', key=lambda x: x.map(cstm_type)).set_index('S4MDSWType') * norm
    ndf.plot(kind="barh", color=gr, rot=0, ax=axes[2], width=0.7)
    axes[2].bar_label(axes[2].containers[0], fmt='{:,.1f}%', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)
    axes[2].get_legend().remove()


    # Commercial Dev plot
    cstm_yn = {'No': 3, 'Yes': 2, "I don't know": 1, "N/A": 0}
    axes[3].set_title('Do you develop in-house software for commercial purposes? (n=81)', **title_props)
    ndf = df['S3CommercialDev'].value_counts().reset_index().sort_values(by='S3CommercialDev', key=lambda x: x.map(cstm_yn)).set_index('S3CommercialDev') * norm
    ndf.plot(kind="barh", color=bl, rot=0, ax=axes[3], width=0.7)
    axes[3].bar_label(axes[3].containers[0], fmt='{:,.1f}%', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)
    axes[3].get_legend().remove()


    # Share plot
    axes[4].set_title('Would you consider sharing your in-house MDSW outside your legal entity for clinical use? (n=81)', **title_props)

    ndf = pd.DataFrame(data={
        'ResponseNum': df['ResponseNum'].values,
        'A': df['S3Share'].values,
        'B': 0,
        'C': 0,
        'D': df['S4Share'].values,
    })
    ndf = data_for_multibar(ndf, include_na=True)
    ndf['C1'], ndf['C2'] = ndf['C1'] * norm, ndf['C2'] * norm
    multibar_plot(ndf, axes[4])
    axes[4].bar_label(axes[4].containers[0], fmt='{:,.1f}%', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)
    axes[4].bar_label(axes[4].containers[3], fmt='{:,.1f}%', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)
    axes[4].tick_params(axis='x', pad=-3, labelbottom=True)

    # Legend
    gr_patch = mpatches.Patch(color=gr, label='Clinical use')
    bl_patch = mpatches.Patch(color=bl, label='Academic use')
    axes[4].legend(title="",
                    handles=[gr_patch, bl_patch],
                    edgecolor='w',
                    loc='center right',
                    bbox_to_anchor=(0.9, 0.5))


    # Set gridstyle and range
    max = 91
    for i in range(0, 5):
        axes[i].set(xlabel=None, ylabel=None)
        set_grid(axes[i], max=max, is_percentage=False)
        axes[i].set_xlim(0, max)
    
    # fig.savefig('plots/pdf/s34_3_plot.pdf', bbox_inches='tight')
    # fig.savefig('plots/jpg/s34_3_plot.jpg', bbox_inches='tight', dpi=150)
    # fig.savefig('plots/png/s34_3_plot.png', bbox_inches='tight')

    savefigure(fig, 's34_3_plot')
    plt.close()


def make_s5_barplot_1(df):
    rows = 9
    cols = 1
    width_ratios = [.28, 1]
    height_ratios = [4, 0, # plot, gap
                    3, 0.9, 
                    4, 0, 
                    4, 0.9, 
                    4]

    fig = plt.figure(figsize=(9.5,7))
    gs = GridSpec(rows, cols,
                height_ratios=height_ratios, 
                hspace=0.5, wspace=0.58)

    axes = [
        fig.add_subplot(gs[0]),
        fig.add_subplot(gs[2]),
        fig.add_subplot(gs[4]),
        fig.add_subplot(gs[6]),
        fig.add_subplot(gs[8]),
    ]

    responses = 81
    norm = 100 / responses

    cstm_yn = {'No': 3, 'Yes': 2, "I don't know": 1, "N/A": 0}
    cstm_yno = {'No': 4, 'Yes': 3, "I don't know": 2, "Other": 1, "N/A": 0}


    # Inform plot
    cstm_inform = {'Documentation': 4, 'Written instructions': 3, 'Verbally': 2, 'Other': 1, 'N/A': 0}
    axes[0].set_title("How do you inform potential users of your in-house MDSW of its intended\npurpose, proper use and of any precautions to be taken? (n=81)", **title_props)
    ndf = df['Inform'].value_counts().reset_index().sort_values(by='Inform', key=lambda x: x.map(cstm_inform)).set_index('Inform') * norm
    ndf.plot(kind="barh", color=gr, rot=0, ax=axes[0], width=0.6)
    axes[0].bar_label(axes[0].containers[0], fmt='{:,.1f}%', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)
    axes[0].tick_params(axis='x', pad=-3, labeltop=True)
    axes[0].get_legend().remove()


    # ExtLib plot
    axes[1].set_title("Is your in-house MDSW developed using a third-party toolkit (inc. AI) (n=81)?", **title_props)
    ndf = df['ExtLib'].value_counts().reset_index().sort_values(by='ExtLib', key=lambda x: x.map(cstm_yn)).set_index('ExtLib') * norm
    ndf.plot(kind="barh", color=gr, rot=0, ax=axes[1], width=0.6)
    axes[1].bar_label(axes[1].containers[0], fmt='{:,.1f}%', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)
    axes[1].get_legend().remove()

    # Annex1Compliant plot
    axes[2].set_title("Does your in-house MDSW meet the general safety and performance\nrequirements of Annex I of the MDR? (n=81)", **title_props)
    ndf = df['Annex1Compliant'].value_counts().reset_index().sort_values(by='Annex1Compliant', key=lambda x: x.map(cstm_yno)).set_index('Annex1Compliant') * norm
    ndf.plot(kind="barh", color=gr, rot=0, ax=axes[2], width=0.6)
    axes[2].bar_label(axes[2].containers[0], fmt='{:,.1f}%', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)
    axes[2].get_legend().remove()

    # HasDeclaration plot
    axes[3].set_title("Is your in-house MDSW accompanied by a publicly available declaration? (n=81)", **title_props)
    ndf = df['HasDeclaration'].value_counts().reset_index().sort_values(by='HasDeclaration', key=lambda x: x.map(cstm_yno)).set_index('HasDeclaration') * norm
    ndf.plot(kind="barh", color=gr, rot=0, ax=axes[3], width=0.6)
    axes[3].bar_label(axes[3].containers[0], fmt='{:,.1f}%', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)
    axes[3].get_legend().remove()

    # HasCEMark plot
    axes[4].set_title("Is any of your organization's in-house MDSW CE-marked according to\nArticle 20 of the MDR? (n=81)", **title_props)
    ndf = df['HasCEMark'].value_counts().reset_index().sort_values(by='HasCEMark', key=lambda x: x.map(cstm_yno)).set_index('HasCEMark') * norm
    ndf.plot(kind="barh", color=gr, rot=0, ax=axes[4], width=0.6)
    axes[4].bar_label(axes[4].containers[0], fmt='{:,.1f}%', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)
    axes[4].tick_params(axis='x', pad=-1, bottom=False, labelbottom=True)
    axes[4].get_legend().remove()

    # Set gridstyle and range
    max = 51
    for i in range(0, 5):
        axes[i].set(xlabel=None, ylabel=None)
        set_grid(axes[i], max=max, is_percentage=False)
        axes[i].set_xlim(0, max)
    
    # fig.savefig('plots/s5_plot_1.pdf', bbox_inches='tight')
    # fig.savefig('plots/s5_plot_1.jpg', bbox_inches='tight', dpi=150)
    # fig.savefig('plots/s5_plot_1.png', bbox_inches='tight')

    savefigure(fig, 's5_plot_1')
    plt.close()



def make_s5_barplot_2(df):
    rows = 11
    cols = 1
    height_ratios = [5, 0.8, # plot, gap
                    5, 0.8,
                    5, 0,
                    5, 0.8,
                    5, 0.8,
                    4.3]

    fig = plt.figure(figsize=(9.5,9.5))
    gs = GridSpec(rows, cols,
                    height_ratios=height_ratios, 
                    hspace=0.5, wspace=0.58)

    axes = [
        fig.add_subplot(gs[0]),
        fig.add_subplot(gs[2]),
        fig.add_subplot(gs[4]),
        fig.add_subplot(gs[6]),
        fig.add_subplot(gs[8]),
        fig.add_subplot(gs[10]),
    ]

    responses = 81
    norm = 100 / responses

    cstm_yno = {'No': 4, 'Yes': 3, "I don't know": 2, "Other": 1, "N/A": 0}

    # Justification plot
    axes[0].set_title("Documentation justifies that the target patient group's specific needs\ncannot be met by an equivalent device on the market? (n=81)", **title_props)
    ndf = df['Justification'].value_counts().reset_index().sort_values(by='Justification', key=lambda x: x.map(cstm_yno)).set_index('Justification') * norm
    ndf.plot(kind="barh", color=gr, rot=0, ax=axes[0], width=0.6)
    axes[0].bar_label(axes[0].containers[0], fmt='{:,.1f}%', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)
    axes[0].tick_params(axis='x', pad=-3, labeltop=True)
    axes[0].get_legend().remove()

    # Documentation plot
    axes[1].set_title("In-house MDSW has documentation that addresses manufacturing facility,\nprocess, design, performance, intended purpose? (n=81)", **title_props)
    ndf = df['Documentation'].value_counts().reset_index().sort_values(by='Documentation', key=lambda x: x.map(cstm_yno)).set_index('Documentation') * norm
    ndf.plot(kind="barh", color=gr, rot=0, ax=axes[1], width=0.6)
    axes[1].bar_label(axes[1].containers[0], fmt='{:,.1f}%', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)
    axes[1].get_legend().remove()


    # Conformity plot
    axes[2].set_title("Does your organization perform a conformity assessment of the MDSW\naccording to Article 52? (n=81)", **title_props)
    ndf = df['Conformity'].value_counts().reset_index().sort_values(by='Conformity', key=lambda x: x.map(cstm_yno)).set_index('Conformity') * norm
    ndf.plot(kind="barh", color=gr, rot=0, ax=axes[2], width=0.6)
    axes[2].bar_label(axes[2].containers[0], fmt='{:,.1f}%', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)
    axes[2].get_legend().remove()


    # ClinicalEval plot
    axes[3].set_title("Does your organization perform clinical evaluations of in-house MDSW? (n=81)", **title_props)
    ndf = df['ClinicalEval'].value_counts().reset_index().sort_values(by='ClinicalEval', key=lambda x: x.map(cstm_yno)).set_index('ClinicalEval') * norm
    ndf.plot(kind="barh", color=gr, rot=0, ax=axes[3], width=0.6)
    axes[3].bar_label(axes[3].containers[0], fmt='{:,.1f}%', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)
    axes[3].get_legend().remove()


    # ReviewExp plot
    axes[4].set_title("Does your organization document and review experience gained from\nclinical use of the in-house MDSW? (n=81)", **title_props)
    ndf = df['ReviewExp'].value_counts().reset_index().sort_values(by='ReviewExp', key=lambda x: x.map(cstm_yno)).set_index('ReviewExp') * norm
    ndf.plot(kind="barh", color=gr, rot=0, ax=axes[4], width=0.6)
    axes[4].bar_label(axes[4].containers[0], fmt='{:,.1f}%', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)
    axes[4].get_legend().remove()


    # IncidentReport plot
    axes[5].set_title("Does your organization have a system for recording and reporting\nincidents and corrective actions for in-house MDSW? (n=81)", **title_props)
    ndf = df['IncidentReport'].value_counts().reset_index().sort_values(by='IncidentReport', key=lambda x: x.map(cstm_yno)).set_index('IncidentReport') * norm
    ndf.plot(kind="barh", color=gr, rot=0, ax=axes[5], width=0.6)
    axes[5].tick_params(axis='x', pad=-1, bottom=False, labelbottom=True)
    axes[5].bar_label(axes[5].containers[0], fmt='{:,.1f}%', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)
    axes[5].get_legend().remove()


    # Set gridstyle and range
    max = 51
    for i in range(0, 6):
        axes[i].set(xlabel=None, ylabel=None)
        set_grid(axes[i], max=max, is_percentage=False)
        axes[i].set_xlim(0, max)

    # fig.savefig('plots/s5_plot_2.pdf', bbox_inches='tight')
    # fig.savefig('plots/s5_plot_2.jpg', bbox_inches='tight', dpi=150)
    # fig.savefig('plots/s5_plot_2.png', bbox_inches='tight')

    savefigure(fig, 's5_plot_2')
    plt.close()


def make_s6_barplot(df):
    rows = 7
    cols = 1
    height_ratios = [3, 0, # plot, gap
                    5, 0.8,
                    3, 0.8,
                    3]


    fig = plt.figure(figsize=(9.5,6))
    gs = GridSpec(rows, cols,
                height_ratios=height_ratios, 
                hspace=0.5, wspace=0.58)


    axes = [
        fig.add_subplot(gs[0]),
        fig.add_subplot(gs[2]),
        fig.add_subplot(gs[4]),
        fig.add_subplot(gs[6]),
    ]

    responses = 81
    norm = 100 / responses

    cstm_yn = {'No': 2, 'Yes': 1, "I don't know": 0}

    # TrainingSufficient plot
    axes[0].set_title("Do you feel you have received sufficient training/information\nto apply the MDR to your work? (n=81)", **title_props)
    ndf = df['TrainingSufficient'].value_counts().reset_index().sort_values(by='TrainingSufficient', key=lambda x: x.map(cstm_yn)).set_index('TrainingSufficient') * norm
    ndf.plot(kind="barh", color=gr, rot=0, ax=axes[0], width=0.6)
    axes[0].bar_label(axes[0].containers[0], fmt='{:,.1f}%', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)
    axes[0].tick_params(axis='x', pad=-3, labeltop=True)
    axes[0].get_legend().remove()


    # DevTeam plot
    axes[1].set_title("Who does the software development in your organization? (n=81, MRQ)", **title_props)

    xt = get_mp_involvement_crosstab(df, 'DevTeam')
    xt['No'], xt['Yes'] = xt['No'] * norm, xt['Yes'] * norm
    (xt['No']+xt['Yes']).plot(kind='barh', color=lgr, rot=0, ax=axes[1], width=0.67)
    xt['Yes'].plot(kind='barh', color=gr, rot=0, ax=axes[1], width=0.67)
    axes[1].bar_label(axes[1].containers[0], fmt='{:,.1f}%', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)


    # DevTeam Legend
    gr_patch = mpatches.Patch(color=gr, label='MP was part of dev team')
    lgr_patch = mpatches.Patch(color=lgr, label='MP was not part of dev team')
    axes[1].legend(title="", 
                    handles=[gr_patch, lgr_patch], 
                    edgecolor='w', 
                    loc='center right',
                    bbox_to_anchor=(0.95, 0.5))


    # RAExpert plot
    axes[2].set_title("Does your legal entity employ a Regulatory Affairs expert/team\nto ensure MDR compliance of your in-house software? (n=81)", **title_props)
    ndf = df['RAExpert'].value_counts().reset_index().sort_values(by='RAExpert', key=lambda x: x.map(cstm_yn)).set_index('RAExpert') * norm
    ndf.plot(kind="barh", color=gr, rot=0, ax=axes[2], width=0.6)
    axes[2].bar_label(axes[2].containers[0], fmt='{:,.1f}%', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)
    axes[2].get_legend().remove()

    # NatGuide plot
    axes[3].set_title("Are there any national guidelines or initiatives, such as working groups\nor forums, to help you implement the MDR? (n=81)", **title_props)
    ndf = df['NatGuide'].value_counts().reset_index().sort_values(by='NatGuide', key=lambda x: x.map(cstm_yn)).set_index('NatGuide') * norm
    ndf.plot(kind="barh", color=gr, rot=0, ax=axes[3], width=0.6)
    axes[3].tick_params(axis='x', pad=-1, bottom=False, labelbottom=True)
    axes[3].bar_label(axes[3].containers[0], fmt='{:,.1f}%', padding=2, color='k', fontsize=8, fontweight='bold', bbox=bar_label_style)
    axes[3].get_legend().remove()

    # Set gridstyle and range
    plot_max = 81
    for i in range(0,4):
        axes[i].set(xlabel=None, ylabel=None)
        set_grid(axes[i], max=plot_max, is_percentage=False)
        axes[i].set_xlim(0, plot_max)

    # fig.savefig('plots/s6_plot.pdf', bbox_inches='tight')
    # fig.savefig('plots/s6_plot.jpg', bbox_inches='tight', dpi=150)
    # fig.savefig('plots/s6_plot.png', bbox_inches='tight')

    savefigure(fig, 's6_plot')
    plt.close()





def make_crosstab(data, x, y, xlabel, ylabel):

    responses = 81
    norm = 100 / responses

    xt = pd.crosstab(data[y], data[x]) * norm
    map = np.asanyarray(xt)

    colors = [(1, 1, 1), gr]
    cmap_name = 'greens'
    cmap = LinearSegmentedColormap.from_list(cmap_name, colors, N=100)

    with plt.rc_context({'xtick.major.bottom': True, 'axes.spines.top':True}):
        fig, ax = plt.subplots(figsize=(4,4))
                        
        ax.imshow(map, cmap=cmap)

        ax.set_xlabel(xlabel, fontsize=12, fontweight='bold')
        ax.set_ylabel(ylabel, fontsize=12, fontweight='bold')
        
        ax.xaxis.set_ticks(range(map.shape[0]), labels=list(xt.columns), rotation=0, ha="center", rotation_mode="anchor")
        ax.xaxis.set_label_position('top')
        ax.tick_params(top=True, labeltop=True, bottom=False, labelbottom=False)
        ax.set_yticks(range(map.shape[1]), labels=list(xt.index))

        for i in range(map.shape[0]):
            for j in range(map.shape[1]):
                text = ax.text(j, i, f"{map[i, j]:.0f}%",
                            ha="center", va="center", color="k", fontsize=12)
    
    # fig.savefig(f"plots/xt_{y}_{x}.pdf", bbox_inches='tight')
    # fig.savefig(f"plots/xt_{y}_{x}.pdf", bbox_inches='tight', dpi=150)
    # fig.savefig(f"plots/xt_{y}_{x}.pdf", bbox_inches='tight')

    savefigure(fig, f"xt_{y}_{x}")
    plt.close()



# def make_crosstab_qms_standards(df):
#     responses = 81
#     norm = 100 / responses

#     xt = pd.crosstab(df['HasQMS'], df['HasStandards']) * norm
#     map = np.asanyarray(xt)


#     colors = [(1, 1, 1), gr]
#     cmap_name = 'greens'
#     cmap = LinearSegmentedColormap.from_list(cmap_name, colors, N=100)

#     with plt.rc_context({'xtick.major.bottom': True, 'axes.spines.top':True}):
#         fig, ax = plt.subplots(figsize=(4,4))
                        
#         ax.imshow(map, cmap=cmap)

#         ax.set_xlabel("Has Standard", fontsize=12, fontweight='bold')
#         ax.set_ylabel("Has QMS", fontsize=12, fontweight='bold')
        
#         ax.xaxis.set_ticks(range(map.shape[0]), labels=list(xt.columns), rotation=0, ha="center", rotation_mode="anchor")
#         ax.xaxis.set_label_position('top')
#         ax.tick_params(top=True, labeltop=True, bottom=False, labelbottom=False)
#         ax.set_yticks(range(map.shape[1]), labels=list(xt.index))

#         for i in range(map.shape[0]):
#             for j in range(map.shape[1]):
#                 text = ax.text(j, i, f"{map[i, j]:.0f}%",
#                             ha="center", va="center", color="k", fontsize=12)
    
#     fig.savefig('plots/xt_qms_standard.pdf', bbox_inches='tight')
#     fig.savefig('plots/xt_qms_standard.jpg', bbox_inches='tight', dpi=150)
#     fig.savefig('plots/xt_qms_standard.png', bbox_inches='tight')