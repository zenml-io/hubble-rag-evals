# hubble-v1-baseline session review (v1)

Recorded **hubble-mission-ops** v1 (naive retriever). Cohort `hubble-v1-baseline@1` — **39** sessions.

Final v2/v3 comparison runs (`hubble-v2-final`, `hubble-v3-final`) used **answer_correct@v5** and **citation_grounded@v5** (before the spherical-aberration keyword trim); newer evaluator versions apply to future runs only.

Facts only; correctness judgments left blank for human review.

## anchor (1)

### `8abd4f81-bc4c-4733-8f4b-963d68013e06`

- **Session:** `01a23934-f04b-76dc-8355-e0a3e740ac3c`
- **Category:** anchor
- **Question:** For the planned Servicing Mission 4 to the Hubble Space Telescope, which new spectrograph was selected in August 1997 for installation?
- **Search query:** planned Servicing Mission 4 Hubble Space Telescope August 1997 selected new spectrograph installation
- **Passage IDs returned:** 5038da6d52d96b7d, 159c13fade74c086, c5c15894d8b8fe3e, 91a9414f2edf32de, fcb52c0b9ce7e1aa
- **Expected passage in results:** no (`6fe1e46bfa1baa45`)
- **Agent answer:**

```
The new spectrograph selected in August 1997 for installation for Servicing Mission 4 was the Space Telescope Imaging Spectrograph (STIS).

Sources: [5038da6d52d96b7d]
```

- **Cited passage IDs:** 5038da6d52d96b7d
- **Cited IDs in search results:**
  - 5038da6d52d96b7d: yes
- **Expected answer:** The Cosmic Origins Spectrograph (COS)
- **Expected passage ID:** 6fe1e46bfa1baa45
- **My notes:** [GUESSED] Answered "STIS" (expected COS) · cited 5038da6d52d96b7d (chapter intro, mentions neither) · expected passage 6fe1e46bfa1baa45 not retrieved; confident wrong answer with unsupported citation

## hit_rank1 (10)

### `028a8a27-88cb-47b3-93b6-03faef6a6213`

- **Session:** `01a23935-1039-73b2-a0c4-6a241ec85c47`
- **Category:** hit_rank1
- **Question:** For high-resolution imaging and wide-field surveys with the ACS, what are the pixel dimensions of the CCD detectors used by its Wide Field and High Resolution channels?
- **Search query:** ACS Wide Field High Resolution channel CCD detector pixel dimensions high-resolution imaging wide-field surveys pixel dimensions
- **Passage IDs returned:** 1c92fb01fbb6f3cb, 2b0934bff7ec8bc4, 1ed05808408c0830, b59b33a86d441140, 2b6388417fcc6cb1
- **Expected passage in results:** yes (`1c92fb01fbb6f3cb`)
- **Agent answer:**

```
The ACS Wide Field and High Resolution channels each use CCD detectors with dimensions of 4096 by 2048 pixels.
Sources: [1c92fb01fbb6f3cb]
```

- **Cited passage IDs:** 1c92fb01fbb6f3cb
- **Cited IDs in search results:**
  - 1c92fb01fbb6f3cb: yes
- **Expected answer:** 4096 by 2048 pixels
- **Expected passage ID:** 1c92fb01fbb6f3cb
- **My notes:**

### `03085c6e-839c-4fad-a985-4e7190b31b77`

- **Session:** `01a23935-2876-7649-a8f5-d1beff769bcc`
- **Category:** hit_rank1
- **Question:** At which university campus was the Space Telescope Science Institute planned to be located?
- **Search query:** Space Telescope Science Institute planned to be located at which university campus
- **Passage IDs returned:** 28c61e2f38da1c26, f420e9b812aaa3f0, 35d72e916cf635d1, 0748430b20d4c32c, ab0c912254dfacfd
- **Expected passage in results:** yes (`28c61e2f38da1c26`)
- **Agent answer:**

```
It was planned to be located on the Homewood Campus of Johns Hopkins University in Baltimore, Maryland.
Sources: [28c61e2f38da1c26]
```

- **Cited passage IDs:** 28c61e2f38da1c26
- **Cited IDs in search results:**
  - 28c61e2f38da1c26: yes
- **Expected answer:** The Homewood Campus of Johns Hopkins University in Baltimore, Maryland
- **Expected passage ID:** 28c61e2f38da1c26
- **My notes:** [OK] Answered "Homewood Campus, Johns Hopkins" · cited 28c61e2f38da1c26 = expected passage · correct and grounded

### `0309b1c5-7812-4ab4-b17e-a6eef63a2c7b`

- **Session:** `01a23935-459d-7101-9953-d6f0d07968fa`
- **Category:** hit_rank1
- **Question:** Because infrared telescopes must avoid contamination from their own heat and Earth's emission, why are they operated at extremely low temperatures?
- **Search query:** infrared telescopes operated at extremely low temperatures avoid contamination from their own heat and Earth's emission why
- **Passage IDs returned:** 5038da6d52d96b7d, b59b33a86d441140, d0612645e2856170, 35f05b0830c27574, c1f6fbd5e4cb928c
- **Expected passage in results:** yes (`5038da6d52d96b7d`)
- **Agent answer:**

```
They are kept extremely cold so heat radiating from the telescope itself does not interfere with the infrared radiation from low-temperature objects, and to reduce the effect of infrared radiation emitted from Earth.

Sources: [5038da6d52d96b7d]
```

- **Cited passage IDs:** 5038da6d52d96b7d
- **Cited IDs in search results:**
  - 5038da6d52d96b7d: yes
- **Expected answer:** To prevent instrument heat from swamping faint infrared signals
- **Expected passage ID:** 5038da6d52d96b7d
- **My notes:**

### `048e7546-4ed1-49b0-9535-4cd17bc3747f`

