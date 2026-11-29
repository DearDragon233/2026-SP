# Agronomy submission package audit

Rechecked on 29 November 2026 after upstream commit 3c437e5. The [submission PDF](Manuscript_Agronomy_format.pdf) and its [Markdown source](Manuscript_source.md) contain 16 references. Fifteen have verified DOIs. The NASA POWER API documentation is cited by its official URL. References are numbered by first appearance, following the [Agronomy author instructions](https://www.mdpi.com/journal/agronomy/instructions).

| Final number | Verification and correction | Source |
|---|---|---|
| 1 | Confirmed title, author order, year and pages. Added the issue and DOI. | [Science](https://doi.org/10.1126/science.1251423) |
| 2 | Confirmed all four authors, title and article number. Added the DOI. | [Nature Communications](https://www.nature.com/articles/ncomms6989) |
| 3 | Confirmed title, authors and article number. Added the DOI. | [Publisher record](https://doi.org/10.1016/j.compag.2020.105709) |
| 4 | Restored the full title and 11 authors, starting with Yu Zhao. | [Earth System Science Data](https://essd.copernicus.org/articles/15/4047/2023/) |
| 5 | Restored the title prefix, volume and article number. The paper describes crop area, which the manuscript now distinguishes from yield retrievals. | [Scientific Data](https://www.nature.com/articles/s41597-025-05572-x) |
| 6 | Confirmed 2026, volume 106 and pages 9468–9478. Expanded the three-author list. | [Wiley](https://doi.org/10.1002/jsfa.70947) |
| 7 | Restored the full title and author list. The publisher cites the article as 2023, although it appeared online in 2022. | [Agriculture](https://www.mdpi.com/2077-0472/13/1/99) |
| 8 | Confirmed the journal version and expanded the author list in publisher order. | [Earth System Science Data](https://essd.copernicus.org/articles/18/3997/2026/) |
| 9 | Confirmed publication details and expanded the author list. | [Ecography](https://doi.org/10.1111/ecog.02881) |
| 10 | Restored author diacritics and expanded the author list. | [Nature Communications](https://www.nature.com/articles/s41467-020-18321-y) |
| 11 | Confirmed title, two authors and article number. Added the DOI. | [Nature Communications](https://www.nature.com/articles/s41467-022-29838-9) |
| 12 | Corrected the bibliographic locator to volume 457, article 109692. Clarified the distinction between validation for transfer and accuracy assessment of a finished map. | [Ecological Modelling](https://www.sciencedirect.com/science/article/pii/S0304380021002489) |
| 13 | Confirmed title, author order, year and article number. The paper concerns plant genomic prediction. | [Agronomy](https://www.mdpi.com/2073-4395/16/12/1131) |
| 14 | Verified the daily API documentation. | [NASA POWER](https://power.larc.nasa.gov/docs/services/api/temporal/daily/) |
| 15 | Confirmed the DOI, title, author order, issue and pages in the journal's issue listing and PDF. | [Chinese Journal of Agrometeorology](https://zgnyqx.ieda.org.cn/EN/volumn/volumn_1473.shtml) |
| 16 | Moved the existing dataset DOI into a numbered reference with the registered title, creators and 2022 release year. | [Zenodo](https://zenodo.org/records/7360753) |

The previous reference 12, attributed to Raudaschl et al., was removed after DOI, title and author searches did not locate a matching publication. The training-mean baseline is described as part of this study's design.

## Data availability

The [file manifest](Data_manifest.csv) includes 53 files available from the [upstream data-v1 release](https://github.com/DearDragon233/2026-SP/releases/tag/data-v1). File sizes and published SHA-256 digests match the manifest. Seven listed files are tracked on the branch and match their recorded checksums. The location of the nitrogen raster is marked unverified. These entries cover the repository's source-data inventory. Table 5 in the manuscript identifies the evidence used for this paper.

The original W37 pairwise and grid-level results are absent from the checked-in files. [Figure 5](Figures/Figure5_sixyear_matrix.png) preserves the plotted correlations, and the [W37 script](../../src/s2_model_validation/w37_sixyear_matrix.py) identifies the inputs needed to rerun the comparison. The manuscript labels the reported numbers as retrieval results. Funding, contributions and competing-interest declarations still require author confirmation.

## Author details

The corresponding author, corresponding affiliation and correspondence email remain placeholders for author confirmation. Author affiliations also remain to be confirmed. The title page retains the supplied individual author email addresses and ORCIDs.
