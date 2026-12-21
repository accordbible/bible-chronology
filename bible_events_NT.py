# -*- coding: utf-8 -*-
"""Scholarly, nuanced New Testament & early-church chronology dataset (Gemini edition).

Preserves the project's preferred Pauline chronology (South-Galatian model:
Bird, Witherington, Steinmann; cf. `Paul Chronology.docx.md`) while integrating
verified Roman/Jewish external anchors and scholarly alternatives (`alt_dates`,
`confidence`, `analysis`) so notes never claim false precision.

Source files left untouched:
  - `Paul Chronology.docx.md` (preferred Pauline framework; typos corrected here)
  - `bible_events_NT.py` (mined for non-Pauline event hints only)

Schema matches `bible_events_OT_and_LXX_Gemini.py`:
    year            : Primary scholarly date or range string (display-ready, BCE/CE).
    year_sort       : Integer sort key (negative BCE, positive CE).
    era             : Broad historical period label.
    scope           : 'NT' (consistent with OT/LXX dataset's 'OT'/'LXX'/'Both').
    event           : Clean, descriptive event title.
    reference       : Verified Scripture & ancient-source citations (ASCII `-` ranges).
    alt_dates       : Mainstream alternative date(s) or empty string.
    anchor_evidence : External archaeological/astronomical/epigraphic/literary anchor.
    confidence      : 'High' | 'Medium' | 'Low' | 'Debated'
    analysis        : How the date is deduced, consensus vs. disagreement, and
                      key interpretive stakes.
"""