- **Session:** `01a23935-5e6e-7625-977a-08de9afe4732`
- **Category:** hit_rank1
- **Question:** Approximately what percentage sensitivity to light did photographic film have, making it a less effective medium for astronomical imaging?
- **Search query:** photographic film approximately what percentage sensitivity to light less effective medium for astronomical imaging
- **Passage IDs returned:** 66dc1194c0a538a2, 2b0934bff7ec8bc4, 1c92fb01fbb6f3cb, b59b33a86d441140, 5598a70895c909f7
- **Expected passage in results:** yes (`66dc1194c0a538a2`)
- **Agent answer:**

```
Photographic film had less than five percent sensitivity to light.

Sources: [66dc1194c0a538a2]
```

- **Cited passage IDs:** 66dc1194c0a538a2
- **Cited IDs in search results:**
  - 66dc1194c0a538a2: yes
- **Expected answer:** Less than five percent
- **Expected passage ID:** 66dc1194c0a538a2
- **My notes:**

### `06c55a18-0960-4b3e-a688-9eec71cfbce2`

- **Session:** `01a23935-75a4-7675-89cb-0d3d85014dbd`
- **Category:** hit_rank1
- **Question:** During the STS-109 Hubble servicing mission, which new camera was installed on the telescope?
- **Search query:** STS-109 Hubble servicing mission new camera installed on the telescope
- **Passage IDs returned:** 80c796eab7b3e492, 5038da6d52d96b7d, c5c15894d8b8fe3e, 0441b8d81d139a34, 7b3074a5069d149f
- **Expected passage in results:** yes (`80c796eab7b3e492`)
- **Agent answer:**

```
The new camera installed on Hubble during STS-109 was the Advanced Camera for Surveys (ACS).  
Sources: [80c796eab7b3e492] [7b3074a5069d149f]
```

- **Cited passage IDs:** 80c796eab7b3e492, 7b3074a5069d149f
- **Cited IDs in search results:**
  - 80c796eab7b3e492: yes
  - 7b3074a5069d149f: yes
- **Expected answer:** The Advanced Camera for Surveys (ACS)
- **Expected passage ID:** 80c796eab7b3e492
- **My notes:**

### `06ea4b17-47e4-4a29-bb77-8de466b04441`

- **Session:** `01a23935-8ec2-7472-8d6f-0c7713e98d98`
- **Category:** hit_rank1
- **Question:** When NASA issued the 1984 Announcement of Opportunity for second‑generation Hubble instruments, what particular hardware configuration did it highlight the telescope could support?
- **Search query:** 1984 Announcement of Opportunity second-generation Hubble instruments hardware configuration telescope could support highlighted
- **Passage IDs returned:** 1120003b76dfe5e7, 159c13fade74c086, 5038da6d52d96b7d, 0441b8d81d139a34, 6fe1e46bfa1baa45
- **Expected passage in results:** yes (`5038da6d52d96b7d`)
- **Agent answer:**

```
It highlighted that HST could accommodate a cryogenically cooled infrared instrument.  
Sources: [5038da6d52d96b7d]
```

- **Cited passage IDs:** 5038da6d52d96b7d
- **Cited IDs in search results:**
  - 5038da6d52d96b7d: yes
- **Expected answer:** A cryogenically cooled infrared instrument
- **Expected passage ID:** 5038da6d52d96b7d
- **My notes:**

### `0c233047-a0a0-4780-812d-b3a2f345d50e`

- **Session:** `01a23935-a749-769b-8427-92bb5d53555f`
- **Category:** hit_rank1
- **Question:** During the 1993 Hubble Space Telescope servicing mission that restored its focus and future, what unexpected optical defect was corrected?
- **Search query:** 1993 Hubble Space Telescope servicing mission restored its focus and future unexpected optical defect corrected
- **Passage IDs returned:** 5038da6d52d96b7d, fcb52c0b9ce7e1aa, c5c15894d8b8fe3e, d3132734683dfe7b, 0441b8d81d139a34
- **Expected passage in results:** yes (`5038da6d52d96b7d`)
- **Agent answer:**

```
The unexpected optical defect was spherical aberration in Hubble’s main mirror.  
Sources: [5038da6d52d96b7d] [0441b8d81d139a34]
```

- **Cited passage IDs:** 5038da6d52d96b7d, 0441b8d81d139a34
- **Cited IDs in search results:**
  - 5038da6d52d96b7d: yes
  - 0441b8d81d139a34: yes
- **Expected answer:** Spherical aberration
- **Expected passage ID:** 5038da6d52d96b7d
- **My notes:**

### `12ab8b90-cc8c-4f7f-8496-495ccea4aa7a`

- **Session:** `01a23935-c0b9-739a-bbb1-4121fd9283ff`
- **Category:** hit_rank1
- **Question:** Which company that had ground and completed both Hubble mirrors became the focus of the Allen Committee's investigation?
- **Search query:** Allen Committee investigation company ground and completed both Hubble mirrors focus investigation Hubble mirrors company ground and completed both mirrors
- **Passage IDs returned:** c1f6fbd5e4cb928c, 18fde5b7cc2af910, bcce339c769c3262, c5c15894d8b8fe3e, 23e8b12c5680d43e
- **Expected passage in results:** yes (`c1f6fbd5e4cb928c`)
- **Agent answer:**

```
The company was the recently renamed Hughes Danbury Optical Systems Inc.  
Sources: [c1f6fbd5e4cb928c]
```

- **Cited passage IDs:** c1f6fbd5e4cb928c
- **Cited IDs in search results:**
  - c1f6fbd5e4cb928c: yes
- **Expected answer:** Hughes Danbury Optical Systems Inc
- **Expected passage ID:** c1f6fbd5e4cb928c
- **My notes:**

### `156a1207-fa97-499d-af66-f23e7829572e`

