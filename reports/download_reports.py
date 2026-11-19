"""Download the major report PDFs listed in README.md into this folder.
Usage:  python download_reports.py
"""
import os, urllib.request
REPORTS = [
    [
        "NITI_Aayog_Scenarios_Towards_Viksit_Bharat_and_Net_Zero_Critical_Mineral_Assessment_Demand.pdf",
        "https://niti.gov.in/sites/default/files/2026-02/Scenarios-Towards-Viksit-Bharat-and-Net-Zero-Critical-Mineral-Assessment-Demand-and-Supply.pdf"
    ],
    [
        "NITI_Aayog_Scenarios_Towards_Viksit_Bharat_and_Net_Zero_Financing_Needs_Vol_9.pdf",
        "https://niti.gov.in/sites/default/files/2026-02/Scenarios-Towards-Viksit-Bharat-and-Net-Zero-Financing-Needs-Vol9_0.pdf"
    ],
    [
        "NITI_Aayog_Scenarios_Towards_Viksit_Bharat_and_Net_Zero_An_Overview_Vol_1.pdf",
        "https://niti.gov.in/sites/default/files/2026-02/Scenarios-Towards-Viksit-Bharat-and-Net-Zero-%20An-Overview-Vol1.pdf"
    ],
    [
        "NITI_Aayog_Banking_on_Electric_Vehicles_in_India.pdf",
        "https://niti.gov.in/sites/default/files/2023-02/Banking-on-EV_web_2.0a.pdf"
    ],
    [
        "Central_Electricity_Authority_National_Electricity_Plan_Vol_I_Generation_2022_32.pdf",
        "https://cea.nic.in/wp-content/uploads/document_upload/2023/06/NEP_2022_32_FINAL_GAZETTE.pdf"
    ],
    [
        "UNCTAD_Critical_Minerals_Critical_Decisions_Industrial_Policy_for_the_Energy_Transition.pdf",
        "https://unctad.org/system/files/official-document/gds2025d5_en.pdf"
    ],
    [
        "UNCTAD_Changing_battery_chemistries_and_implications_for_critical_minerals_supply_chains.pdf",
        "https://unctad.org/system/files/official-document/ditccom2025d1_en.pdf"
    ],
    [
        "SEI_UNCTAD_Spent_batteries_a_global_strategy_for_navigating_the_emerging_e_mobility_divide.pdf",
        "https://www.sei.org/wp-content/uploads/2026/06/spent-batteries-sei2026-024.pdf"
    ],
    [
        "USGS_Mineral_Commodity_Summaries_2026_Lithium.pdf",
        "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-lithium.pdf"
    ],
    [
        "USGS_Mineral_Commodity_Summaries_2026_Graphite.pdf",
        "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-graphite.pdf"
    ],
    [
        "USGS_Mineral_Commodity_Summaries_2026_Cobalt.pdf",
        "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-cobalt.pdf"
    ],
    [
        "IEEFA_JMK_Research_EnergyWatts_India_energy_storage_Sep_2026.pdf",
        "https://ieefa.org/sites/default/files/2026-09/ESSjmk-0926.pdf"
    ],
    [
        "Gujarat_Fluorochemicals_Investor_presentation_battery_chemicals.pdf",
        "https://nsearchives.nseindia.com/corporate/FLUOROCHEM_26052026164956_GFCL_Investor_Presentation_26May2026.pdf"
    ],
    [
        "ORF_Battery_EV_manufacturing_report.pdf",
        "https://www.orfonline.org/public/uploads/posts/pdf/20260707100049.pdf"
    ],
    [
        "NREL_Battery_storage_cost_report.pdf",
        "https://docs.nrel.gov/docs/fy25osti/93281.pdf"
    ]
]
here = os.path.dirname(os.path.abspath(__file__))
for name, url in REPORTS:
    path = os.path.join(here, name)
    if os.path.exists(path):
        print("already have", name); continue
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
        print("saved", name)
    except Exception as e:
        print("FAILED", name, "-", e)