bible_events = [
    # =========================================================================
    # ERA 1 — BIRTH & YOUTH OF JESUS AND PAUL
    # =========================================================================
    {
        'year': 'c. 6-4 BCE',
        'year_sort': -6,
        'era': 'Gospels & Herodian Context',
        'scope': 'NT',
        'event': 'Births of John the Baptist and Jesus of Nazareth',
        'reference': 'Matt 2:1-16; Luke 1:26-36; 2:1-7; Josephus Ant. 17.167, 191',
        'alt_dates': '3-2 BCE (minority view dating Herod’s death to 1 BCE)',
        'anchor_evidence': 'Synchronized before the death of Herod the Great (4 BCE; Matt 2:1, 19)',
        'confidence': 'Medium',
        'analysis': (
            'Most historians date Herod the Great’s death to spring 4 BCE, placing Jesus’s birth '
            'shortly beforehand (c. 6-4 BCE). A minority argument uses a different lunar-eclipse '
            'identification in Josephus to move Herod’s death to 1 BCE and Jesus’s birth to 3-2 BCE.'
        ),
    },
    {
        'year': 'c. 6-4 BCE',
        'year_sort': -5,
        'era': 'Gospels & Herodian Context',
        'scope': 'NT',
        'event': 'Visit of the Magi to Bethlehem and flight to Egypt',
        'reference': 'Matt 2:1-16',
        'alt_dates': 'c. 3-2 BCE (under 1 BCE Herod-death view)',
        'anchor_evidence': 'Must precede Herod the Great’s death in spring 4 BCE (Matt 2:19)',
        'confidence': 'Medium',
        'analysis': 'Matthew places the Magi up to ~2 years after Jesus’s birth (Matt 2:16), before Herod’s death (4 BCE). Astronomical proposals (Jupiter-Saturn conjunction 7 BCE, comet, nova) remain debated.'
    },
    {
        'year': '4 BCE',
        'year_sort': -4,
        'era': 'Gospels & Herodian Context',
        'scope': 'NT',
        'event': 'Death of Herod the Great; kingdom divided among Archelaus, Antipas, and Philip',
        'reference': 'Matt 2:19-22; Josephus Ant. 17.167, 191, 317-320',
        'alt_dates': '1 BCE (minority view)',
        'anchor_evidence': 'Josephus (lunar eclipse before Passover) + regnal years of Herod’s sons',
        'confidence': 'High',
        'analysis': (
            'Bridges OT/LXX and NT chronology. Herod’s sons Archelaus (Judea/Samaria), Antipas '
            '(Galilee/Perea), and Philip (Iturea/Trachonitis) all reckon their reigns from 4 BCE.'
        ),
    },
    {
        'year': 'c. 5 CE',
        'year_sort': 5,
        'era': 'Paul’s Early Life',
        'scope': 'NT',
        'event': 'Birth of Saul (Paul) in Tarsus of Cilicia',
        'reference': 'Acts 22:3; Phil 3:5',
        'alt_dates': 'c. 1-10 CE',
        'anchor_evidence': 'Phlm 9 (“old man” c. 54-62 CE) + Acts 7:58 (“young man” c. 31-33 CE)',
        'confidence': 'Low',
        'analysis': (
            'No exact birth year is given in the NT. Placing Saul’s birth c. 5 CE makes him roughly '
            'a decade younger than Jesus, a “young man” (νεανίας, roughly 24-40) at Stephen’s '
            'stoning, and an “old man” (πρεσβύτης, ~50+) when writing Philemon.'
        ),
    },
    {
        'year': '6 CE',
        'year_sort': 6,
        'era': 'Gospels & Herodian Context',
        'scope': 'NT',
        'event': 'Deposition of Archelaus; Quirinius’s Roman census in Judea; revolt of Judas the Galilean',
        'reference': 'Luke 2:2; Acts 5:37; Josephus Ant. 17.342-344; 18.1-10',
        'alt_dates': 'Luke 2:2 debated (proposed earlier registration c. 6-4 BCE)',
        'anchor_evidence': 'Josephus + Roman provincial administration of Judea (6 CE)',
        'confidence': 'High',
        'analysis': (
            'The Roman census under Publius Sulpicius Quirinius in 6 CE is securely dated by Josephus '
            '(and sparked Judas the Galilean’s revolt mentioned in Acts 5:37). Reconciling Luke 2:2 '
            'with Herod’s death (4 BCE) remains a classic historical question: proposals include an '
            'earlier client-kingdom registration, translating prote as “before Quirinius,” or a Lukan overlap.'
        ),
    },
    {
        'year': 'c. 7-8 CE',
        'year_sort': 7,
        'era': 'Gospels & Herodian Context',
        'scope': 'NT',
        'event': 'Jesus in the Jerusalem Temple at age twelve',
        'reference': 'Luke 2:41-52',
        'alt_dates': 'c. 6-10 CE (dependent on Jesus’s exact birth year)',
        'anchor_evidence': 'Internal biblical reference (12 years after birth c. 6-4 BCE)',
        'confidence': 'Medium',
        'analysis': 'Relative timing (age 12, Passover pilgrimage) is explicit; absolute year shifts with Jesus’s birth.'
    },
    {
        'year': 'c. 10-20 CE',
        'year_sort': 10,
        'era': 'Paul’s Early Life',
        'scope': 'NT',
        'event': 'Saul moves to Jerusalem and studies Pharisaic law under Gamaliel I',
        'reference': 'Acts 22:3; Gal 1:14',
        'alt_dates': 'c. 15-25 CE',
        'anchor_evidence': 'Gamaliel I active in Jerusalem Sanhedrin c. 20-50 CE (Acts 5:34)',
        'confidence': 'Low',
        'analysis': (
            'Following the preferred Pauline timeline: boyhood relocation c. 10 CE and Rabbinic/Pharisaic '
            'training under Gamaliel c. 15-20 CE. Scholars note Acts 22:3 (“brought up in this city”) '
            'can describe either early childhood relocation or adolescent schooling in Jerusalem.'
        ),
    },
    {
        'year': '14 CE',
        'year_sort': 14,
        'era': 'Roman Imperial Anchor',
        'scope': 'NT',
        'event': 'Death of Augustus (19 Aug); Tiberius named Roman Emperor (17 Sep)',
        'reference': 'Luke 3:1; Tacitus Ann. 1.5-11; Suetonius Aug. 100',
        'alt_dates': 'No disagreement',
        'anchor_evidence': 'Roman imperial annals, coinage, and inscriptions',
        'confidence': 'High',
        'analysis': 'Crucial anchor for dating John the Baptist’s ministry (“the fifteenth year of Tiberius,” Luke 3:1).'
    },
    {
        'year': '26-36 CE',
        'year_sort': 26,
        'era': 'Gospels & Herodian Context',
        'scope': 'NT',
        'event': 'Pontius Pilate serves as Prefect of Judea',
        'reference': 'Luke 3:1; Matt 27:2; Mark 15:1; John 18:29; Josephus Ant. 18.35, 89',
        'alt_dates': 'No disagreement',
        'anchor_evidence': 'Caesarea Maritima “Pilate Stone” inscription + Josephus',
        'confidence': 'High',
        'analysis': (
            'External epigraphic and literary records firmly bracket Jesus’s public ministry and '
            'crucifixion within Pilate’s ten-year prefecture (26-36 CE).'
        ),
    },

    # =========================================================================
    # ERA 2 — MINISTRY, DEATH, AND RESURRECTION OF JESUS
    # =========================================================================
    {
        'year': 'c. 27-29 CE',
        'year_sort': 27,
        'era': 'Ministry of Jesus',
        'scope': 'NT',
        'event': 'John the Baptist begins preaching; baptism of Jesus',
        'reference': 'Luke 3:1-3, 21-23; Matt 3:1-17; Mark 1:1-11',
        'alt_dates': '26-27 CE (if counting Tiberius’s co-regency from 12 CE) vs. 28-29 CE (from 14 CE)',
        'anchor_evidence': '“15th year of Tiberius” (Luke 3:1) + “46 years” building Temple (John 2:20)',
        'confidence': 'High',
        'analysis': (
            'Counting Tiberius’s 15th year from Augustus’s death (14 CE) gives autumn 28-autumn 29 CE '
            '(or 27/28 CE by non-accession reckoning). John 2:20 (“46 years” from 20/19 BCE) likewise '
            'points directly to Passover 27 or 28 CE.'
        ),
    },
    {
        'year': 'c. 27-28 CE',
        'year_sort': 28,
        'era': 'Ministry of Jesus',
        'scope': 'NT',
        'event': 'First Passover of Jesus’s public ministry (cleansing of the Temple)',
        'reference': 'John 2:13, 20, 23',
        'alt_dates': 'Spring 30 CE (under 33 CE crucifixion model)',
        'anchor_evidence': '“46 years” since Herod began rebuilding the Temple (20/19 BCE + 46 = 27/28 CE)',
        'confidence': 'Medium',
        'analysis': 'One of the strongest internal chronological bridges between Josephus (Temple start 20/19 BCE) and the Gospel of John.'
    },
    {
        'year': 'c. 29 CE',
        'year_sort': 29,
        'era': 'Ministry of Jesus',
        'scope': 'NT',
        'event': 'Passover of the feeding of the five thousand (Bread of Life discourse)',
        'reference': 'John 6:4',
        'alt_dates': 'Spring 32 CE (under 33 CE crucifixion model)',
        'anchor_evidence': 'Internal sequence between John 2:13 and final Passover (30 CE)',
        'confidence': 'Low',
        'analysis': 'Marks roughly the midpoint-to-late phase of Jesus’s Galilean ministry.'
    },
    {
        'year': 'c. 29 CE',
        'year_sort': 29,
        'era': 'Ministry of Jesus',
        'scope': 'NT',
        'event': 'Festival of Dedication (Hanukkah) in Jerusalem (winter, 25 Kislev)',
        'reference': 'John 10:22',
        'alt_dates': 'December 32 CE (under 33 CE crucifixion model)',
        'anchor_evidence': '25 Kislev (late November/December), commemorating 1 Macc 4:52-59 (164 BCE)',
        'confidence': 'Medium',
        'analysis': 'Directly echoes Septuagint/1 Maccabees calendar history (fixes the wrong ref `John 10:32` carried in `bible_events_NT.py`).'
    },
    {
        'year': '30 CE',
        'year_sort': 30,
        'era': 'Ministry of Jesus',
        'scope': 'NT',
        'event': 'Crucifixion and resurrection of Jesus (14/15 Nisan, Friday 7 April 30 CE)',
        'reference': 'Matt 26-28; Mark 14-16; Luke 22-24; John 18-20',
        'alt_dates': 'Friday 3 April 33 CE (other major scholarly date)',
        'anchor_evidence': 'Astronomical lunar visibility for 14 Nisan falling on a Friday within 26-36 CE',
        'confidence': 'Medium',
        'analysis': (
            'Only two years during Pilate’s rule place 14 Nisan on a Friday: 7 April 30 CE and '
            '3 April 33 CE. **30 CE is primary here** because it fits the preferred Pauline timeline '
            'cleanly (conversion 34 CE + 14 years = 48 CE famine visit). The 33 CE option moves early '
            'Acts events forward by ~3 years and shortens the interval before Paul’s conversion.'
        ),
    },
    {
        'year': '30 CE',
        'year_sort': 30,
        'era': 'Early Church in Jerusalem',
        'scope': 'NT',
        'event': 'Ascension of Jesus, replacement of Judas by Matthias, and Pentecost',
        'reference': 'Acts 1:6-2:41',
        'alt_dates': 'May 33 CE (under 33 CE crucifixion model)',
        'anchor_evidence': '50 days after Passover (Shavuot / Pentecost)',
        'confidence': 'Medium',
        'analysis': 'Relative interval from the crucifixion is exact (40 days to ascension; 50 days to Pentecost).'
    },

    # =========================================================================
    # ERA 3 — EARLY CHURCH & PAUL’S CONVERSION (PREFERRED CHRONOLOGY)
    # =========================================================================
    {
        'year': 'c. 30-32 CE',
        'year_sort': 31,
        'era': 'Early Church in Jerusalem',
        'scope': 'NT',
        'event': 'Early Jerusalem church growth, Ananias and Sapphira, and apostolic arrests',
        'reference': 'Acts 3:1-5:42',
        'alt_dates': 'c. 33-35 CE (under 33 CE crucifixion model)',
        'anchor_evidence': 'Sequence between Pentecost (30 CE) and Stephen’s martyrdom',
        'confidence': 'Low',
        'analysis': 'No exact internal year markers exist; kept as an honest range rather than claiming false single-year precision.'
    },
    {
        'year': 'c. 32-33 CE',
        'year_sort': 32,
        'era': 'Early Church in Jerusalem',
        'scope': 'NT',
        'event': 'Appointment of the Seven, martyrdom of Stephen, and Philip’s mission; Saul the persecutor',
        'reference': 'Acts 6:1-8:40; Gal 1:13-14',
        'alt_dates': 'c. 35-36 CE (under 33 CE crucifixion model)',
        'anchor_evidence': 'Directly precedes Saul’s Damascus-road conversion (34 CE)',
        'confidence': 'Medium',
        'analysis': 'Stephen’s stoning catalyzes the scattering of Hellenistic believers beyond Judea to Samaria, Phoenicia, Cyprus, and Antioch.'
    },
    {
        'year': '34 CE',
        'year_sort': 34,
        'era': 'Paul’s Conversion & Early Years',
        'scope': 'NT',
        'event': 'Conversion and calling of Saul (Paul) on the road to Damascus',
        'reference': 'Acts 9:1-22; Gal 1:15-17; 1 Cor 15:8',
        'alt_dates': '32-33 CE (early view) or 35-36 CE (33 CE crucifixion view)',
        'anchor_evidence': 'Back-calculated from Gal 2:1 (14 yrs -> 48 CE) and Gal 1:18 (3 yrs -> 37 CE)',
        'confidence': 'Medium',
        'analysis': (
            'Key pivot of the preferred Pauline chronology (Bird/Witherington/Steinmann): counting '
            '3 inclusive/elapsed years to the first Jerusalem visit (37 CE) and 14 years to the '
            'second visit (48 CE famine relief, Gal 2:1-10).'
        ),
    },
    {
        'year': '34-37 CE',
        'year_sort': 35,
        'era': 'Paul’s Conversion & Early Years',
        'scope': 'NT',
        'event': 'Paul in Arabia (Nabatea) and return to Damascus; escape in a basket under King Aretas IV',
        'reference': 'Gal 1:17; 2 Cor 11:32-33; Acts 9:23-25',
        'alt_dates': 'c. 35-38 CE',
        'anchor_evidence': 'Nabatean King Aretas IV (ruled c. 9 BCE-40 CE; ethnarch in Damascus)',
        'confidence': 'Medium',
        'analysis': (
            'Aretas IV’s death in 40 CE sets a hard upper limit on Paul’s flight from Damascus. '
            'Note: `2 Cor 12:1-10` (heavenly vision “14 years ago”) is properly anchored to **41-42 CE**, '
            'not 34 CE (counting back from 2 Cor in 55/56 CE).'
        ),
    },
    {
        'year': '37 CE',
        'year_sort': 37,
        'era': 'Paul’s Conversion & Early Years',
        'scope': 'NT',
        'event': 'Paul’s 1st post-conversion visit to Jerusalem (15 days with Cephas and James)',
        'reference': 'Gal 1:18-20; Acts 9:26-29',
        'alt_dates': '35-39 CE',
        'anchor_evidence': 'Gal 1:18 (“after three years” from 34 CE)',
        'confidence': 'Medium',
        'analysis': 'In the same year Emperor Tiberius died (16 March 37 CE) and Caligula acceded (18 March 37 CE).'
    },
    {
        'year': '37 CE',
        'year_sort': 37,
        'era': 'Roman Imperial Anchor',
        'scope': 'NT',
        'event': 'Death of Tiberius (16 March); Caligula (Gaius) becomes Roman Emperor',
        'reference': 'Suetonius Tib. 73; Tacitus Ann. 6.50',
        'alt_dates': 'No disagreement',
        'anchor_evidence': 'Roman imperial annals',
        'confidence': 'High',
        'analysis': 'Marks the start of Caligula’s unstable four-year reign (37-41 CE), culminating in his statue crisis at Jerusalem.'
    },
    {
        'year': '37-46 CE',
        'year_sort': 38,
        'era': 'Paul’s Conversion & Early Years',
        'scope': 'NT',
        'event': 'Paul’s “silent years” in Syria and Cilicia (Tarsus); Peter’s mission to Cornelius',
        'reference': 'Gal 1:21-22; Acts 9:30-11:24',
        'alt_dates': 'c. 38-45 CE',
        'anchor_evidence': 'Interval between 1st Jerusalem visit (37 CE) and Antioch ministry (c. 47 CE)',
        'confidence': 'Low',
        'analysis': (
            'Paul spends roughly 9-10 years preaching in Cilicia and Syria while Peter ministers in '
            'Lydda, Joppa, and Caesarea Maritima (Cornelius, Acts 10) and believers preach to Greeks in Antioch.'
        ),
    },
    {
        'year': 'c. 38-44 CE',
        'year_sort': 39,
        'era': 'Early Church in Jerusalem',
        'scope': 'NT',
        'event': 'Peter’s mission in Lydda, Joppa, and Caesarea (conversion of Cornelius)',
        'reference': 'Acts 9:32-11:18',
        'alt_dates': 'c. 39-41 CE',
        'anchor_evidence': 'Between Paul’s 1st Jerusalem visit (37 CE) and Herod Agrippa I’s persecution (44 CE)',
        'confidence': 'Low',
        'analysis': 'Key theological pivot opening the gospel explicitly to uncircumcised Gentiles prior to Paul’s missionary journeys.'
    },
    {
        'year': '41 CE',
        'year_sort': 41,
        'era': 'Roman Imperial Anchor',
        'scope': 'NT',
        'event': 'Assassination of Caligula (24 January); Claudius becomes Roman Emperor',
        'reference': 'Josephus Ant. 19.1-211; Suetonius Claud. 10',
        'alt_dates': 'No disagreement',
        'anchor_evidence': 'Roman imperial annals + Josephus',
        'confidence': 'High',
        'analysis': 'Claudius ruled 41-54 CE (mentioned in Acts 11:28 and 18:2) and appointed Herod Agrippa I over all Judea.'
    },
    {
        'year': '41-42 CE',
        'year_sort': 41,
        'era': 'Paul’s Conversion & Early Years',
        'scope': 'NT',
        'event': 'Paul’s heavenly vision / “third heaven” experience',
        'reference': '2 Cor 12:1-10',
        'alt_dates': '42-43 CE (if counting inclusively from 55/56 CE)',
        'anchor_evidence': '“Fourteen years ago” counted back from 2 Corinthians (55/56 CE)',
        'confidence': 'Medium',
        'analysis': (
            'Fixes the earlier duplicate entry in `Paul Chronology.docx.md`: 55/56 CE minus 14 years '
            'places this vision squarely during Paul’s Syria/Cilicia period (41-42 CE), not in Arabia (34 CE).'
        ),
    },
    {
        'year': 'c. 42-44 CE',
        'year_sort': 43,
        'era': 'Early Church in Jerusalem',
        'scope': 'NT',
        'event': 'Martyrdom of James son of Zebedee and Peter’s imprisonment/escape (Passover)',
        'reference': 'Acts 12:1-19',
        'alt_dates': 'Spring 42, 43, or 44 CE',
        'anchor_evidence': 'Occurs under King Herod Agrippa I (reigned over Judea 41-44 CE)',
        'confidence': 'Medium',
        'analysis': 'Must fall between Agrippa I’s accession to Judea (41 CE) and his death (44 CE). Peter subsequently departs Jerusalem.'
    },
    {
        'year': '44 CE',
        'year_sort': 44,
        'era': 'Early Church in Jerusalem',
        'scope': 'NT',
        'event': 'Death of Herod Agrippa I at Caesarea Maritima',
        'reference': 'Acts 12:20-23; Josephus Ant. 19.343-352',
        'alt_dates': '43 CE (minority view)',
        'anchor_evidence': 'Josephus anchors Agrippa I’s death firmly to 44 CE (3rd year of Claudius’s grant)',
        'confidence': 'High',
        'analysis': 'One of the firmest external anchors in the first half of Acts; Josephus independently confirms the sudden illness during games in Caesarea.'
    },

    # =========================================================================
    # ERA 4 — ANTIOCH, FIRST JOURNEY, GALATIANS, & JERUSALEM COUNCIL
    # =========================================================================
    {
        'year': 'c. 47 CE',
        'year_sort': 47,
        'era': 'Paul’s Missionary Journeys',
        'scope': 'NT',
        'event': 'Barnabas brings Paul to Antioch; disciples first called “Christians”',
        'reference': 'Acts 11:25-26',
        'alt_dates': 'c. 43-46 CE',
        'anchor_evidence': 'Precedes the famine relief visit (48 CE)',
        'confidence': 'Medium',
        'analysis': 'Fixes the typo `Act 11:25-56` in `Paul Chronology.docx.md` (Acts 11 has only 30 verses).'
    },
    {
        'year': 'c. 46-48 CE',
        'year_sort': 47,
        'era': 'Paul’s Missionary Journeys',
        'scope': 'NT',
        'event': 'Prophecy of Agabus concerning the worldwide famine under Claudius',
        'reference': 'Acts 11:27-28',
        'alt_dates': 'c. 41-46 CE (localized Judean/Mediterranean grain shortages)',
        'anchor_evidence': 'Claudius ruled 41-54 CE; severe Judean famine attested c. 46-48 CE (Josephus Ant. 20.101)',
        'confidence': 'Medium',
        'analysis': 'Directly prompts the Antioch church’s famine relief offering carried by Barnabas and Saul to Jerusalem (48 CE).'
    },
    {
        'year': '48 CE',
        'year_sort': 48,
        'era': 'Paul’s Missionary Journeys',
        'scope': 'NT',
        'event': 'Paul’s 2nd visit to Jerusalem (famine relief fund) and return to Antioch with John Mark',
        'reference': 'Gal 2:1-10; Acts 11:27-30; 12:25',
        'alt_dates': '46-47 CE (variant famine date); North-Galatian view equates Gal 2:1-10 with Acts 15 (49/50 CE)',
        'anchor_evidence': 'South-Galatian model: 14 years after 34 CE conversion (Gal 2:1) + Claudian famine (c. 46-48 CE)',
        'confidence': 'Debated',
        'analysis': (
            'Preferred **South-Galatian** view (Bird, Witherington, Steinmann): equates Gal 2:1-10 '
            'with the famine visit of Acts 11:29-30. Note the mainstream **North-Galatian** alternative '
            'equates Gal 2:1-10 with the Jerusalem Council (Acts 15, 49/50 CE) and dates Galatians c. 53-55 CE.'
        ),
    },
    {
        'year': '48-49 CE',
        'year_sort': 48,
        'era': 'Paul’s Missionary Journeys',
        'scope': 'NT',
        'event': '1st Missionary Journey (Cyprus, Pisidian Antioch, Iconium, Lystra, Derbe) & return to Antioch',
        'reference': 'Acts 13:1-14:28; Gal 4:13-15',
        'alt_dates': '45-48 CE (earlier dating model)',
        'anchor_evidence': 'Between famine visit (48 CE) and Jerusalem Council (49/50 CE)',
        'confidence': 'Medium',
        'analysis': 'In the South-Galatian model, the churches founded here are the recipients of Paul’s letter to the Galatians.'
    },
    {
        'year': '49 CE',
        'year_sort': 49,
        'era': 'Roman Imperial Anchor',
        'scope': 'NT',
        'event': 'Claudius expels Jews from Rome (Aquila and Priscilla relocate to Corinth)',
        'reference': 'Acts 18:2; Suetonius Claud. 25.4; Orosius Hist. 7.6.15-16',
        'alt_dates': '41 CE (minority reading of Dio Cassius 60.6.6)',
        'anchor_evidence': 'Orosius (5th c.) explicitly dates Claudius’s edict to his 9th regnal year = 49 CE',
        'confidence': 'High',
        'analysis': (
            'One of the twin pillars (with Gallio 51 CE) anchoring Paul’s Corinthian ministry. '
            'Suetonius notes disturbances “at the instigation of Chrestus” (likely disputes over Christ).'
        ),
    },
    {
        'year': '49 CE',
        'year_sort': 49,
        'era': 'Paul’s Letters & Council',
        'scope': 'NT',
        'event': 'Antioch incident with Peter; Judaizers enter Galatia; Letter to the Galatians written from Antioch',
        'reference': 'Gal 1:6-9; 2:11-14; 3:1; Acts 15:1-2',
        'alt_dates': 'c. 53-55 CE (North-Galatian / post-Council model)',
        'anchor_evidence': 'South-Galatian model: written just before the Jerusalem Council resolves the exact controversy',
        'confidence': 'Debated',
        'analysis': (
            'Under the preferred South-Galatian chronology, **Galatians is Paul’s earliest surviving letter** '
            '(49 CE), explaining why Paul never cites the Jerusalem Council decree (Acts 15) in his argument.'
        ),
    },
    {
        'year': '49/50 CE',
        'year_sort': 50,
        'era': 'Paul’s Letters & Council',
        'scope': 'NT',
        'event': 'Jerusalem Council (Paul’s 3rd visit to Jerusalem) and reading of the decree in Antioch',
        'reference': 'Acts 15:2-35',
        'alt_dates': '48-49 CE',
        'anchor_evidence': 'Between 1st journey (48-49 CE) and 2nd journey / Corinth arrival (50 CE)',
        'confidence': 'Medium',
        'analysis': 'Establishes that Gentile believers need not be circumcised to enter God’s covenant family.'
    },

    # =========================================================================
    # ERA 5 — SECOND & THIRD MISSIONARY JOURNEYS
    # =========================================================================
    {
        'year': '50-52 CE',
        'year_sort': 50,
        'era': 'Paul’s Missionary Journeys',
        'scope': 'NT',
        'event': '2nd Missionary Journey (Silas, Timothy, Luke): Galatia, Troas, Philippi, Thessalonica, Berea, Athens, Corinth',
        'reference': 'Acts 15:36-18:22; 1 Thess 2:2, 17-3:1; Phil 4:15-16; 2 Cor 1:19',
        'alt_dates': '49-51 CE (earlier model)',
        'anchor_evidence': 'Synchronized to Claudius’s edict (49 CE) and Gallio’s proconsulship (51/52 CE)',
        'confidence': 'High',
        'analysis': (
            'Paul spends 18 months in Corinth (Acts 18:11), leaving via Cenchreae, stopping briefly '
            'in Ephesus with Priscilla and Aquila (where Apollos later meets them: **Acts 18:24-28**, '
            'fixing the typo `Act 18:17`), Caesarea Maritima, and Antioch. Fixes typo `Galactic` -> `Galatia`.'
        ),
    },
    {
        'year': '51 CE',
        'year_sort': 51,
        'era': 'Roman Imperial Anchor',
        'scope': 'NT',
        'event': 'Paul before Gallio, proconsul of Achaia, in Corinth',
        'reference': 'Acts 18:12-18',
        'alt_dates': 'Summer 51 to Spring 52 CE',
        'anchor_evidence': 'Delphi Gallio Inscription (Claudius’s 26th imperial acclamation, early 52 CE)',
        'confidence': 'High',
        'analysis': (
            'The **single strongest external anchor of ALL Pauline chronology**. Gallio served a '
            'one-year proconsulship from July 51 to June 52 CE, pinning Paul’s 18-month stay in Corinth '
            'firmly to c. 50-52 CE.'
        ),
    },
    {
        'year': '50-51 CE',
        'year_sort': 51,
        'era': 'Paul’s Letters & Council',
        'scope': 'NT',
        'event': '1 & 2 Thessalonians written from Corinth',
        'reference': '1 Thess 1:1; 3:1-6; 2 Thess 1:1; Acts 18:5',
        'alt_dates': '50-52 CE',
        'anchor_evidence': 'Silas (Silvanus) and Timothy present with Paul in Corinth (Acts 18:5)',
        'confidence': 'High',
        'analysis': 'Among the earliest surviving Christian writings (just after Galatians in the South-Galatian model).'
    },
    {
        'year': '53-57 CE',
        'year_sort': 53,
        'era': 'Paul’s Missionary Journeys',
        'scope': 'NT',
        'event': '3rd Missionary Journey: Galatia/Phrygia and 2-3 years in Ephesus (riot in the theater)',
        'reference': 'Acts 18:23-21:17; 1 Cor 16:1, 12',
        'alt_dates': '52-55 CE',
        'anchor_evidence': 'Follows 2nd journey return (52 CE); ends with arrest in Jerusalem (57 CE)',
        'confidence': 'High',
        'analysis': (
            'Fixes the factual error in `Paul Chronology.docx.md`: during the Ephesus riot '
            '(Acts 19:21-41), the mob dragged **Gaius and Aristarchus** into the theater — disciples '
            'and Asiarchs **prevented Paul** from entering (Acts 19:29-31).'
        ),
    },
    {
        'year': 'c. 53-55 CE',
        'year_sort': 54,
        'era': 'Paul’s Letters & Council',
        'scope': 'NT',
        'event': 'Possible Ephesian imprisonment: Philemon, Colossians, Ephesians, and Philippians written',
        'reference': '2 Cor 1:8; 1 Cor 15:32; Phlm 1, 9; Col 4:7-10; Eph 6:20; Phil 1:13',
        'alt_dates': 'Traditional majority: 60-62 CE (First Roman house arrest, Acts 28); minority: 57-59 CE (Caesarea)',
        'anchor_evidence': 'Preferred framework (Bird/Witherington) notes repeated Asia Minor afflictions & travel proximity to Colossae',
        'confidence': 'Debated',
        'analysis': (
            'Preserves the user’s preferred **Ephesian imprisonment** setting for the Prison Epistles, '
            'while clearly flagging the traditional **Roman (60-62 CE)** majority view and **Caesarean '
            '(57-59 CE)** option. Many scholars who keep `Col`/`Eph`/`Phlm` in Rome still place `Phil` in Ephesus.'
        ),
    },
    {
        'year': '54 CE',
        'year_sort': 54,
        'era': 'Roman Imperial Anchor',
        'scope': 'NT',
        'event': 'Death of Claudius (13 October); Nero becomes Roman Emperor',
        'reference': 'Tacitus Ann. 12.66-69; Suetonius Nero 8',
        'alt_dates': 'No disagreement',
        'anchor_evidence': 'Roman imperial annals',
        'confidence': 'High',
        'analysis': 'Nero ruled 54-68 CE; Paul later appealed to him as “Caesar” (Acts 25:11).'
    },
    {
        'year': '54-55 CE',
        'year_sort': 55,
        'era': 'Paul’s Letters & Council',
        'scope': 'NT',
        'event': '1 Corinthians written from Ephesus; painful visit and tearful letter to Corinth',
        'reference': '1 Cor 1:11; 4:17; 7:1; 16:8, 10-17; 2 Cor 2:4, 12-13; 13:2; Acts 19:22',
        'alt_dates': 'Spring 53-55 CE',
        'anchor_evidence': '1 Cor 16:8 (“I will stay in Ephesus until Pentecost”)',
        'confidence': 'High',
        'analysis': 'Chloe’s people and Stephanas brought news and a letter from Corinth to Paul in Ephesus.'
    },
    {
        'year': '55/56 CE',
        'year_sort': 56,
        'era': 'Paul’s Letters & Council',
        'scope': 'NT',
        'event': '2 Corinthians written from Macedonia (delivered by Titus)',
        'reference': '2 Cor 2:13; 7:5-16; 9:2-4; Acts 20:1',
        'alt_dates': '55-56 CE',
        'anchor_evidence': 'Follows Paul’s departure from Ephesus through Troas to Macedonia',
        'confidence': 'High',
        'analysis': 'Fixes the typo `2Cor 7:16-17` in `Paul Chronology.docx.md` (2 Cor 7 has only 16 verses).'
    },
    {
        'year': '56/57 CE',
        'year_sort': 57,
        'era': 'Paul’s Letters & Council',
        'scope': 'NT',
        'event': 'Romans written from Corinth (3rd visit; possible outreach to Illyricum)',
        'reference': 'Rom 15:19, 25-26; 16:1, 23; Acts 20:2-3',
        'alt_dates': 'Winter 55/56-57/58 CE',
        'anchor_evidence': 'Three-month winter stay in Greece before the spring voyage to Jerusalem',
        'confidence': 'High',
        'analysis': 'Phoebe of Cenchreae (Rom 16:1) likely carried the letter; Gaius hosted Paul (Rom 16:23).'
    },

    # =========================================================================
    # ERA 6 — ARREST, ROME, FINAL MINISTRY, & POST-PAULINE NT
    # =========================================================================
    {
        'year': '57-59 CE',
        'year_sort': 58,
        'era': 'Paul’s Imprisonments',
        'scope': 'NT',
        'event': 'Arrest in Jerusalem; two years imprisoned in Caesarea under Felix and Festus',
        'reference': 'Acts 20:3-26:32',
        'alt_dates': '55-57 CE (earlier model)',
        'anchor_evidence': 'Change of procurators Felix -> Festus (c. 58-59 CE; Josephus Ant. 20.182)',
        'confidence': 'Medium',
        'analysis': 'Paul returned to Syria via Macedonia, Troas, Miletus, Tyre, Ptolemais, and Caesarea.'
    },
    {
        'year': '59-60 CE',
        'year_sort': 59,
        'era': 'Paul’s Imprisonments',
        'scope': 'NT',
        'event': 'Voyage and shipwreck on Malta; arrival in Rome (spring 60 CE)',
        'reference': 'Acts 27:1-28:16',
        'alt_dates': '57-58 CE',
        'anchor_evidence': 'Navigation season / Day of Atonement fast (Acts 27:9, autumn 59 CE)',
        'confidence': 'Medium',
        'analysis': 'Fixes the wrong ref `Acts 23:23-26:32` carried in `bible_events_NT.py`.'
    },
    {
        'year': '60-62 CE',
        'year_sort': 60,
        'era': 'Paul’s Imprisonments',
        'scope': 'NT',
        'event': 'Paul’s first Roman house arrest (two years) and release',
        'reference': 'Acts 28:17-31',
        'alt_dates': '58-60 CE (traditional setting for Eph/Col/Phlm/Phil if not Ephesus)',
        'anchor_evidence': 'Two full years attested at the close of Acts',
        'confidence': 'Medium',
        'analysis': 'Acts closes before Paul’s release or trial outcome, suggesting composition c. 62 CE (or later, c. 80-85 CE).'
    },
    {
        'year': '62 CE',
        'year_sort': 62,
        'era': 'Early Church & Roman Conflict',
        'scope': 'NT',
        'event': 'Martyrdom of James, brother of Jesus, in Jerusalem under High Priest Ananus II',
        'reference': 'Josephus Ant. 20.200',
        'alt_dates': 'No disagreement',
        'anchor_evidence': 'Josephus places it during the interregnum between Festus’s death and Albinus’s arrival',
        'confidence': 'High',
        'analysis': 'Rock-solid external date in early Christian history; often used as a terminus ante quem for the Epistle of James.'
    },
    {
        'year': 'c. 62-64 CE',
        'year_sort': 63,
        'era': 'Paul’s Final Ministry',
        'scope': 'NT',
        'event': 'Possible post-release western mission (Spain?)',
        'reference': 'Rom 15:24, 28; 1 Clem. 5.7',
        'alt_dates': 'Disputed by scholars who reject a post-Acts 28 release',
        'anchor_evidence': 'Paul’s stated intention (Rom 15:24) + 1 Clement 5.7 (“limit of the west”)',
        'confidence': 'Low',
        'analysis': 'Preferred late-Pastoral reconstruction following release from Rome in 62 CE.'
    },
    {
        'year': 'c. 63-65 CE',
        'year_sort': 64,
        'era': 'Paul’s Final Ministry',
        'scope': 'NT',
        'event': 'Paul in Crete (leaves Titus) and Ephesus (leaves Timothy); Titus and 1 Timothy written',
        'reference': 'Titus 1:5; 1 Tim 1:3; 3:14',
        'alt_dates': 'Disputed if Pastorals are placed later or pseudonymous',
        'anchor_evidence': 'Internal travel notices read as written while Paul is free, before his final arrest',
        'confidence': 'Low',
        'analysis': 'Resolves the tension in `Paul Chronology.docx.md`: `1 Tim 3:14` and `Titus 3:12` read as free-movement letters rather than Mamertine Prison letters.'
    },
    {
        'year': 'July 64 CE',
        'year_sort': 64,
        'era': 'Early Church & Roman Conflict',
        'scope': 'NT',
        'event': 'Great Fire of Rome (18-19 July) and Nero’s persecution of Christians (traditional Peter martyrdom)',
        'reference': 'Tacitus Ann. 15.38-44; 1 Pet 5:13; 1 Clem. 5.4',
        'alt_dates': 'Peter dated 64-67 CE',
        'anchor_evidence': 'Tacitus Annals 15.38-44',
        'confidence': 'High',
        'analysis': 'Many scholars place Peter’s martyrdom — and sometimes Paul’s — during this first imperial persecution.'
    },
    {
        'year': 'c. 65-66 CE',
        'year_sort': 65,
        'era': 'Paul’s Final Ministry',
        'scope': 'NT',
        'event': 'Paul winters in Nicopolis (Macedonia/Epirus); final visits to Ephesus and Troas',
        'reference': 'Titus 3:12; 2 Tim 1:18; 4:9-13',
        'alt_dates': 'c. 65-67 CE',
        'anchor_evidence': 'Internal Pastoral itinerary between Crete/Ephesus and final Roman arrest',
        'confidence': 'Low',
        'analysis': 'Distinct verse-level anchor for `Titus 3:12` (Nicopolis) and `2 Tim 4:13` (cloak and parchments left in Troas).'
    },
    {
        'year': '66-70 CE',
        'year_sort': 66,
        'era': 'Early Church & Roman Conflict',
        'scope': 'NT',
        'event': 'First Jewish-Roman War (revolt begins 66 CE; Jerusalem & Second Temple destroyed August 70 CE)',
        'reference': 'Matt 24:1-2; Mark 13:1-2; Luke 21:20-24; Josephus War 6.220-270',
        'alt_dates': 'No disagreement',
        'anchor_evidence': 'Josephus + Arch of Titus in Rome (spoil relief)',
        'confidence': 'High',
        'analysis': 'Watershed date for both Jewish and Christian history and for dating the Synoptic Gospels and Hebrews.'
    },
    {
        'year': '67/68 CE',
        'year_sort': 67,
        'era': 'Paul’s Final Ministry',
        'scope': 'NT',
        'event': 'Paul’s re-arrest, 2 Timothy, and execution in Rome (before Nero’s death, 9 June 68 CE)',
        'reference': '2 Tim 1:8, 16-17; 4:6-8, 16-17; 1 Clem. 5.5-7',
        'alt_dates': 'c. 64-67 CE (earlier martyrdom view)',
        'anchor_evidence': 'Nero committed suicide 9 June 68 CE (hard upper limit)',
        'confidence': 'Medium',
        'analysis': (
            'Preferred late date for Paul’s final Roman imprisonment (`2 Timothy` clearly written in chains) '
            'and beheading outside Rome on the Ostian Way. Note that Nero’s death (9 June 68 CE) caps the range.'
        ),
    },
    {
        'year': '68-69 CE',
        'year_sort': 69,
        'era': 'Roman Imperial Anchor',
        'scope': 'NT',
        'event': 'Year of the Four Emperors (Galba, Otho, Vitellius); Vespasian acclaimed (December 69 CE)',
        'reference': 'Tacitus Hist. 1-4; Josephus War 4.491-658',
        'alt_dates': 'No disagreement',
        'anchor_evidence': 'Roman imperial annals and coinage',
        'confidence': 'High',
        'analysis': 'Flavian accession leads directly to Titus’s siege and destruction of Jerusalem in 70 CE.'
    },
    {
        'year': 'c. 65-95 CE',
        'year_sort': 85,
        'era': 'Late NT Writings',
        'scope': 'NT',
        'event': 'Composition windows of the Gospels, Acts, Hebrews, Catholic Epistles, and Revelation',
        'reference': 'Mark; Matt; Luke-Acts; John; Heb; Jas; 1-2 Pet; 1-3 John; Jude; Rev',
        'alt_dates': 'Mark c. 65-70; Matt/Luke-Acts c. 62-85; Heb c. 65-70; John/1-3 John c. 85-95; Rev c. 95 (alt. 68-69)',
        'anchor_evidence': 'Internal allusions to Jerusalem (70 CE) + patristic witnesses (Papias, Irenaeus)',
        'confidence': 'Debated',
        'analysis': (
            'Broad scholarly windows: Mark is widely placed near the Jewish War (c. 65-70 CE); '
            'Matthew and Luke-Acts range from early (c. 62 CE, pre-70) to post-70 (c. 75-85 CE); '
            'John’s Gospel and letters c. 85-95 CE; Revelation traditionally under **Domitian** '
            '(c. 95 CE, Irenaeus *Adv. Haer.* 5.30.3), with a pre-70 **Neronian** alternative (c. 68-69 CE).'
        ),
    },
]