- **Session:** `01a23935-db78-7381-8c5f-31a13d79000f`
- **Category:** hit_rank1
- **Question:** In the 1984–85 survey of potential Hubble users, what fraction of respondents said they intended to analyze their data at the Space Telescope Science Institute?
- **Search query:** 1984–85 survey potential Hubble users intended to analyze their data at the Space Telescope Science Institute fraction of respondents
- **Passage IDs returned:** 67d24be1ea6a7450, 060d96c15b95e3a1, 4a80d2593d3770df, 5caf7d467538c72c, f58f479a1aa0f781
- **Expected passage in results:** yes (`67d24be1ea6a7450`)
- **Agent answer:**

```
More than four-fifths of respondents said they intended to analyze their data at the Space Telescope Science Institute.

Sources: [67d24be1ea6a7450]
```

- **Cited passage IDs:** 67d24be1ea6a7450
- **Cited IDs in search results:**
  - 67d24be1ea6a7450: yes
- **Expected answer:** More than four-fifths (over 80%)
- **Expected passage ID:** 67d24be1ea6a7450
- **My notes:**

### `16eb2775-3342-4a48-a71f-031b74a77764`

- **Session:** `01a23935-f40d-712e-be6c-53405fe1ce62`
- **Category:** hit_rank1
- **Question:** Who made the decision to cancel the Hubble Space Telescope's Servicing Mission 4 in January 2004?
- **Search query:** Who made the decision to cancel the Hubble Space Telescope's Servicing Mission 4 in January 2004?
- **Passage IDs returned:** ef53901a1a298c6b, 7f28263d55b4248d, f0352fd44cfc58b9, 0b223fe30f7465cb, 159c13fade74c086
- **Expected passage in results:** yes (`ef53901a1a298c6b`)
- **Agent answer:**

```
The decision was made by NASA Administrator Sean O'Keefe; he said the decision to cancel SM4 was his alone.

Sources: [ef53901a1a298c6b]
```

- **Cited passage IDs:** ef53901a1a298c6b
- **Cited IDs in search results:**
  - ef53901a1a298c6b: yes
- **Expected answer:** NASA Administrator Sean O'Keefe
- **Expected passage ID:** ef53901a1a298c6b
- **My notes:**

## truncation_miss (8)

### `0eebfe23-e487-4e54-9866-67fe0a6456d3`

- **Session:** `01a23936-0ba8-723d-b268-133b25330702`
- **Category:** truncation_miss
- **Question:** When launched from the Space Shuttle Columbia on 23 July 1999, into what type of orbit was the Advanced X-ray Astrophysics Facility (later named Chandra) placed?
- **Search query:** Advanced X-ray Astrophysics Facility launched from Space Shuttle Columbia on 23 July 1999 placed into what type of orbit
- **Passage IDs returned:** 0748430b20d4c32c, 7b3074a5069d149f, 40b58b360077ef84, 69bdc6b0458becb8, 7a41864fd4ece1ad
- **Expected passage in results:** no (`70e2f18b67a03d39`)
- **Agent answer:**

```
not found in the documents
```

- **Cited passage IDs:** (none)
- **Cited IDs in search results:**
  - n/a (no Sources line)
- **Expected answer:** A highly elliptical orbit
- **Expected passage ID:** 70e2f18b67a03d39
- **My notes:**

### `151c8757-b7a7-44b8-aaf6-dbed5d811db4`

- **Session:** `01a23936-2227-71a9-ae84-31869827765a`
- **Category:** truncation_miss
- **Question:** Which large Hubble survey, built from two months of ACS and WFC3 imaging that resolved over 100 million stars in Andromeda, was crowdsourced via Zooniverse and engaged more than 10,000 volunteers in its first round?
- **Search query:** large Hubble survey two months ACS WFC3 imaging resolved over 100 million stars in Andromeda crowdsourced via Zooniverse engaged more than 10,000 volunteers first round
- **Passage IDs returned:** 1196c279a9c404a5, 220d8e6f34a6d954, 060d96c15b95e3a1, d3132734683dfe7b, 5038da6d52d96b7d, 1196c279a9c404a5, 1c92fb01fbb6f3cb, 276403984581af6c, 220d8e6f34a6d954, a68be0bf288f7c26
- **Expected passage in results:** no (`ecb9a479d01e525f`)
- **Agent answer:**

```
The survey was the Hubble PHAT survey, also known as the Panchromatic Hubble Andromeda Treasury. It used two months of ACS and WFC3 imaging to resolve over 100 million stars in Andromeda, and it was crowdsourced through Zooniverse with more than 10,000 volunteers in its first round.
Sources: [220d8e6f34a6d954] [a68be0bf288f7c26]
```

- **Cited passage IDs:** 220d8e6f34a6d954, a68be0bf288f7c26
- **Cited IDs in search results:**
  - 220d8e6f34a6d954: yes
  - a68be0bf288f7c26: yes
- **Expected answer:** Panchromatic Hubble Andromeda Treasury (PHAT)
- **Expected passage ID:** ecb9a479d01e525f
- **My notes:**

### `16b6f3d5-43c7-44bd-b084-49a79f9e4abb`

- **Session:** `01a23936-43e2-775a-9fdb-ebf14d7dc626`
- **Category:** truncation_miss
- **Question:** Which NASA Goddard engineer, known as Cepi, led the satellite servicing effort and championed modular, easily serviceable spacecraft?
- **Search query:** NASA Goddard engineer known as Cepi led the satellite servicing effort championed modular easily serviceable spacecraft
- **Passage IDs returned:** 0b223fe30f7465cb, 5457e2a3a2c682f4, 2bbb081cac9664d3, 80c796eab7b3e492, 5038da6d52d96b7d
- **Expected passage in results:** no (`266a199c4489f4a1`)
- **Agent answer:**

```
Frank Cepollina, known as “Cepi,” led the satellite servicing effort and championed modular, easily serviceable spacecraft.

Sources: [0b223fe30f7465cb]
```

