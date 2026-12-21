# -*- coding: utf-8 -*-
"""Scholarly, nuanced OT & Septuagint (LXX) chronology dataset (Gemini edition).

Designed to feed Study Notes lane Y (Chronology & Calendar) across ABT, ABT-TC,
ABT-LXX, and ABT-P without claiming false precision where scholars disagree.

Original reference file (left untouched): bible_events_OT_and_LXX.py

Schema per entry:
    year            : Primary scholarly date or range string (display-ready).
    year_sort       : Integer sort key (negative BCE; None for primeval/unanchored).
    era             : Broad historical period label.
    scope           : 'OT', 'LXX', or 'Both' (for filtering ABT vs. ABT-LXX notes).
    event           : Clean, descriptive event title (no raw verse stubs).
    reference       : Verified Scripture & ancient-source citations.
    alt_dates       : Mainstream alternative date(s) or empty string.
    anchor_evidence : External archaeological/astronomical/textual anchor or method.
    confidence      : 'High' | 'Medium' | 'Low' | 'Debated'
    analysis        : How the date is deduced, consensus vs. disagreement, and
                      MT vs. LXX chronological differences where relevant.
"""

bible_events = [
    # =========================================================================
    # ERA 1 — PRIMEVAL & PATRIARCHS
    # =========================================================================
    {
        'year': 'Primeval (undated)',
        'year_sort': -3000,
        'era': 'Primeval Narrative',
        'scope': 'Both',
        'event': 'Creation, Flood, and Tower of Babel (genealogical eras)',
        'reference': 'Gen 1-11',
        'alt_dates': 'Traditional MT-based Ussher: 4004 BCE creation / 2348 BCE flood; LXX-based: ~5500 BCE creation',
        'anchor_evidence': 'Internal genealogies only (no external historical anchor)',
        'confidence': 'Debated',
        'analysis': (
            'Genesis 1–11 contains no external historical synchronisms. Furthermore, the MT, LXX, and Samaritan Pentateuch '
            'differ sharply on patriarchal begetting ages in Gen 5 and 11 (e.g., LXX adds ~100 years to several patriarchs, '
            'producing a much longer pre-Abrahamic timeline, and adds Cainan at Gen 11:12-13, echoed in Luke 3:36). '
            'Most modern biblical historians treat these numbers as symbolic or literary rather than raw calendar dates.'
        ),
    },
    {
        'year': 'c. 2166 BCE',
        'year_sort': -2166,
        'era': 'Patriarchs',
        'scope': 'Both',
        'event': 'Birth of Abram (traditional early-Exodus calculation)',
        'reference': 'Gen 11:26; 12:4; 21:5',
        'alt_dates': 'c. 1950–1850 BCE (middle-chronology / late-Exodus view)',
        'anchor_evidence': 'Back-calculated from 1 Kgs 6:1 (480 yrs) + Exod 12:40 (430 yrs) + patriarchal ages',
        'confidence': 'Debated',
        'analysis': (
            'Derived strictly by counting backward from the traditional 1446 BCE Exodus (1446 + 430 sojourn = 1876 Jacob to Egypt; '
            '+ 290 years of patriarchal ages = 2166 BCE). If the Exodus is placed in the 13th century BCE or if the 430 years '
            'cover Canaan and Egypt combined (as in LXX Exod 12:40 and Gal 3:17), Abram’s birth shifts ~200–250 years later. '
            'Most critical scholars place the patriarchal stories in a broad Middle Bronze Age cultural horizon (c. 2000–1550 BCE).'
        ),
    },
    {
        'year': 'c. 2091 BCE',
        'year_sort': -2091,
        'era': 'Patriarchs',
        'scope': 'Both',
        'event': 'Abram leaves Haran for Canaan (age 75)',
        'reference': 'Gen 12:4',
        'alt_dates': 'c. 1875–1775 BCE (shorter sojourn / late-Exodus model)',
        'anchor_evidence': 'Internal biblical calculation (2166 − 75)',
        'confidence': 'Debated',
        'analysis': (
            'Dependent entirely on the Exodus anchor and the interpretation of Exod 12:40. Under the shorter-sojourn reading '
            'attested in LXX Exod 12:40 (“in the land of Egypt and in the land of Canaan”) and Paul (Gal 3:17), the 430 years '
            'begin with God’s promise to Abraham rather than Jacob’s descent into Egypt, compressing patriarchal dates by 215 years.'
        ),
    },
    {
        'year': 'c. 2080 BCE',
        'year_sort': -2080,
        'era': 'Patriarchs',
        'scope': 'Both',
        'event': 'Birth of Ishmael (Abram age 86)',
        'reference': 'Gen 16:16',
        'alt_dates': 'Relative: 11 years after Abram enters Canaan',
        'anchor_evidence': 'Internal biblical calculation (Gen 16:3, 16)',
        'confidence': 'Debated',
        'analysis': 'Relative timing within Genesis is exact (10 years after arrival in Canaan, Hagar given to Abram; Ishmael born a year later). Absolute BCE date inherits the uncertainty of Abram’s birth.'
    },
    {
        'year': 'c. 2067 BCE',
        'year_sort': -2067,
        'era': 'Patriarchs',
        'scope': 'Both',
        'event': 'Covenant of circumcision; Abram renamed Abraham',
        'reference': 'Gen 17:1, 5, 24-25',
        'alt_dates': 'Relative: 1 year before Isaac’s birth',
        'anchor_evidence': 'Internal biblical calculation (Abraham age 99, Ishmael age 13)',
        'confidence': 'Debated',
        'analysis': 'Anchored relative to Isaac’s birth the following year (Gen 17:21; 21:5). Absolute BCE date shifts with the chosen Exodus/sojourn model.'
    },
    {
        'year': 'c. 2066 BCE',
        'year_sort': -2066,
        'era': 'Patriarchs',
        'scope': 'Both',
        'event': 'Birth of Isaac (Abraham age 100, Sarah age 90)',
        'reference': 'Gen 21:5; 17:17',
        'alt_dates': 'c. 1850–1750 BCE (shorter sojourn / late-Exodus model)',
        'anchor_evidence': 'Internal biblical calculation',
        'confidence': 'Debated',
        'analysis': 'Key pivot in the patriarchal chain: Isaac is 60 when Jacob and Esau are born (Gen 25:26) and dies at 180 (Gen 35:28).'
    },
    {
        'year': 'c. 2029 BCE',
        'year_sort': -2029,
        'era': 'Patriarchs',
        'scope': 'Both',
        'event': 'Death of Sarah at Hebron (age 127)',
        'reference': 'Gen 23:1-2',
        'alt_dates': 'Relative: Isaac age 37',
        'anchor_evidence': 'Internal biblical calculation',
        'confidence': 'Debated',
        'analysis': 'Sarah is the only matriarch whose age at death is recorded (127). Isaac marries Rebekah three years later (age 40, Gen 25:20).'
    },
    {
        'year': 'c. 2006 BCE',
        'year_sort': -2006,
        'era': 'Patriarchs',
        'scope': 'Both',
        'event': 'Birth of Jacob and Esau (Isaac age 60)',
        'reference': 'Gen 25:26',
        'alt_dates': 'c. 1790–1690 BCE (late-Exodus / shorter-sojourn models)',
        'anchor_evidence': 'Internal biblical calculation',
        'confidence': 'Debated',
        'analysis': 'Follows 20 years of Rebekah’s barrenness after marriage at Isaac’s age 40 (Gen 25:20, 26).'
    },
    {
        'year': 'c. 1991 BCE',
        'year_sort': -1991,
        'era': 'Patriarchs',
        'scope': 'Both',
        'event': 'Death of Abraham (age 175)',
        'reference': 'Gen 25:7',
        'alt_dates': 'Relative: Jacob and Esau age 15',
        'anchor_evidence': 'Internal biblical calculation',
        'confidence': 'Debated',
        'analysis': 'Although narrated before Jacob’s birth in Gen 25, the arithmetic shows Abraham lived 15 years after the twins were born.'
    },
    {
        'year': 'c. 1930–1910 BCE',
        'year_sort': -1930,
        'era': 'Patriarchs',
        'scope': 'Both',
        'event': 'Jacob’s 20 years in Paddan-aram; marriages and births of 11 sons and Dinah',
        'reference': 'Gen 29:15-31:41',
        'alt_dates': 'Relative: 7 years for Leah/Rachel, 7 for family, 6 for flocks',
        'anchor_evidence': 'Internal biblical calculation (Gen 31:38, 41; Joseph age 30 in Gen 41:46)',
        'confidence': 'Low',
        'analysis': (
            'The biblical text fixes the 20-year duration explicitly (Gen 31:38, 41), with Leah and Rachel’s children born '
            'mainly during years 8–14 (c. 1922–1915 BCE). However, assigning exact single-year births to each son (as in older '
            'tables) is only an illustrative reconstruction; several births clearly overlap across mothers (Leah, Bilhah, Zilpah, Rachel).'
        ),
    },
    {
        'year': 'c. 1916 BCE',
        'year_sort': -1916,
        'era': 'Patriarchs',
        'scope': 'Both',
        'event': 'Birth of Joseph',
        'reference': 'Gen 30:22-24; 37:2; 41:46',
        'alt_dates': 'Relative: Jacob age 90–91',
        'anchor_evidence': 'Internal biblical calculation (130 − 39 = 91 at Jacob’s descent)',
        'confidence': 'Debated',
        'analysis': 'Joseph is 17 when sold (Gen 37:2), 30 when elevated before Pharaoh (Gen 41:46), and ~39 when Jacob enters Egypt (after 7 years of plenty + 2 years of famine, Gen 45:6).'
    },
    {
        'year': 'c. 1899–1886 BCE',
        'year_sort': -1899,
        'era': 'Patriarchs',
        'scope': 'Both',
        'event': 'Joseph sold into Egypt, serves Potiphar, imprisoned, and elevated to vizier',
        'reference': 'Gen 37:2, 36; 39:20; 41:1, 46',
        'alt_dates': 'Middle Kingdom or Hyksos Second Intermediate Period (c. 1730–1550 BCE)',
        'anchor_evidence': 'Internal biblical calculation; cultural analogies to Semitic officials in Egypt',
        'confidence': 'Debated',
        'analysis': (
            'Relative duration is 13 years (age 17 to 30). Scholars who favor a historical core for Joseph’s elevation often '
            'compare the Semitic-ruled Hyksos period (Dynasty 15, c. 1650–1550 BCE), though the early-Exodus model places it '
            'during Egypt’s Twelfth Dynasty (Senwosret II/III).'
        ),
    },
    {
        'year': 'c. 1885–1872 BCE',
        'year_sort': -1885,
        'era': 'Patriarchs',
        'scope': 'Both',
        'event': 'Seven years of plenty followed by seven years of famine in Egypt',
        'reference': 'Gen 41:47-57',
        'alt_dates': 'Relative: begins immediately after Joseph’s elevation (age 30)',
        'anchor_evidence': 'Internal biblical calculation',
        'confidence': 'Debated',
        'analysis': 'Jacob’s family migrates to Goshen during the second year of famine (Gen 45:6).'
    },
    {
        'year': 'c. 1876 BCE',
        'year_sort': -1876,
        'era': 'Patriarchs',
        'scope': 'Both',
        'event': 'Jacob and family relocate to Egypt (Jacob age 130)',
        'reference': 'Gen 46:1-7; 47:9, 28; Exod 12:40-41',
        'alt_dates': 'c. 1660 BCE (if 215-yr shorter sojourn from 1446 BCE); c. 1690–1475 BCE (late Exodus)',
        'anchor_evidence': 'Internal biblical calculation (Exod 12:40 MT vs. LXX)',
        'confidence': 'Debated',
        'analysis': (
            'Crucial MT vs. LXX fork: MT Exod 12:40 states Israel dwelt in Egypt 430 years (1876 − 430 = 1446 BCE), whereas '
            'LXX Exod 12:40 (and Samaritan Pentateuch, echoed by Paul in Gal 3:17) reads “in the land of Egypt and in the land '
            'of Canaan” for 430 years—halving the actual stay in Egypt to ~215 years.'
        ),
    },
    {
        'year': 'c. 1859 BCE',
        'year_sort': -1859,
        'era': 'Patriarchs',
        'scope': 'Both',
        'event': 'Death of Jacob in Egypt (age 147)',
        'reference': 'Gen 47:28; 49:33',
        'alt_dates': 'Relative: 17 years after entering Egypt',
        'anchor_evidence': 'Internal biblical calculation',
        'confidence': 'Debated',
        'analysis': 'Relatively anchored at 17 years after the descent into Egypt.'
    },
    {
        'year': 'c. 1806 BCE',
        'year_sort': -1806,
        'era': 'Patriarchs',
        'scope': 'Both',
        'event': 'Death of Joseph in Egypt (age 110)',
        'reference': 'Gen 50:22, 26',
        'alt_dates': 'Relative: 71 years after Jacob’s arrival in Egypt',
        'anchor_evidence': 'Internal biblical calculation; 110 years is the ideal Egyptian lifespan',
        'confidence': 'Debated',
        'analysis': 'Note the Egyptian literary resonance: 110 years was celebrated in Egyptian wisdom texts as the ideal blessed lifespan.'
    },

    # =========================================================================
    # ERA 2 — EXODUS, WILDERNESS & CONQUEST
    # =========================================================================
    {
        'year': 'c. 1529–1526 BCE',
        'year_sort': -1529,
        'era': 'Exodus & Conquest',
        'scope': 'Both',
        'event': 'Births of Aaron and Moses (early-Exodus model)',
        'reference': 'Exod 7:7; Num 33:39; Deut 34:7',
        'alt_dates': 'c. 1345–1340 BCE (late-Exodus model)',
        'anchor_evidence': 'Internal biblical calculation (Moses age 80 at Exodus, 120 at death)',
        'confidence': 'Debated',
        'analysis': 'Moses is 80 and Aaron 83 when confronting Pharaoh (Exod 7:7). Absolute dates depend directly on whether the Exodus is placed in the 15th or 13th century BCE.'
    },
    {
        'year': 'c. 1446 BCE',
        'year_sort': -1446,
        'era': 'Exodus & Conquest',
        'scope': 'Both',
        'event': 'Exodus from Egypt',
        'reference': 'Exod 12:40-41; 1 Kgs 6:1',
        'alt_dates': 'c. 1270–1250 BCE (late-Exodus / Ramesside view); LXX 1 Kgs 6:1 gives 440 yrs → c. 1406 BCE',
        'anchor_evidence': '1 Kgs 6:1 (MT 480 yrs / LXX 440 yrs before Temple); Exod 1:11 (“Rameses”)',
        'confidence': 'Debated',
        'analysis': (
            'One of the biggest chronological debates in OT scholarship. (1) Early-Exodus (1446 BCE): reads MT 1 Kgs 6:1 literally '
            '(966 + 480 = 1446 BCE), placing the Exodus under Amenhotep II (18th Dynasty). (2) LXX-variant: Rahlfs LXX 1 Kgs 6:1 reads '
            '440 years instead of 480 (966 + 440 = 1406 BCE). (3) Late-Exodus (c. 1260s BCE): takes the store-city “Rameses” '
            '(Pi-Ramesses, Exod 1:11) seriously, treats 480 as symbolic (12 × 40 generations), and aligns with the archaeological '
            'horizon of early Iron I Israelite settlement and the Merneptah Stele.'
        ),
    },
    {
        'year': 'c. 1445 BCE',
        'year_sort': -1445,
        'era': 'Exodus & Conquest',
        'scope': 'Both',
        'event': 'Tabernacle erected at Sinai',
        'reference': 'Exod 40:2, 17',
        'alt_dates': 'c. 1260 BCE (late-Exodus model)',
        'anchor_evidence': 'Internal biblical calculation (1st day, 1st month, 2nd year after Exodus)',
        'confidence': 'Debated',
        'analysis': 'In ABT vs. ABT-LXX, note the major structural reordering of Exod 35-40 (MT vs. LXX tabernacle construction sequence).'
    },
    {
        'year': 'c. 1407–1406 BCE',
        'year_sort': -1407,
        'era': 'Exodus & Conquest',
        'scope': 'Both',
        'event': 'Deaths of Miriam, Aaron, and Moses; Israel crosses the Jordan into Canaan',
        'reference': 'Num 20:1, 28; Deut 34:5-7; Josh 4:19',
        'alt_dates': 'c. 1230–1215 BCE (late-Exodus model)',
        'anchor_evidence': 'Internal biblical calculation (40 years after Exodus, 10th of Nisan)',
        'confidence': 'Debated',
        'analysis': 'The 40-year wilderness period links the Exodus directly to the crossing of the Jordan on the 10th day of the first month (Nisan), mirroring the Passover preparation day.'
    },
    {
        'year': 'c. 1400 BCE',
        'year_sort': -1400,
        'era': 'Exodus & Conquest',
        'scope': 'Both',
        'event': 'Caleb receives Hebron after the main campaign (age 85)',
        'reference': 'Josh 14:7-10',
        'alt_dates': 'c. 1215–1205 BCE (late-Exodus model)',
        'anchor_evidence': 'Internal biblical calculation (45 years after Kadesh-barnea)',
        'confidence': 'Debated',
        'analysis': 'Implies ~6–7 years from the Jordan crossing to the allotment of Caleb’s inheritance.'
    },
    # =========================================================================
    # ERA 3 — JUDGES
    # =========================================================================
    {
        'year': 'c. 1375–1050 BCE',
        'year_sort': -1332,
        'era': 'Judges',
        'scope': 'Both',
        'event': 'Era of the Judges (Othniel, Ehud, Deborah, Gideon, Jephthah, Samson)',
        'reference': 'Judg 3-16',
        'alt_dates': 'c. 1200–1050 BCE (Iron Age I / late-Exodus model)',
        'anchor_evidence': 'Internal biblical figures (total >400 yrs if stacked end-to-end, implying overlap)',
        'confidence': 'Low',
        'analysis': (
            'Adding all oppression and rest periods in Judges sequentially exceeds 400 years—more than even the 480-year span '
            'in 1 Kgs 6:1 allows once wilderness, conquest, Eli, Samuel, Saul, and David are included. Mainstream scholars '
            '(including conservative chronologists) conclude that many regional judgeships overlapped concurrently across different tribes. '
            'Assigning exact single-year death dates to Othniel, Ehud, Tola, Jair, Ibzan, Elon, and Abdon (as in older tables) '
            'is speculative and not supported by external anchors.'
        ),
    },
    {
        'year': 'c. 1208 BCE',
        'year_sort': -1208,
        'era': 'Judges',
        'scope': 'Both',
        'event': 'Merneptah Stele — earliest extrabiblical mention of “Israel” in Canaan',
        'reference': 'External anchor (context: Judges era)',
        'alt_dates': 'c. 1209–1207 BCE',
        'anchor_evidence': 'Egyptian victory stele of Pharaoh Merneptah, Year 5 (Cairo Museum CG 34025)',
        'confidence': 'High',
        'analysis': (
            'Crucial archaeological anchor absent from older Bible timelines: uses the determinative for a *people group* rather '
            'than a fortified city-state (“Israel is laid waste, its seed is not”), proving an identifiable entity called Israel '
            'already inhabited the Canaanite highlands by c. 1208 BCE.'
        ),
    },
    {
        'year': 'c. 1100–1060 BCE',
        'year_sort': -1099,
        'era': 'Judges',
        'scope': 'Both',
        'event': 'Eli’s high priesthood at Shiloh; Philistine capture of the Ark',
        'reference': '1 Sam 4:15-18; 6:1',
        'alt_dates': '',
        'anchor_evidence': 'Internal biblical calculation (40 years in MT; 20 years in LXX 1 Sam 4:18)',
        'confidence': 'Low',
        'analysis': (
            'Important MT vs. LXX textual difference: MT 1 Sam 4:18 states Eli judged Israel **40 years**, while Rahlfs LXX '
            'reads **20 years**. Destruction layers at Shiloh also align broadly with the mid-11th century BCE.'
        ),
    },

    # =========================================================================
    # ERA 4 — UNITED MONARCHY
    # =========================================================================
    {
        'year': 'c. 1050–1010 BCE',
        'year_sort': -1050,
        'era': 'United Monarchy',
        'scope': 'Both',
        'event': 'Reign of Saul (first king of Israel)',
        'reference': '1 Sam 10-31; Acts 13:21',
        'alt_dates': 'c. 1020–1000 BCE (shorter Saul reign, emending 1 Sam 13:1)',
        'anchor_evidence': 'Acts 13:21 (40 years); Josephus Ant. 6.378; broken number in MT 1 Sam 13:1',
        'confidence': 'Medium',
        'analysis': (
            'The famous textual crux in MT 1 Sam 13:1 literally reads “Saul was [blank] year old ... and reigned two years” '
            '(and the entire verse is absent in major LXX witnesses). Acts 13:21 preserves the 40-year tradition, while many '
            'historians favor a shorter reign (~20–22 years) to fit Ish-bosheth’s age and David’s career comfortably.'
        ),
    },
    {
        'year': 'c. 1040 BCE',
        'year_sort': -1040,
        'era': 'United Monarchy',
        'scope': 'Both',
        'event': 'Birth of David',
        'reference': '2 Sam 5:4',
        'alt_dates': '',
        'anchor_evidence': 'Internal biblical calculation (age 30 at accession, reigned 40 years)',
        'confidence': 'Medium',
        'analysis': 'Consistent across MT and LXX: David began reigning at Hebron at age 30 (c. 1010 BCE) and died around age 70 (c. 970 BCE).'
    },
    {
        'year': 'c. 1010–1003 BCE',
        'year_sort': -1010,
        'era': 'United Monarchy',
        'scope': 'Both',
        'event': 'David reigns over Judah at Hebron (7½ years); Ish-bosheth over Israel',
        'reference': '2 Sam 2:1-11; 5:5',
        'alt_dates': 'c. 1003–996 BCE (low chronology)',
        'anchor_evidence': 'Internal biblical calculation',
        'confidence': 'Medium',
        'analysis': 'Synchronizes with David’s 16-month stay in Ziklag (1 Sam 27:7) just prior to Saul’s death.'
    },
    {
        'year': 'c. 1003 BCE',
        'year_sort': -1003,
        'era': 'United Monarchy',
        'scope': 'Both',
        'event': 'David conquers Jerusalem and becomes king over all Israel',
        'reference': '2 Sam 5:1-9; 1 Chr 11:4-9',
        'alt_dates': 'c. 1002 BCE',
        'anchor_evidence': 'Internal biblical calculation (reigns 33 years in Jerusalem)',
        'confidence': 'Medium',
        'analysis': 'Note corrected reference: older file erroneously cited “1 Sam 5” (the Ark in Philistia) instead of **2 Sam 5**.'
    },
    {
        'year': 'c. 997–994 BCE',
        'year_sort': -997,
        'era': 'United Monarchy',
        'scope': 'Both',
        'event': 'Siege of Rabbah, David and Bathsheba, and birth of Solomon',
        'reference': '2 Sam 11:1-12:24; 1 Chr 20:1',
        'alt_dates': 'c. 995–991 BCE',
        'anchor_evidence': 'Internal biblical sequence',
        'confidence': 'Low',
        'analysis': 'Note corrected errors: older file said “Siege of Ramah” and “1 Sam 11” — should be **Rabbah** (Ammonite capital) and **2 Sam 11**.'
    },
    {
        'year': 'c. 990s–970s BCE',
        'year_sort': -975,
        'era': 'United Monarchy',
        'scope': 'Both',
        'event': 'David’s palace built, Ark brought to Jerusalem, Davidic Covenant',
        'reference': '2 Sam 5:11; 6-7; 1 Chr 13-17',
        'alt_dates': '',
        'anchor_evidence': 'Internal biblical sequence',
        'confidence': 'Low',
        'analysis': 'Note: 2 Sam 6-7 are arranged thematically rather than strictly chronologically, so assigning exact single years like 975 BCE is approximate. Also fills the missing reference for David’s palace (2 Sam 5:11; 1 Chr 14:1).'
    },
    {
        'year': 'c. 974–970 BCE',
        'year_sort': -974,
        'era': 'United Monarchy',
        'scope': 'Both',
        'event': 'Rebellions of Absalom and Sheba; David’s census; Solomon enthroned',
        'reference': '2 Sam 15-20; 24; 1 Kgs 1-2',
        'alt_dates': 'Solomon co-regency c. 971/970 BCE',
        'anchor_evidence': 'Internal biblical calculation (back from 931/930 BCE division)',
        'confidence': 'Medium',
        'analysis': 'Solomon’s 40-year reign ends at 931/930 BCE (strongly anchored by Shishak’s campaign in 925 BCE and Assyrian synchronisms later).'
    },
    {
        'year': 'c. 967–966 BCE',
        'year_sort': -966,
        'era': 'United Monarchy',
        'scope': 'Both',
        'event': 'Solomon begins building the First Temple (4th regnal year, month of Ziv)',
        'reference': '1 Kgs 6:1; 2 Chr 3:2',
        'alt_dates': '967/966 BCE (accession-year reckoning)',
        'anchor_evidence': 'Back-calculated from 931/930 BCE division (Solomon year 4)',
        'confidence': 'Medium',
        'analysis': 'Major MT vs. LXX chronological note: MT 1 Kgs 6:1 counts 480 years from the Exodus; Rahlfs LXX counts **440 years**.'
    },
    {
        'year': 'c. 960–959 BCE',
        'year_sort': -960,
        'era': 'United Monarchy',
        'scope': 'Both',
        'event': 'First Temple completed (11th year, month of Bul — 7 years of work)',
        'reference': '1 Kgs 6:37-38',
        'alt_dates': '961/960 BCE',
        'anchor_evidence': 'Internal biblical calculation (7 years from year 4 to year 11)',
        'confidence': 'Medium',
        'analysis': 'Dedicated at the autumn Feast of Booths (Ethanim / Tishri, 1 Kgs 8:2), either immediately or after the palace furnishings were completed.'
    },
    {
        'year': 'c. 948–946 BCE',
        'year_sort': -948,
        'era': 'United Monarchy',
        'scope': 'Both',
        'event': 'Solomon’s palace complex completed (13 years); 20 cities ceded to Hiram of Tyre',
        'reference': '1 Kgs 7:1; 9:10-14; 2 Chr 8:1-2',
        'alt_dates': 'c. 947 BCE',
        'anchor_evidence': 'Internal biblical calculation (20 years total for Temple + palace)',
        'confidence': 'Medium',
        'analysis': '1 Kgs 9:10 notes the combined 20-year building program (7 years Temple + 13 years palace).'
    },

    # =========================================================================
    # ERA 5 — DIVIDED MONARCHY
    # =========================================================================
    {
        'year': '931/930 BCE',
        'year_sort': -931,
        'era': 'Divided Monarchy',
        'scope': 'Both',
        'event': 'Death of Solomon; kingdom splits into Israel (Jeroboam I) and Judah (Rehoboam)',
        'reference': '1 Kgs 12:1-20; 2 Chr 10',
        'alt_dates': '928 BCE (Albright/Galil slightly lower reckoning)',
        'anchor_evidence': 'Thiele regression from Battle of Qarqar (853 BCE) + Shishak (925 BCE)',
        'confidence': 'High',
        'analysis': 'One of the firmest anchor points of OT chronology. Thiele’s reconciliation of Judah’s accession-year system vs. Israel’s non-accession-year system places the schism at 931/930 BCE.'
    },
    {
        'year': 'c. 926–925 BCE',
        'year_sort': -925,
        'era': 'Divided Monarchy',
        'scope': 'Both',
        'event': 'Pharaoh Shishak (Shoshenq I) campaigns in Judah and Israel',
        'reference': '1 Kgs 14:25-26; 2 Chr 12:2-9',
        'alt_dates': '925 BCE',
        'anchor_evidence': 'Karnak Relief of Shoshenq I (22nd Dynasty) & Megiddo stele fragment',
        'confidence': 'High',
        'analysis': 'Note corrected reference: older file cited “2 Chr 2:12” (Hiram’s letter) instead of **2 Chr 12:2**. Shoshenq I’s Karnak triumphal relief independently corroborates an Egyptian invasion in Rehoboam’s 5th year.'
    },
    {
        'year': 'c. 906–905 BCE',
        'year_sort': -906,
        'era': 'Divided Monarchy',
        'scope': 'Both',
        'event': 'Birth of Jehoshaphat (king of Judah, age 35 at accession)',
        'reference': '1 Kgs 22:42; 2 Chr 20:31',
        'alt_dates': 'c. 908–905 BCE (co-regency dependent)',
        'anchor_evidence': 'Internal biblical calculation (back from c. 873/872 co-regency / 870 sole reign)',
        'confidence': 'Medium',
        'analysis': 'Resolves duplicate conflicting entries (908 vs. 906 BCE) in the older file; the slight range reflects whether age 35 is reckoned from co-regency or sole reign.'
    },
    {
        'year': 'c. 896–895 BCE',
        'year_sort': -896,
        'era': 'Divided Monarchy',
        'scope': 'Both',
        'event': 'Asa defeats Zerah; Shemaiah/Azariah reforms; Baasha fortifies Ramah',
        'reference': '2 Chr 14:9-16:10',
        'alt_dates': '895 BCE (36th year from schism in 2 Chr 16:1)',
        'anchor_evidence': 'Internal Chronicles synchronism (note: 2 Chr 16:1 counts from schism, not Asa’s sole reign)',
        'confidence': 'Medium',
        'analysis': 'Fixes typo “Shemiah’s” → **Shemaiah’s** (note: in 2 Chr 15:1 the prophet is actually Azariah son of Oded; Shemaiah prophesied under Rehoboam in 2 Chr 12:5).'
    },
    {
        'year': 'c. 885–880 BCE',
        'year_sort': -885,
        'era': 'Divided Monarchy',
        'scope': 'Both',
        'event': 'Birth of Jehoram of Judah (age 32 at accession)',
        'reference': '2 Kgs 8:17; 2 Chr 21:5, 20',
        'alt_dates': 'c. 886–880 BCE (co-regency c. 853 vs. sole reign c. 848 BCE)',
        'anchor_evidence': 'Internal biblical calculation',
        'confidence': 'Medium',
        'analysis': 'Resolves duplicate conflicting entries (886 vs. 880 BCE) in the older file. Co-regency with Jehoshaphat explains the 5-year difference.'
    },
    {
        'year': '853 BCE',
        'year_sort': -853,
        'era': 'Divided Monarchy',
        'scope': 'Both',
        'event': 'Battle of Qarqar (Ahab vs. Shalmaneser III) & Battle of Ramoth-gilead (death of Ahab)',
        'reference': '1 Kgs 22:1-40; 2 Chr 18-19',
        'alt_dates': '',
        'anchor_evidence': 'Kurkh Monolith of Shalmaneser III (Year 6, synchronized by solar eclipse of 763 BCE)',
        'confidence': 'High',
        'analysis': 'Gold-standard extrabiblical anchor of Hebrew monarchy chronology. Shalmaneser III names “Ahab the Israelite” bringing 2,000 chariots and 10,000 infantry to Qarqar in 853 BCE; Ahab dies at Ramoth-gilead later that same year.'
    },
    {
        'year': 'c. 852–850 BCE',
        'year_sort': -852,
        'era': 'Divided Monarchy',
        'scope': 'Both',
        'event': 'Elijah taken up; Elisha begins prophetic ministry',
        'reference': '2 Kgs 2:1-14',
        'alt_dates': '',
        'anchor_evidence': 'Internal sequence (during Jehoram of Israel’s early reign)',
        'confidence': 'Medium',
        'analysis': 'Note the chronological placement before Elisha’s role in the Moabite campaign (2 Kgs 3).'
    },
    {
        'year': '841 BCE',
        'year_sort': -841,
        'era': 'Divided Monarchy',
        'scope': 'Both',
        'event': 'Jehu’s coup; Jehu pays tribute to Shalmaneser III',
        'reference': '2 Kgs 9-10',
        'alt_dates': '',
        'anchor_evidence': 'Black Obelisk of Shalmaneser III (Year 18, depicting Jehu bowing)',
        'confidence': 'High',
        'analysis': 'A second rock-solid Assyrian anchor just 12 years after Qarqar (853 − 12 = 841 BCE). The Mesha Stele (c. 840 BCE) also illuminates Moab’s rebellion against Omri’s house.'
    },
    {
        'year': 'c. 835 BCE',
        'year_sort': -835,
        'era': 'Divided Monarchy',
        'scope': 'Both',
        'event': 'Joash (Jehoash) crowned king of Judah after 6 years hidden in the Temple',
        'reference': '2 Kgs 11:3-21; 2 Chr 22:12-24:1',
        'alt_dates': '',
        'anchor_evidence': 'Internal biblical calculation (7th year after Jehu’s coup, 841 − 6)',
        'confidence': 'High',
        'analysis': 'Joash’s accession at age 7 follows Athaliah’s 6-year usurpation (841–835 BCE).'
    },
    {
        'year': 'c. 796 BCE',
        'year_sort': -796,
        'era': 'Divided Monarchy',
        'scope': 'Both',
        'event': 'Joash of Judah killed; assassination of priest Zechariah son of Jehoiada',
        'reference': '2 Kgs 12:19-21; 2 Chr 24:20-22',
        'alt_dates': 'c. 797–796 BCE',
        'anchor_evidence': 'Internal biblical calculation (40-year reign)',
        'confidence': 'Medium',
        'analysis': 'Fixes corrupted reference “2 Chr 24:2022” → **2 Chr 24:20-22**.'
    },
    {
        'year': '763 BCE',
        'year_sort': -763,
        'era': 'Divided Monarchy',
        'scope': 'Both',
        'event': 'Bur-Sagale solar eclipse (Assyrian astronomical anchor for all biblical monarchy dates)',
        'reference': 'External anchor (context: Amos 8:9; Jeroboam II)',
        'alt_dates': 'June 15, 763 BCE',
        'anchor_evidence': 'Assyrian Eponym List (limmu of Bur-Sagale, Sivan)',
        'confidence': 'High',
        'analysis': 'The master astronomical linchpin fixing the entire Assyrian Eponym List—and through it Qarqar (853), Jehu (841), Samaria (722), and Sennacherib (701 BCE).'
    },
    {
        'year': 'c. 740 BCE',
        'year_sort': -740,
        'era': 'Divided Monarchy',
        'scope': 'Both',
        'event': 'Death of Uzziah (Azariah); Isaiah’s temple vision and call',
        'reference': '2 Kgs 15:7; Isa 6:1',
        'alt_dates': '740/739 BCE',
        'anchor_evidence': 'Synchronism with Tiglath-pileser III’s western campaigns (743–738 BCE)',
        'confidence': 'High',
        'analysis': 'Removed stray “/ Isaiah 6” from Hezekiah’s birth entry (c. 741 BCE) in the older file.'
    },
    {
        'year': '722/721 BCE',
        'year_sort': -722,
        'era': 'Divided Monarchy',
        'scope': 'Both',
        'event': 'Fall of Samaria and end of the Northern Kingdom of Israel',
        'reference': '2 Kgs 17:5-6; 18:9-10',
        'alt_dates': '723/722 BCE (Shalmaneser V’s siege; Sargon II claims final conquest in 720 BCE)',
        'anchor_evidence': 'Babylonian Chronicle 1 & Sargon II’s Khorsabad Annals',
        'confidence': 'High',
        'analysis': 'Shalmaneser V captured Samaria near the end of his reign (722 BCE), and Sargon II later claimed credit for its deportation/final pacification.'
    },
    {
        'year': 'c. 715 BCE',
        'year_sort': -715,
        'era': 'Divided Monarchy',
        'scope': 'Both',
        'event': 'Hezekiah becomes sole king of Judah and purifies the Temple',
        'reference': '2 Kgs 18:1-4; 2 Chr 29:3; Isa 14:28-32',
        'alt_dates': 'c. 716/715 BCE (after co-regency from c. 729 BCE)',
        'anchor_evidence': 'Internal synchronism (14th year = 701 BCE)',
        'confidence': 'High',
        'analysis': 'Counting 14 years back from Sennacherib’s 701 BCE invasion yields 715 BCE for Hezekiah’s sole reign.'
    },
    {
        'year': '701 BCE',
        'year_sort': -701,
        'era': 'Divided Monarchy',
        'scope': 'Both',
        'event': 'Sennacherib invades Judah, captures Lachish, and besieges Jerusalem; Hezekiah’s illness',
        'reference': '2 Kgs 18:13-20:11; Isa 36-38; 2 Chr 32',
        'alt_dates': '',
        'anchor_evidence': 'Taylor/Sennacherib Prism, Lachish Reliefs (Nineveh), Siloam Tunnel Inscription',
        'confidence': 'High',
        'analysis': 'One of the best-attested events in ancient Near Eastern history. Sennacherib boasts of shutting Hezekiah up “like a bird in a cage” without capturing Jerusalem.'
    },
    {
        'year': '627–622 BCE',
        'year_sort': -622,
        'era': 'Divided Monarchy',
        'scope': 'Both',
        'event': 'Call of Jeremiah (627/626); Book of the Law discovered in the Temple under Josiah (622 BCE)',
        'reference': '2 Kgs 22:3-23:25; 2 Chr 34-35; Jer 1:2',
        'alt_dates': '624–622 BCE',
        'anchor_evidence': 'Internal calculation from Josiah’s 18th year (reigned 640–609 BCE)',
        'confidence': 'High',
        'analysis': 'Josiah’s death at Megiddo (609 BCE) fixes his 31-year reign firmly at 640–609 BCE; his 18th year is 622 BCE (Passover celebrated the following spring, 621 BCE).'
    },
    {
        'year': '612 BCE',
        'year_sort': -612,
        'era': 'Divided Monarchy',
        'scope': 'Both',
        'event': 'Fall of Nineveh (capital of Assyria) to Babylonians and Medes',
        'reference': 'Nah 1-3; Zeph 2:13-15',
        'alt_dates': '',
        'anchor_evidence': 'Babylonian Chronicle BM 21901 (month of Ab, 612 BCE)',
        'confidence': 'High',
        'analysis': 'Major geopolitical turning point behind Nahum and Zephaniah, ending Assyria’s hegemony over Judah.'
    },
    {
        'year': '609 BCE',
        'year_sort': -609,
        'era': 'Divided Monarchy',
        'scope': 'Both',
        'event': 'Death of Josiah at Megiddo; Jeremiah’s Temple Sermon',
        'reference': '2 Kgs 23:29-30; 2 Chr 35:20-24; Jer 26',
        'alt_dates': '',
        'anchor_evidence': 'Babylonian Chronicle BM 21901 (Necho II marching to aid Assyria at Harran)',
        'confidence': 'High',
        'analysis': 'Fixes the accession of Jehoahaz (3 months) and Jehoiakim (609–598 BCE).'
    },
    {
        'year': '605 BCE',
        'year_sort': -605,
        'era': 'Exile',
        'scope': 'Both',
        'event': 'Battle of Carchemish; Nebuchadnezzar’s first incursion and deportation (Daniel taken)',
        'reference': '2 Kgs 24:1; Jer 25:1; 46:2; Dan 1:1-3',
        'alt_dates': '',
        'anchor_evidence': 'Babylonian Chronicle BM 21946 (May–June 605 BCE)',
        'confidence': 'High',
        'analysis': 'Note the classic reckoning difference: Jer 25:1 calls 605 BCE Nebuchadnezzar’s 1st year (Babylonian non-accession/accession-adjusted), while Dan 1:1 uses Judah’s accession/Tishri calendar (Jehoiakim’s 3rd year vs. Jer 46:2’s 4th year).'
    },
    {
        'year': '597 BCE',
        'year_sort': -597,
        'era': 'Exile',
        'scope': 'Both',
        'event': 'Second Babylonian siege; Jehoiachin and Ezekiel deported (16 March 597 BCE)',
        'reference': '2 Kgs 24:10-17; 2 Chr 36:10; Ezek 1:2; Jer 24',
        'alt_dates': '598/597 BCE',
        'anchor_evidence': 'Babylonian Chronicle BM 21946 (2nd Adar, Year 7 of Nebuchadnezzar = 15/16 March 597 BCE)',
        'confidence': 'High',
        'analysis': 'The single most precisely dated event in the entire Hebrew Bible — exact to the day.'
    },
    {
        'year': '593–591 BCE',
        'year_sort': -593,
        'era': 'Exile',
        'scope': 'Both',
        'event': 'Ezekiel’s call vision and early judgment oracles in Babylon',
        'reference': 'Ezek 1:1-2; 8:1; 20:1',
        'alt_dates': '',
        'anchor_evidence': 'Dated explicitly to years 5, 6, and 7 of Jehoiachin’s captivity',
        'confidence': 'High',
        'analysis': 'Replaces raw verse stubs (“Ezek 1 —5; Ezek 6 --7”) with descriptive titles.'
    },
    {
        'year': '589–587/586 BCE',
        'year_sort': -587,
        'era': 'Exile',
        'scope': 'Both',
        'event': 'Final siege, destruction of Jerusalem and First Temple; main Exile begins',
        'reference': '2 Kgs 25:1-12; Jer 39:1-9; 52:4-16',
        'alt_dates': '586 BCE (Thiele, Bright, non-accession reckoning) vs. 587 BCE (Finegan, Rodger Young, accession reckoning)',
        'anchor_evidence': 'Synchronism with Zedekiah’s 11th year & Nebuchadnezzar’s 18th/19th year',
        'confidence': 'High',
        'analysis': 'Both 587 BCE and 586 BCE remain mainstream in top scholarship depending on whether Judah used a Nisan-to-Nisan or Tishri-to-Tishri regnal year for Zedekiah.'
    },
    {
        'year': '573 BCE',
        'year_sort': -573,
        'era': 'Exile',
        'scope': 'Both',
        'event': 'Ezekiel’s vision of the restored Temple and land',
        'reference': 'Ezek 40:1 (ch. 40-48)',
        'alt_dates': '574/573 BCE',
        'anchor_evidence': 'Dated explicitly: 25th year of exile, 14th year after city fell (April 28, 573 BCE)',
        'confidence': 'High',
        'analysis': 'Note exact double-dating in Ezek 40:1 anchors both the 597 deportation and 587/586 destruction simultaneously.'
    },
    {
        'year': '561 BCE',
        'year_sort': -561,
        'era': 'Exile',
        'scope': 'Both',
        'event': 'Jehoiachin released from prison by Amel-Marduk (Evil-Merodach)',
        'reference': '2 Kgs 25:27-30; Jer 52:31-34',
        'alt_dates': '562/561 BCE (27th Adar = c. 2 April 561 BCE)',
        'anchor_evidence': 'Babylonian ration tablets naming “Ya’u-kīnu, king of Judah”',
        'confidence': 'High',
        'analysis': 'Ration tablets excavated near the Ishtar Gate independently verify Jehoiachin’s royal maintenance in Babylon.'
    },
    {
        'year': '539 BCE',
        'year_sort': -539,
        'era': 'Exile',
        'scope': 'Both',
        'event': 'Fall of Babylon to Cyrus the Great (Belshazzar’s feast)',
        'reference': 'Dan 5:30-31',
        'alt_dates': '12 October 539 BCE (16 Tishri)',
        'anchor_evidence': 'Nabonidus Chronicle & Cyrus Cylinder',
        'confidence': 'High',
        'analysis': 'Marks the transition from Neo-Babylonian to Achaemenid Persian rule.'
    },

    # =========================================================================
    # ERA 6 — PERSIAN PERIOD
    # =========================================================================
    {
        'year': '538 BCE',
        'year_sort': -538,
        'era': 'Persian Period',
        'scope': 'Both',
        'event': 'Decree of Cyrus permitting Judeans to return and rebuild the Temple',
        'reference': '2 Chr 36:22-23; Ezra 1:1-4; 6:3-5',
        'alt_dates': '',
        'anchor_evidence': 'Cyrus Cylinder (general Persian policy of repatriating exiled cults)',
        'confidence': 'High',
        'analysis': 'Cyrus’s first full regnal year after the fall of Babylon (539 BCE).'
    },
    {
        'year': '520–515 BCE',
        'year_sort': -520,
        'era': 'Persian Period',
        'scope': 'Both',
        'event': 'Ministries of Haggai & Zechariah; Second Temple rebuilt and dedicated (12 March 515 BCE)',
        'reference': 'Ezra 4:24-6:15; Hag 1-2; Zech 1-8',
        'alt_dates': '',
        'anchor_evidence': 'Darius I regnal years 2 (520 BCE) through 6, 3rd Adar (515 BCE)',
        'confidence': 'High',
        'analysis': 'Exceptionally tight Persian-era dating; Darius I’s 2nd year fixes every oracle in Haggai and Zech 1-8 to the exact day.'
    },
    {
        'year': '483–473 BCE',
        'year_sort': -483,
        'era': 'Persian Period',
        'scope': 'Both',
        'event': 'Events of Esther under Xerxes I (Ahasuerus); first Purim',
        'reference': 'Esth 1:3-5; 2:12, 16; 3:7; 9:17',
        'alt_dates': '',
        'anchor_evidence': 'Xerxes I regnal years 3 (483), 7 (479/478), and 12 (474/473 BCE)',
        'confidence': 'Medium',
        'analysis': 'Fixes corrupted reference in older file: Xerxes’ 180-day banquet is **Esth 1:3-4** (NOT Esth 3:1, which introduces Haman). Note: ABT-LXX Esther also contains the six Greek Additions (A–F).'
    },
    {
        'year': '458 BCE',
        'year_sort': -458,
        'era': 'Persian Period',
        'scope': 'Both',
        'event': 'Ezra arrives in Jerusalem (7th year of Artaxerxes I)',
        'reference': 'Ezra 7:7-9',
        'alt_dates': '398 BCE (if Artaxerxes II, minor-minority view today); 428 BCE (emending year 7 → 37)',
        'anchor_evidence': 'Artaxerxes I (465–424 BCE) Year 7',
        'confidence': 'Medium',
        'analysis': 'Most scholars favor 458 BCE (Artaxerxes I), though a notable minority dates Ezra to 398 BCE (Artaxerxes II) to place Nehemiah’s wall-building before Ezra’s reforms.'
    },
    {
        'year': '445–433 BCE',
        'year_sort': -445,
        'era': 'Persian Period',
        'scope': 'Both',
        'event': 'Nehemiah rebuilds Jerusalem’s walls (52 days) and serves first term as governor',
        'reference': 'Neh 1:1; 2:1; 5:14; 6:15; 13:6',
        'alt_dates': 'Second visit c. 432–425 BCE',
        'anchor_evidence': 'Artaxerxes I Year 20 (445) to Year 32 (433 BCE); Elephantine Papyri (407 BCE) mention Sanballat’s sons',
        'confidence': 'High',
        'analysis': 'The Elephantine Papyri independently confirm Sanballat was governor of Samaria during the late 5th century BCE.'
    },

    # =========================================================================
    # ERA 7 — SECOND TEMPLE, HELLENISTIC & LXX ORIGINS (CLOSING THE 254-YR GAP)
    # =========================================================================
    {
        'year': '332 BCE',
        'year_sort': -332,
        'era': 'Second Temple & Hellenistic',
        'scope': 'LXX',
        'event': 'Alexander the Great conquers the Levant and Egypt; Hellenistic era begins',
        'reference': '1 Macc 1:1-7; Josephus Ant. 11.304-347',
        'alt_dates': '',
        'anchor_evidence': 'Classical Greek histories (Arrian, Plutarch) & Babylonian astronomical diaries',
        'confidence': 'High',
        'analysis': 'Critical bridge between the Persian OT era and the Greek Septuagint world. Alexander’s founding of Alexandria (331 BCE) created the Greek-speaking Jewish Diaspora where the LXX was born.'
    },
    {
        'year': '312/311 BCE',
        'year_sort': -312,
        'era': 'Second Temple & Hellenistic',
        'scope': 'LXX',
        'event': 'Epoch of the Seleucid Era (the dating system used in 1–2 Maccabees)',
        'reference': '1 Macc 1:10 (SE 137 = 175 BCE); 2 Macc 1:7, 9',
        'alt_dates': 'Autumn 312 BCE (Syrian/Macedonian) vs. Spring 311 BCE (Babylonian)',
        'anchor_evidence': 'Cuneiform & epigraphic Seleucid calendars',
        'confidence': 'High',
        'analysis': 'Essential key for reading ABT-LXX 1–2 Maccabees: note that **1 Maccabees** uses the **autumn 312 BCE** epoch for political events and **spring 311 BCE** for cultic events, which explains occasional 1-year discrepancies against 2 Maccabees.'
    },
    {
        'year': 'c. 280–250 BCE',
        'year_sort': -275,
        'era': 'Second Temple & Hellenistic',
        'scope': 'LXX',
        'event': 'Translation of the Pentateuch (Torah) into Greek — birth of the Septuagint (LXX)',
        'reference': 'Letter of Aristeas; Josephus Ant. 12.11-118; Prologue to Sirach',
        'alt_dates': 'c. 285–246 BCE (reign of Ptolemy II Philadelphus)',
        'anchor_evidence': 'Letter of Aristeas (2nd c. BCE) & early Greek papyri (P.Ryl. 458, 2nd c. BCE)',
        'confidence': 'Medium',
        'analysis': 'While the miraculous legend of 72 identical translations is literary, scholars broadly agree the **Torah** was translated into Koine Greek in Alexandria under Ptolemy II Philadelphus (c. 280–250 BCE). Prophets and Writings followed gradually over the next 150 years.'
    },
    {
        'year': 'c. 200–198 BCE',
        'year_sort': -198,
        'era': 'Second Temple & Hellenistic',
        'scope': 'LXX',
        'event': 'Antiochus III takes Judea from Ptolemaic Egypt (Battle of Panium)',
        'reference': 'Dan 11:15-16 (allusion); Josephus Ant. 12.129-153',
        'alt_dates': '',
        'anchor_evidence': 'Polybius, Histories; Hefzibah inscription',
        'confidence': 'High',
        'analysis': 'Transfers Judea from Ptolemaic to Seleucid control, setting the stage for the Maccabean crisis a generation later.'
    },
    {
        'year': 'c. 190–180 BCE',
        'year_sort': -185,
        'era': 'Second Temple & Hellenistic',
        'scope': 'LXX',
        'event': 'Hebrew composition of Sirach (Ben Sira / Ecclesiasticus)',
        'reference': 'Sir 50:1-24 (High Priest Simon II); Prologue to Sirach',
        'alt_dates': 'Greek translation by Ben Sira’s grandson: c. 132–116 BCE',
        'anchor_evidence': 'Sirach Prologue (“38th year of King Euergetes” = Ptolemy VIII, 132 BCE)',
        'confidence': 'High',
        'analysis': 'Crucial witness to the emerging threefold canon (“the Law, the Prophets, and the others”) already existing in Greek translation by the late 2nd century BCE.'
    },

    # =========================================================================
    # ERA 8 — HASMONEAN & ROMAN / HERODIAN PERIOD
    # =========================================================================
    {
        'year': '175 BCE',
        'year_sort': -175,
        'era': 'Hasmonean',
        'scope': 'LXX',
        'event': 'Antiochus IV Epiphanes becomes Seleucid king',
        'reference': '1 Macc 1:10 (SE 137)',
        'alt_dates': '',
        'anchor_evidence': 'Seleucid coinage & Babylonian King List',
        'confidence': 'High',
        'analysis': 'Firmly dated by the Seleucid Era (137 SE = 175 BCE).'
    },
    {
        'year': '169–167 BCE',
        'year_sort': -167,
        'era': 'Hasmonean',
        'scope': 'LXX',
        'event': 'Antiochus IV plunders Temple (169) and desecrates altar (15 Kislev 167 BCE)',
        'reference': '1 Macc 1:20-24, 54-59; 2 Macc 5-6; Dan 11:31',
        'alt_dates': '6 December 167 BCE (15 Kislev, SE 145)',
        'anchor_evidence': '1 Maccabees Seleucid Era dates (SE 143, SE 145)',
        'confidence': 'High',
        'analysis': 'Directly sparked the Maccabean revolt led by Mattathias and his sons.'
    },
    {
        'year': '164 BCE',
        'year_sort': -164,
        'era': 'Hasmonean',
        'scope': 'LXX',
        'event': 'Rededication of the Jerusalem Temple (25 Kislev — first Hanukkah)',
        'reference': '1 Macc 4:52-59; 2 Macc 10:1-8; John 10:22',
        'alt_dates': 'c. 14 December 164 BCE (SE 148)',
        'anchor_evidence': '1 Macc 4:52 (25 Kislev, SE 148)',
        'confidence': 'High',
        'analysis': 'Exactly three years after the desecration (167 → 164 BCE). Standardizes spelling “1 Macc” (fixing “1 Mac” in older file).'
    },
    {
        'year': '161–152 BCE',
        'year_sort': -161,
        'era': 'Hasmonean',
        'scope': 'LXX',
        'event': 'Demetrius I, Alcimus, and Jonathan appointed High Priest (Tishri 152 BCE)',
        'reference': '1 Macc 9:1-54; 10:21; 2 Macc 14:1-4',
        'alt_dates': '',
        'anchor_evidence': 'Seleucid Era dates (SE 151–160)',
        'confidence': 'High',
        'analysis': 'Jonathan’s appointment as High Priest marks the start of Hasmonean high-priestly rule in Jerusalem.'
    },
    {
        'year': '142–134 BCE',
        'year_sort': -142,
        'era': 'Hasmonean',
        'scope': 'LXX',
        'event': 'Judea wins tax freedom (142), takes the Akra citadel (141), Simon assassinated (134 BCE)',
        'reference': '1 Macc 13:41, 51; 14:27; 16:11-17',
        'alt_dates': 'Shebat 134 BCE (SE 177)',
        'anchor_evidence': '1 Maccabees exact month/year dates (23 Iyyar 141; 18 Elul 140; Shebat 134 BCE)',
        'confidence': 'High',
        'analysis': 'Note corrected spelling “assassinated” (older file: “assasinated”).'
    },
    {
        'year': '124 BCE',
        'year_sort': -124,
        'era': 'Hasmonean',
        'scope': 'LXX',
        'event': 'Second prefatory letter from Jews in Jerusalem to Egypt in 2 Maccabees',
        'reference': '2 Macc 1:9 (SE 188)',
        'alt_dates': '',
        'anchor_evidence': 'Seleucid Era date (SE 188)',
        'confidence': 'High',
        'analysis': 'Helps date the final editing/epitome of 2 Maccabees to the late 2nd century BCE.'
    },
    {
        'year': '63 BCE',
        'year_sort': -63,
        'era': 'Roman / Herodian',
        'scope': 'LXX',
        'event': 'Pompey the Great captures Jerusalem; Roman control of Judea begins',
        'reference': 'Pss. Sol. 2, 8; Josephus Ant. 14.54-79',
        'alt_dates': 'Autumn 63 BCE',
        'anchor_evidence': 'Josephus (Roman consular dating) & Psalms of Solomon 2, 8, 17',
        'confidence': 'High',
        'analysis': 'Directly explains the historical backdrop of **Psalms of Solomon** (Book 90 in ABT-LXX).'
    },
    {
        'year': '44 BCE',
        'year_sort': -44,
        'era': 'Roman / Herodian',
        'scope': 'Both',
        'event': 'Assassination of Julius Caesar (15 March 44 BCE)',
        'reference': 'Context: Josephus Ant. 14.219',
        'alt_dates': '',
        'anchor_evidence': 'Roman consular records',
        'confidence': 'High',
        'analysis': 'Triggers the Roman civil wars directly shaping Herod’s rise.'
    },
    {
        'year': '40 BCE',
        'year_sort': -40,
        'era': 'Roman / Herodian',
        'scope': 'Both',
        'event': 'Herod the Great appointed “King of the Jews” by the Roman Senate',
        'reference': 'Josephus Ant. 14.389; War 1.284-285',
        'alt_dates': '39 BCE (older reckoning)',
        'anchor_evidence': 'Roman consular dating (Cn. Domitius Calvinus & C. Asinius Pollio)',
        'confidence': 'High',
        'analysis': 'Corrects older file’s 39 BCE to standard consensus **40 BCE**.'
    },
    {
        'year': '37 BCE',
        'year_sort': -37,
        'era': 'Roman / Herodian',
        'scope': 'Both',
        'event': 'Herod captures Jerusalem and begins effective reign',
        'reference': 'Josephus Ant. 14.487-488; War 1.343-357',
        'alt_dates': '36 BCE (older reckoning)',
        'anchor_evidence': 'Roman consular dating (M. Vipsanius Agrippa & L. Caninius Gallus)',
        'confidence': 'High',
        'analysis': 'Corrects older file’s 36 BCE to standard consensus **37 BCE** (33 years before Herod’s death in 4 BCE).'
    },
    {
        'year': '31 BCE',
        'year_sort': -31,
        'era': 'Roman / Herodian',
        'scope': 'Both',
        'event': 'Battle of Actium (2 September 31 BCE); Octavian (Augustus) consolidates empire',
        'reference': 'Josephus Ant. 15.121',
        'alt_dates': '',
        'anchor_evidence': 'Roman historical & astronomical records (also earthquake in Judea)',
        'confidence': 'High',
        'analysis': 'Fixes the transition to the Augustan Roman Empire (NT backdrop).'
    },
    {
        'year': '20/19 BCE',
        'year_sort': -20,
        'era': 'Roman / Herodian',
        'scope': 'Both',
        'event': 'Herod begins rebuilding the Jerusalem Temple (18th year from 37 BCE)',
        'reference': 'Josephus Ant. 15.380; John 2:20',
        'alt_dates': '',
        'anchor_evidence': 'Josephus (also matches John 2:20 “46 years” → c. 27/28 CE)',
        'confidence': 'High',
        'analysis': 'Fixes typo “Ceasar” → **Caesar**. Provides the classic external link to the start of Jesus’ ministry in John 2:20.'
    },
    {
        'year': '10 BCE',
        'year_sort': -10,
        'era': 'Roman / Herodian',
        'scope': 'Both',
        'event': 'Herod completes Caesarea Maritima (Sebaste harbor)',
        'reference': 'Josephus Ant. 16.136; War 1.415',
        'alt_dates': 'c. 10/9 BCE',
        'anchor_evidence': 'Josephus & Caesarea Maritima excavations',
        'confidence': 'High',
        'analysis': 'Fixes typo “Ceasarea” → **Caesarea**. Becomes the Roman governor’s seat throughout Acts.'
    },
    {
        'year': '4 BCE',
        'year_sort': -4,
        'era': 'Roman / Herodian',
        'scope': 'Both',
        'event': 'Death of Herod the Great (bridge to New Testament chronology)',
        'reference': 'Matt 2:1, 19; Josephus Ant. 17.167, 191',
        'alt_dates': 'March/April 4 BCE (after lunar eclipse of 13 March 4 BCE); minority view 1 BCE',
        'anchor_evidence': 'Lunar eclipse reported by Josephus (Ant. 17.167) before Passover',
        'confidence': 'High',
        'analysis': 'Key anchor bridging OT/LXX history directly into the Gospel nativity chronology (implying Jesus was born c. 6–4 BCE under the majority view).'
    },
]


if __name__ == '__main__':
    print(f'Loaded {len(bible_events)} scholarly OT & LXX events '
          f'(OT={sum(e["scope"]=="OT" for e in bible_events)}, '
          f'LXX={sum(e["scope"]=="LXX" for e in bible_events)}, '
          f'Both={sum(e["scope"]=="Both" for e in bible_events)})')
