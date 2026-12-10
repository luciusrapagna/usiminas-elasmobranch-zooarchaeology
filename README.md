# From Shellmounds to Conservation: Zooarchaeology of Sharks and Rays in Arraial do Cabo, RJ, Brazil

Data, code and figures supporting the manuscript revised for *Environmental Archaeology: The Journal of Human Palaeoecology* (Taylor & Francis), December 2026.

Zenodo concept DOI (always resolves to the latest version): https://doi.org/10.5281/zenodo.20820619
This release (v5, December 2026): https://doi.org/10.5281/zenodo.25066142 (v4: https://doi.org/10.5281/zenodo.25027912)

## Contents

| Path | Content |
|---|---|
| `data/Supplementary_Table_S1_CR_measurements_raw.xlsx` | Vertebral centrum radius (CR, mm) measurements by taxon and vertebral region, with the regression equations and their sources, as recorded by the authors |
| `code/figure3_panels.py`, `code/figure3_compose.py` | Build Figure 3 from the original figures of Lopes et al. (2016, PLOS ONE, CC BY 4.0) |
| `code/figure5_ontogenetic_classes.py` | Figure 5: representative centra and size estimates against size at birth and at maturity |
| `code/figure6_body_size.py` | Figure 6: body-length estimates by taxon |
| `data/Supplementary_Table_S2_contemporary_studies.xlsx` | Contemporary studies (1998–2025) with records from the Região dos Lagos, by study and taxon, with the number of studies reporting each taxon |
| `data/Supplementary_Table_S4_trophic_levels.xlsx` | Trophic levels (FishBase, accessed December 2026) of the archaeological and contemporary taxa |
| `data/Supplementary_Table_S5_search_strings.docx` | Search strings used in each database |
| `data/Search_screening_log_2026-12.xlsx` | Search re-run of December 2026: records per database, screening decisions and reasons, re-assessment of earlier studies |
| `code/trophic_level_permutation.py` | Exact one-sided permutation test of the trophic level of the taxa no longer reported |
| `figures/` | Figures 3, 5 and 6 and Supplementary Figure S1 (PRISMA flow diagram) as PNG |

Size classes were not assigned to taxa without length equations (see the limitations in the manuscript), so there is no Supplementary Table S3.

## Methods in brief

- Specimens: elasmobranch remains from the Usiminas sambaqui (Cabo Frio Island, Arraial do Cabo), curated in the "Casa de Pedra" collection of the Museu Nacional/UFRJ (MNUFRJ-ZA). The authors did not excavate the material.
- Identification: comparison with the UERJ reference collection and published criteria (Kozuch & Fitzgerald, 1989; Jiménez Cano, 2022; Prieto, 2023).
- Body length: species-specific or surrogate regressions of total length (TL) or fork length (FL) on CR. *Carcharhinus brevipinna* lengths use the *C. limbatus* equation of Killam (1989), TL = 63.2 + 16.7 CR.
- Size at birth and at maturity from Compagno (1984, 2001).
- NISP and MNI are not reported: the material could not be re-examined at the museum.

## Changes in this version (revision of December 2026)

1. **Corrected data link.** The DOI given in the submitted manuscript (10.5281/zenodo.15820620) belonged to an unrelated record. The correct record is the concept DOI above.
2. **Vertebral data.** The previous version of the Zenodo table listed 33 centra. The revised analysis uses 126 measured centra (109 of *C. brevipinna*), as in the authors' measurement table.
3. **Exclusion.** One posterior *C. brevipinna* centrum (CR = 17.1 mm; 348.8 cm TL) was excluded because it exceeds the maximum size reported for the species (278 cm TL; Compagno, 1984) by more than 70 cm.
4. **Large estimates retained.** Five *C. brevipinna* estimates (285.3–308.7 cm TL) exceed the species maximum by a smaller margin. They were retained and suggest individuals larger than those recorded in the literature; as regression estimates they are approximate.
5. **Size at maturity checked against Compagno.** *C. carcharias* females 400–500 cm TL (previously 450–500); *C. brevipinna* males 159–203 and females 170–200 cm TL; *Sphyrna* centra (99.8–105.0 cm FL) are juveniles if *S. zygaena* or *S. mokarran* and cannot be assessed for *S. lewini*.
6. **Ontogenetic classes.** The neonate/juvenile/subadult/adult labels of the previous version were replaced by comparison with published size at birth and at maturity.

## Changes in version 5 (December 2026)

1. **Literature review re-run** (10 December 2026) in Web of Science, SciELO and Google Scholar and restricted to the Região dos Lagos: 958 records, 26 studies included (Supplementary Figure S1, Table S2).
2. **Table 1 updated:** seven extant archaeological taxa are still reported; five (*Carcharias taurus*, *Carcharodon carcharias*, *Lamna nasus*, *Sphyrna zygaena*, *Pristis* sp.) are not.
3. **Trophic levels** (Table S4) and permutation test: mean TrL 4.32 (archaeological) vs 3.96 (contemporary); taxa no longer reported, mean 4.43, p = 0.11 (792 subsets).
4. **Figure 6 final:** exact FL–TL conversion for *C. carcharias* (Kohler et al., 1996).

## Use of generative AI

Claude (Anthropic) was used during the revision to revise the text, edit the English, check and format references, assemble Figure 3 from published photographs and plot Figures 5 and 6 from the authors' measurements. No data, measurements, identifications or specimen images were generated by the tool.

## Licence

Data and figures: CC BY 4.0. Code: MIT. Photographs in Figure 3 are from Lopes et al. (2016), PLOS ONE 11, e0154476 (https://doi.org/10.1371/journal.pone.0154476), CC BY 4.0.