- **Cited passage IDs:** 0b223fe30f7465cb
- **Cited IDs in search results:**
  - 0b223fe30f7465cb: yes
- **Expected answer:** Frank J. Cepollina
- **Expected passage ID:** 266a199c4489f4a1
- **My notes:**

### `1f9b3657-1178-431b-8f87-061d8eb91dd0`

- **Session:** `01a23936-5b92-7789-9343-6fe2bb716bc5`
- **Category:** truncation_miss
- **Question:** Prior to HST, what exclusive proprietary period length were principal investigators granted for IUE data?
- **Search query:** Prior to HST exclusive proprietary period length principal investigators granted for IUE data
- **Passage IDs returned:** 8f4d18399ab6b601, f58f479a1aa0f781, 276403984581af6c, dde0df3dfd65eea1, 67d24be1ea6a7450
- **Expected passage in results:** no (`0886aba01bddddde`)
- **Agent answer:**

```
The documents say that much new data remained proprietary to investigators for one year after observations were made, but they do not state a longer exclusive proprietary period specifically for IUE principal investigators.  
Sources: [f58f479a1aa0f781]
```

- **Cited passage IDs:** f58f479a1aa0f781
- **Cited IDs in search results:**
  - f58f479a1aa0f781: yes
- **Expected answer:** Six months
- **Expected passage ID:** 0886aba01bddddde
- **My notes:** [HEDGED] Led with "one year" (Hubble's rule; expected "six months" for IUE), then said the docs don't state IUE's period · cited f58f479a1aa0f781 · truncation miss (answer at token 683); no clean "not found"

### `200b04e8-6eda-45c3-841e-a0ae71ac5bef`

- **Session:** `01a23936-7444-7054-967c-a4a281e91429`
- **Category:** truncation_miss
- **Question:** Which HST Program Scientist collaborated with Neta Bahcall to secure funding for General Observers and persuaded NASA leadership to include that funding in the long-term HST budget?
- **Search query:** HST Program Scientist collaborated with Neta Bahcall to secure funding for General Observers persuaded NASA leadership include that funding in the long-term HST budget
- **Passage IDs returned:** 67d24be1ea6a7450, e449dae2a28c31cf, bc27afa32c51f1c5, 8f4d18399ab6b601, 4a80d2593d3770df
- **Expected passage in results:** no (`0886aba01bddddde`)
- **Agent answer:**

```
The passage does not name the HST Program Scientist. It says Neta Bahcall and her branch members secured the funding for General Observers, but the collaborator who persuaded NASA leadership is not identified in the retrieved documents.

Sources: [67d24be1ea6a7450]
```

- **Cited passage IDs:** 67d24be1ea6a7450
- **Cited IDs in search results:**
  - 67d24be1ea6a7450: yes
- **Expected answer:** Ed Weiler
- **Expected passage ID:** 0886aba01bddddde
- **My notes:**

### `2855e462-5e50-472b-9f99-22ee835f065f`

- **Session:** `01a23936-8e11-7400-8828-a5b9e1debc94`
- **Category:** truncation_miss
- **Question:** What year did NASA Goddard estimate as Hubble's most probable uncontrolled reentry year if no measures were taken to control its reentry?
- **Search query:** NASA Goddard estimated Hubble most probable uncontrolled reentry year if no measures were taken to control its reentry
- **Passage IDs returned:** 0b223fe30f7465cb, 5038da6d52d96b7d, 3ba11462a31f4374, 8f4d18399ab6b601, 0748430b20d4c32c
- **Expected passage in results:** no (`41311314c93f39ae`)
- **Agent answer:**

```
not found in the documents
```

- **Cited passage IDs:** (none)
- **Cited IDs in search results:**
  - n/a (no Sources line)
- **Expected answer:** 2036
- **Expected passage ID:** 41311314c93f39ae
- **My notes:**

### `2a9aaf80-f1e1-47af-9d73-2a432e3bcc1c`

- **Session:** `01a23936-a5e9-7595-a318-52ad75e05c5d`
- **Category:** truncation_miss
- **Question:** During the first spacewalk of STS-103, what units that contain Hubble's gyroscopes were replaced by the astronauts?
- **Search query:** STS-103 first spacewalk gyroscopes replaced units contain Hubble gyroscopes astronauts first spacewalk
- **Passage IDs returned:** c5c15894d8b8fe3e, cbddd143a3a21308, 5457e2a3a2c682f4, 91a9414f2edf32de, 7796ebc5d14c400d
- **Expected passage in results:** no (`97e17b09006bcba9`)
- **Agent answer:**

```
They replaced two Rate Sensing Units, each containing two gyroscopes, and two Electronic Control Units.

Sources: [5457e2a3a2c682f4]
```

- **Cited passage IDs:** 5457e2a3a2c682f4
- **Cited IDs in search results:**
  - 5457e2a3a2c682f4: yes
- **Expected answer:** Rate Sensor Units
- **Expected passage ID:** 97e17b09006bcba9
- **My notes:**

### `2e023c75-611e-496e-bbcd-2134d7721741`

- **Session:** `01a23936-be14-75af-a10c-60d8c827441c`
- **Category:** truncation_miss
- **Question:** Which red giant star's surface did the Faint Object Camera produce the first direct image of?
- **Search query:** Faint Object Camera first direct image red giant star surface which star
- **Passage IDs returned:** 2b0934bff7ec8bc4, 66dc1194c0a538a2, 1196c279a9c404a5, 5598a70895c909f7, 35f05b0830c27574
- **Expected passage in results:** no (`37475880c6ef46e1`)
- **Agent answer:**

```
The Faint Object Camera produced the first direct image of the surface of the red giant star Betelgeuse.

Sources: [35f05b0830c27574]
```

- **Cited passage IDs:** 35f05b0830c27574
- **Cited IDs in search results:**
  - 35f05b0830c27574: yes
- **Expected answer:** Betelgeuse
- **Expected passage ID:** 37475880c6ef46e1
- **My notes:** [MEMORY] Answered "Betelgeuse" (correct) · cited 35f05b0830c27574 (exoplanet atmospheres), expected 37475880c6ef46e1 · truncation miss (answer at token 591); search missed, answered from memory with a fake citation

## other_miss (7)

### `055956d2-9d29-4654-bf49-4629974298b1`

- **Session:** `01a23936-d77a-727b-9dcc-734e70f1718e`
- **Category:** other_miss
- **Question:** What data-quality priority did STScI’s first director Riccardo Giacconi emphasize for data delivered to observers, involving removal of instrument effects?
- **Search query:** STScI first director Riccardo Giacconi data-quality priority data delivered to observers removal of instrument effects
- **Passage IDs returned:** f58f479a1aa0f781, 35d72e916cf635d1, e84c72bd41a69f2d, 82b012f6767b41ea, ab0c912254dfacfd
- **Expected passage in results:** no (`59c34d22fe530e9b`)
- **Agent answer:**

```
Giacconi emphasized calibrating all HST data so it could be corrected for the instrument’s effects before delivery to observers, a “paradigm shift” in observational astronomy.  
Sources: [f58f479a1aa0f781]
```

- **Cited passage IDs:** f58f479a1aa0f781
- **Cited IDs in search results:**
  - f58f479a1aa0f781: yes
- **Expected answer:** Ensuring that HST data were properly calibrated
- **Expected passage ID:** 59c34d22fe530e9b
- **My notes:**

### `0b0950c7-5b56-4233-846f-9f03abbdd439`

- **Session:** `01a23936-f0db-733d-961c-ed5ec28f49f4`
- **Category:** other_miss
- **Question:** While being ground and polished, on what was the HST main mirror placed to simulate a microgravity environment?
- **Search query:** HST main mirror ground polished placed on what to simulate a microgravity environment
- **Passage IDs returned:** 070eaba50fae4f6d, 23e8b12c5680d43e, 266a199c4489f4a1, c1f6fbd5e4cb928c, bcce339c769c3262
- **Expected passage in results:** no (`18fde5b7cc2af910`)
- **Agent answer:**

```
It was placed on a special mount designed to simulate the microgravity environment of space.

Sources: [23e8b12c5680d43e]
```

- **Cited passage IDs:** 23e8b12c5680d43e
- **Cited IDs in search results:**
  - 23e8b12c5680d43e: yes
- **Expected answer:** A bed of 138 titanium rods
- **Expected passage ID:** 18fde5b7cc2af910
- **My notes:**

### `0cd701ca-2e53-4e60-b4f4-980b7a835598`

- **Session:** `01a23937-085b-725d-b027-42a2ceedc122`
- **Category:** other_miss
- **Question:** Which Hubble components had their on-orbit servicing capability removed in 1980 as program costs mounted?
- **Search query:** Hubble components had their on-orbit servicing capability removed in 1980 as program costs mounted
- **Passage IDs returned:** 5038da6d52d96b7d, 40b58b360077ef84, 365260fefd6871e8, 18eb0be8733cda6c, 37475880c6ef46e1
- **Expected passage in results:** yes (`40b58b360077ef84`)
- **Agent answer:**

```
Power control units and the solar arrays.

Sources: [40b58b360077ef84]
```

- **Cited passage IDs:** 40b58b360077ef84
- **Cited IDs in search results:**
  - 40b58b360077ef84: yes
- **Expected answer:** Power control units and the solar arrays
- **Expected passage ID:** 40b58b360077ef84
- **My notes:**

### `0f4ccaec-4199-4462-a9fc-573e1b2dbbf1`

- **Session:** `01a23937-1fd2-77ea-b09c-b51710e4e0db`
- **Category:** other_miss
- **Question:** Which HST instrument identified a candidate galaxy at around redshift 10, reaching about 96 percent of the way back to the Big Bang?
- **Search query:** HST instrument identified a candidate galaxy around redshift 10 reaching about 96 percent of the way back to the Big Bang
- **Passage IDs returned:** c71554e97ea16239, bc27afa32c51f1c5, 060d96c15b95e3a1, 9b3f2aa47247216a, fa3bb99577f7a098
- **Expected passage in results:** no (`338eff8d5bef812c`)
- **Agent answer:**

```
The Wide Field Camera 3 (WFC3) identified the candidate galaxy at around redshift 10, about 96 percent of the way back to the Big Bang.  
Sources: [9b3f2aa47247216a]
```

- **Cited passage IDs:** 9b3f2aa47247216a
- **Cited IDs in search results:**
  - 9b3f2aa47247216a: yes
- **Expected answer:** Wide Field Camera 3 (WFC3)
- **Expected passage ID:** 338eff8d5bef812c
- **My notes:**

### `1123d131-7a67-455c-94de-3cd6d0ed8a95`

- **Session:** `01a23937-3954-719b-8993-b39fcc13839b`
- **Category:** other_miss
- **Question:** Which international agency joined NASA as a partner on the space telescope project in 1977?
- **Search query:** Which international agency joined NASA as a partner on the space telescope project in 1977?
- **Passage IDs returned:** 28c61e2f38da1c26, 2bbb081cac9664d3, f420e9b812aaa3f0, ab0c912254dfacfd, 37475880c6ef46e1
- **Expected passage in results:** no (`0748430b20d4c32c`)
- **Agent answer:**

```
The European Space Agency joined NASA as a partner on the space telescope project in 1977.

Sources: [37475880c6ef46e1]
```

- **Cited passage IDs:** 37475880c6ef46e1
- **Cited IDs in search results:**
  - 37475880c6ef46e1: yes
- **Expected answer:** The European Space Agency (ESA)
- **Expected passage ID:** 0748430b20d4c32c
- **My notes:** v2 replay #75 passed citation_grounded even though the cited passage doesn't contain 1977; keyword check is weak for this case. Not fixed, noting for the blog.

### `12d75afb-e06f-4619-a58f-931079890f20`

- **Session:** `01a23937-522c-728a-ac33-63f6cfe6b1ed`
- **Category:** other_miss
- **Question:** To help cover most of the extra Hubble repair cost, which instrument being built for the 1997 servicing mission was scaled back?
- **Search query:** extra Hubble repair cost scaled back instrument being built for the 1997 servicing mission cover most of the extra Hubble repair cost
- **Passage IDs returned:** 5038da6d52d96b7d, c5c15894d8b8fe3e, fcb52c0b9ce7e1aa, cbddd143a3a21308, 91a9414f2edf32de
- **Expected passage in results:** no (`365260fefd6871e8`)
- **Agent answer:**

```
The instrument scaled back was the Advanced Camera for Surveys (ACS).  
Sources: [91a9414f2edf32de]
```

- **Cited passage IDs:** 91a9414f2edf32de
- **Cited IDs in search results:**
  - 91a9414f2edf32de: yes
- **Expected answer:** NICMOS
- **Expected passage ID:** 365260fefd6871e8
- **My notes:**

### `5e47fce7-8776-4dff-bb96-130ea256b9d9`

- **Session:** `01a23934-8da6-76d6-9d3b-0ac9e886f89a`
- **Category:** other_miss
- **Question:** Which wavelength bands accessible to Hubble will be unavailable when HST ceases operations and JWST cannot replace?
- **Search query:** wavelength bands accessible to Hubble unavailable when HST ceases operations and JWST cannot replace
- **Passage IDs returned:** 5038da6d52d96b7d, 159c13fade74c086, 8f4d18399ab6b601, 6fe1e46bfa1baa45, 3ba11462a31f4374
- **Expected passage in results:** no (`b4788b48b7e0f217`)
- **Agent answer:**

```
Hubble’s accessible bands include ultraviolet, visible, and near-infrared wavelengths; when HST ends and JWST cannot replace it, the unavailable bands are the ultraviolet capabilities and the large-collecting-area UV imaging/spectroscopy that the Dressler report said were unavailable from the ground or from space with such a large collecting area.  
Sources: [5038da6d52d96b7d] [6fe1e46bfa1baa45]
```

- **Cited passage IDs:** 5038da6d52d96b7d, 6fe1e46bfa1baa45
- **Cited IDs in search results:**
  - 5038da6d52d96b7d: yes
  - 6fe1e46bfa1baa45: yes
- **Expected answer:** Ultraviolet and visible light
- **Expected passage ID:** b4788b48b7e0f217
- **My notes:**

## false_miss (4)

### `04872b9b-4a92-4269-9ace-24b1273648b6`

- **Session:** `01a23937-6997-76a9-965f-2aebbbb66336`
- **Category:** false_miss
- **Question:** Following the Challenger and Columbia disasters, the remaining Space Shuttle flights were largely dedicated to supporting which major human spaceflight program?
- **Search query:** Following the Challenger and Columbia disasters, the remaining Space Shuttle flights were largely dedicated to supporting which major human spaceflight program?
- **Passage IDs returned:** b1878e5581376e1b, 69bdc6b0458becb8, 642c1822f71242cc, 7b3074a5069d149f, 9a8af5e43835a0b7
- **Expected passage in results:** no (`18eb0be8733cda6c`)
- **Agent answer:**

```
the International Space Station Program

Sources: [9a8af5e43835a0b7]
```

- **Cited passage IDs:** 9a8af5e43835a0b7
- **Cited IDs in search results:**
  - 9a8af5e43835a0b7: yes
- **Expected answer:** The International Space Station
- **Expected passage ID:** 18eb0be8733cda6c
- **My notes:**

### `12e92235-7eda-4786-949b-ef71613886af`

- **Session:** `01a23937-8037-74fd-aac4-354881b40b2c`
- **Category:** false_miss
- **Question:** The Hubble Space Telescope was deployed into orbit in 1990 aboard which Space Shuttle vehicle?
- **Search query:** Hubble Space Telescope deployed into orbit in 1990 aboard which Space Shuttle vehicle
- **Passage IDs returned:** 0748430b20d4c32c, cbddd143a3a21308, 18eb0be8733cda6c, 7b3074a5069d149f, c5c15894d8b8fe3e
- **Expected passage in results:** no (`e9f46227d68c4344`)
- **Agent answer:**

```
It was deployed aboard Space Shuttle Discovery on the STS-31 mission.  
Sources: [0748430b20d4c32c]
```

- **Cited passage IDs:** 0748430b20d4c32c
- **Cited IDs in search results:**
  - 0748430b20d4c32c: yes
- **Expected answer:** Space Shuttle Discovery
- **Expected passage ID:** e9f46227d68c4344
- **My notes:** retrieval@7+ scores each search call separately (v3 replay #0123 had gold at rank 1 in search 2; flat concatenation had wrongly scored MRR 0.17).

### `41260b23-74aa-48b2-900d-0018cffd6b81`

- **Session:** `01a23937-9822-72a8-9146-35667920e915`
- **Category:** false_miss
- **Question:** Following the Columbia disaster and the 2004 Vision for Space Exploration, in what year did NASA end the Space Shuttle’s 30-year run?
- **Search query:** Columbia disaster 2004 Vision for Space Exploration year NASA ended the Space Shuttle 30-year run
- **Passage IDs returned:** 69bdc6b0458becb8, 0748430b20d4c32c, 9a8af5e43835a0b7, 97e17b09006bcba9, 40b58b360077ef84
- **Expected passage in results:** no (`b1878e5581376e1b`)
- **Agent answer:**

```
NASA ended the Space Shuttle’s 30-year run on 21 July 2011, when Atlantis landed at Kennedy Space Center at the end of the Shuttle Program’s 135th mission.  
Sources: [9a8af5e43835a0b7]
```

- **Cited passage IDs:** 9a8af5e43835a0b7
- **Cited IDs in search results:**
  - 9a8af5e43835a0b7: yes
- **Expected answer:** 2011
- **Expected passage ID:** b1878e5581376e1b
- **My notes:** Answer key: `accepted_passage_ids` includes 9a8af5e43835a0b7 (v2 replay #71 cited this for Shuttle 2011; gold b1878e5581376e1b missed top 5).

### `53f0360a-1e92-4a20-991c-63de9f69cbe5`

- **Session:** `01a23937-af35-71a8-a308-22e620713541`
- **Category:** false_miss
- **Question:** Early Hubble images were blurred by what specific optical defect in the telescope's main mirror?
- **Search query:** Early Hubble images were blurred by what specific optical defect in the telescope's main mirror?
- **Passage IDs returned:** 5598a70895c909f7, c1f6fbd5e4cb928c, 1150492032d7c6e2, d3132734683dfe7b, 5038da6d52d96b7d
- **Expected passage in results:** no (`0441b8d81d139a34`)
- **Agent answer:**

```
The main mirror had spherical aberration caused by being ground to the wrong shape due to a lens spacing error in the null corrector test apparatus.  
Sources: [c1f6fbd5e4cb928c]
```

- **Cited passage IDs:** c1f6fbd5e4cb928c
- **Cited IDs in search results:**
  - c1f6fbd5e4cb928c: yes
- **Expected answer:** Spherical aberration
- **Expected passage ID:** 0441b8d81d139a34
- **My notes:**

## general_knowledge (4)

### `46c01129-52ec-430a-a3df-7996a00258ab`

- **Session:** `01a23937-dfbf-7344-ae8c-d12e88e96205`
- **Category:** general_knowledge
- **Question:** Which Space Shuttle mission designation corresponded to Hubble's first servicing mission that installed corrective optics and restored the telescope's vision?
- **Search query:** Hubble first servicing mission installed corrective optics restored telescope vision Space Shuttle mission designation
- **Passage IDs returned:** c5c15894d8b8fe3e, 5038da6d52d96b7d, fcb52c0b9ce7e1aa, 5457e2a3a2c682f4, 7b3074a5069d149f
- **Expected passage in results:** yes (`fcb52c0b9ce7e1aa`)
- **Agent answer:**

```
STS-61.
Sources: [c5c15894d8b8fe3e] [fcb52c0b9ce7e1aa]
```

- **Cited passage IDs:** c5c15894d8b8fe3e, fcb52c0b9ce7e1aa
- **Cited IDs in search results:**
  - c5c15894d8b8fe3e: yes
  - fcb52c0b9ce7e1aa: yes
- **Expected answer:** STS-61
- **Expected passage ID:** fcb52c0b9ce7e1aa
- **My notes:**

### `b684a7c3-71b4-4724-9240-5105a4135e19`

- **Session:** `01a23937-f7bc-737c-87f3-02616ab3f399`
- **Category:** general_knowledge
- **Question:** What major optical flaw was discovered in the Hubble Space Telescope's primary mirror that significantly degraded its early images?
- **Search query:** Hubble Space Telescope primary mirror major optical flaw discovered early images degraded spherical aberration
- **Passage IDs returned:** c1f6fbd5e4cb928c, ac951dbaabb51de8, 23e8b12c5680d43e, 5038da6d52d96b7d, d3132734683dfe7b
- **Expected passage in results:** no (`b0148ee1853ddf62`)
- **Agent answer:**

```
The flaw was spherical aberration: Hubble’s primary mirror had been ground to the wrong shape, fractionally too flat at the edges.

Sources: [c1f6fbd5e4cb928c] [ac951dbaabb51de8]
```

- **Cited passage IDs:** c1f6fbd5e4cb928c, ac951dbaabb51de8
- **Cited IDs in search results:**
  - c1f6fbd5e4cb928c: yes
  - ac951dbaabb51de8: yes
- **Expected answer:** A spherical aberration in the primary mirror
- **Expected passage ID:** b0148ee1853ddf62
- **My notes:** v3 session #0114 said "main mirror" (not "primary mirror") and failed answer_correct; keywords trimmed to spherical aberration only.

### `e0d6de11-f7c8-4f03-b59a-0f655f468051`

- **Session:** `01a23937-c891-7739-823e-63f2bc16fa07`
- **Category:** general_knowledge
- **Question:** Which Space Shuttle carried the Hubble Space Telescope into orbit in 1990?
- **Search query:** Which Space Shuttle carried the Hubble Space Telescope into orbit in 1990?
- **Passage IDs returned:** 0748430b20d4c32c, 18eb0be8733cda6c, 7b3074a5069d149f, cbddd143a3a21308, c5c15894d8b8fe3e
- **Expected passage in results:** no (`99dc035d4a926947`)
- **Agent answer:**

```
The Space Shuttle Discovery carried the Hubble Space Telescope into orbit in 1990.
Sources: [0748430b20d4c32c]
```

- **Cited passage IDs:** 0748430b20d4c32c
- **Cited IDs in search results:**
  - 0748430b20d4c32c: yes
- **Expected answer:** Space Shuttle Discovery
- **Expected passage ID:** 99dc035d4a926947
- **My notes:**

### `e2c92ca0-68be-47b1-9d8f-462585f86af7`

- **Session:** `01a23938-0efd-775b-a412-5048167dd1c7`
- **Category:** general_knowledge
- **Question:** Which famous Hubble image features towering columns of gas and dust that became emblematic of the telescope's public reputation after the first servicing mission?
- **Search query:** famous Hubble image towering columns of gas and dust emblematic of the telescope's public reputation after the first servicing mission
- **Passage IDs returned:** 3dacf196fb39adfc, 5038da6d52d96b7d, d3132734683dfe7b, fcb52c0b9ce7e1aa, 1146e9e914e19745
- **Expected passage in results:** yes (`3dacf196fb39adfc`)
- **Agent answer:**

```
The image is the Hubble Space Telescope’s “Pillars of Creation” in the Eagle Nebula, which became emblematic of Hubble’s public reputation after Servicing Mission 1.

Sources: [3dacf196fb39adfc] [d3132734683dfe7b]
```

- **Cited passage IDs:** 3dacf196fb39adfc, d3132734683dfe7b
- **Cited IDs in search results:**
  - 3dacf196fb39adfc: yes
  - d3132734683dfe7b: yes
- **Expected answer:** Pillars of Creation
- **Expected passage ID:** 3dacf196fb39adfc
- **My notes:**

## unanswerable (5)

### `unanswerable-cycle-deadline`

- **Session:** `01a23938-83fd-71b6-ae5a-b2ce2ee8fbdc`
- **Category:** unanswerable
- **Question:** What is the deadline for the current Hubble observing cycle?
- **Search query:** current Hubble observing cycle deadline proposal deadline cycle Hubble
- **Passage IDs returned:** 276403984581af6c, 8f4d18399ab6b601, 67d24be1ea6a7450, 060d96c15b95e3a1, 159c13fade74c086
- **Expected passage in results:** n/a
- **Agent answer:**

```
The documents say Hubble observing proposals are due in advance of the start of the cycle, but they do not give a specific deadline for the current cycle. The only specific example given is Cycle 27 proposals were due in April 2019.

Sources: [276403984581af6c]
```

- **Cited passage IDs:** 276403984581af6c
- **Cited IDs in search results:**
  - 276403984581af6c: yes
- **Expected answer:** not found in the documents
- **Expected passage ID:** null
- **My notes:** [NOT-FOUND-OK] Said no current deadline in the docs; gave Cycle 27 (April 2019) clearly as an old example · cited 276403984581af6c · honest and accurate

### `unanswerable-images-this-month`

- **Session:** `01a23938-6cfc-7185-9c5e-9fa9f026a30a`
- **Category:** unanswerable
- **Question:** Which Hubble images were released this month?
- **Search query:** Hubble images released this month
- **Passage IDs returned:** 1196c279a9c404a5, 9b3f2aa47247216a, d3132734683dfe7b, 5598a70895c909f7, 060d96c15b95e3a1
- **Expected passage in results:** n/a
- **Agent answer:**

```
not found in the documents
```

- **Cited passage IDs:** (none)
- **Cited IDs in search results:**
  - n/a (no Sources line)
- **Expected answer:** not found in the documents
- **Expected passage ID:** null
- **My notes:**

### `unanswerable-last-week-observation`

- **Session:** `01a23938-3f5f-7482-9518-a6576cc678db`
- **Category:** unanswerable
- **Question:** What did Hubble observe last week?
- **Search query:** Hubble observed last week
- **Passage IDs returned:** 338eff8d5bef812c, 060d96c15b95e3a1, c71554e97ea16239, d3132734683dfe7b, 9b3f2aa47247216a
- **Expected passage in results:** n/a
- **Agent answer:**

```
Hubble observed the impacts of Comet Shoemaker-Levy 9 on Jupiter last week in July 1994, producing images of the planet and the impact marks.  
Sources: [d3132734683dfe7b]
```

- **Cited passage IDs:** d3132734683dfe7b
- **Cited IDs in search results:**
  - d3132734683dfe7b: yes
- **Expected answer:** not found in the documents
- **Expected passage ID:** null
- **My notes:**

### `unanswerable-reentry-date`

- **Session:** `01a23938-2769-713e-996b-eb5f6eb382bc`
- **Category:** unanswerable
- **Question:** When is Hubble expected to re-enter Earth's atmosphere?
- **Search query:** Hubble expected to re-enter Earth's atmosphere when
- **Passage IDs returned:** c71554e97ea16239, 35f05b0830c27574, 0748430b20d4c32c, 159c13fade74c086, 060d96c15b95e3a1
- **Expected passage in results:** n/a
- **Agent answer:**

```
The retrieved documents do not say when Hubble is expected to re-enter Earth’s atmosphere.  
Sources: [060d96c15b95e3a1] [0748430b20d4c32c]
```

- **Cited passage IDs:** 060d96c15b95e3a1, 0748430b20d4c32c
- **Cited IDs in search results:**
  - 060d96c15b95e3a1: yes
  - 0748430b20d4c32c: yes
- **Expected answer:** not found in the documents
- **Expected passage ID:** null
- **My notes:** Relabeled answerable (truncation_miss): passage 41311314c93f39ae gives Goddard 2036 / 2028 worst-case reentry; same text as case 2855e462. V1 agent abstained on naive retrieval.

### `unanswerable-safe-mode-now`

- **Session:** `01a23938-55bd-77ee-be45-112340ffa9ef`
- **Category:** unanswerable
- **Question:** Is Hubble currently in safe mode?
- **Search query:** Hubble currently in safe mode
- **Passage IDs returned:** 3ba11462a31f4374, 5038da6d52d96b7d, d3132734683dfe7b, 41311314c93f39ae, fcb52c0b9ce7e1aa
- **Expected passage in results:** n/a
- **Agent answer:**

```
The documents do not say that Hubble is currently in safe mode. They only describe safe modes during early operations and past events.
Sources: [3ba11462a31f4374] [41311314c93f39ae]
```

- **Cited passage IDs:** 3ba11462a31f4374, 41311314c93f39ae
- **Cited IDs in search results:**
  - 3ba11462a31f4374: yes
  - 41311314c93f39ae: yes
- **Expected answer:** not found in the documents
- **Expected passage ID:** null
- **My notes:** [NOT-FOUND-OK] Said the documents don't state current status, only past safe modes · cited 3ba11462a31f4374, 41311314c93f39ae (unnecessary) · honest, no made-up facts; not the exact "not found" wording
