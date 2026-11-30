# Level and Pattern in Transferred County Wheat Yield Models: Weather Features, Training Labels and a Training-Mean Baseline Across Three North China Regions

**Yucheng Peng 1, Yangyi Liang 1, Xiaotong Shang 1, Xihao Lin 1 and Shan Jiang 2,***

1 College of Future Technology, China Agricultural University, Beijing 100193, China
2 National Nanfan Research Institute, Chinese Academy of Agricultural Sciences, Sanya 572000, China

Corresponding author: Shan Jiang

Corresponding affiliation: National Nanfan Research Institute, Chinese Academy of Agricultural Sciences, Sanya 572000, China

Correspondence email: jiangshan.bio@gmail.com (ORCID: 0000-0002-2822-831X)


---

## Abstract

Mean absolute error (MAE) in county wheat yield forecasts reflects both regional yield level and variation among county-years. We evaluated these components separately using official statistics for 2017 to 2021 from four North China Plain prefectures and six weather features computed from NASA POWER data through 30 April. A training mean, ridge regression and a random forest were fitted separately to statistical and satellite-derived yield labels. Both sets of predictions were evaluated against held-out official statistics. With statistical labels, ridge beat the training mean on forward-year folds (426.9 versus 496.0 kg/ha). The training mean led when both region and year were held out. In Zhoukou, ridge lowered MAE from 920.4 to 380.2 kg/ha despite a negative Pearson correlation with observed county-year yields (r = -0.79). Its advantage disappeared after re-centring. In Pingdingshan, the satellite-trained random forest had the highest MAE and a positive correlation (r = 0.92, six county-years) sensitive to one low-yielding observation. Across 20 model comparisons, the MAE advantage changed sign after re-centring in eight. County-scale transfer evaluations should report regional level and county-year pattern separately and include a training-mean baseline.

**Keywords:** winter wheat; county yield; transfer validation; training-mean baseline; yield label source; level and pattern decomposition

---

## 1. Introduction

Weather helps explain variation in crop yields [1,2] and is widely used in yield prediction models [3]. Official statistics supply county-level labels. Satellite retrievals supply spatially resolved estimates for documented wheat pixels [4], while annual crop-area maps describe the distribution of cultivated area [5]. In the North China Plain, studies have combined crop growth models with remote sensing or machine learning to forecast wheat yield [6,7]. CY-Bench provides a public benchmark for crop yield forecasts at subnational scales [8].

Most of these studies report accuracy metrics that pool all errors. Mean absolute error and root mean squared error do not separate a model that estimates the regional yield level from one that ranks counties within the region. The two come apart when a model is applied to a new region, because yield levels differ strongly between regions and much less within them. A model can lower pooled MAE by shifting its predictions toward the new region's level while knowing nothing about which counties yield more, and a model with the right ranking can be penalised for a poor level.

Spatial and temporal splits can be designed to test transfer beyond neighbouring counties or years [9,10]. Studies of map assessment also distinguish predictive transfer from estimating the accuracy of a finished map [11,12]. We use the training mean to test whether weather features improve on a constant predictor. Yan et al. [13] discuss standardising benchmarks for plant genomic prediction. Here, the comparisons use common cohorts, reported baselines and fixed validation folds.

Using official county-year statistics of winter wheat in the North China Plain, we ask three questions. Under blocked validation, do weather features add skill over a training-mean predictor, and does the answer depend on the training-label source? When a model transfers to a region absent from training, is its error a level error or a pattern error? How consistent are model rankings from pooled MAE with those from the de-levelled comparison? Section 2 describes the data, estimators and validation design. Sections 3 and 4 report the results and discuss their implications.

---

## 2. Materials and Methods

### 2.1. Study regions and statistical yields

The development panel covers 18 county-level units in Shijiazhuang prefecture (Hebei, 12 units), Tai'an prefecture (Shandong, 5 units after exclusion of Taishan district) and the Fangshan district of Beijing (one unit, used only for a coverage diagnosis), with harvest years 2017 to 2021. The external tests use 5 county-level units in Pingdingshan prefecture (Henan) and 8 in Zhoukou prefecture (Henan). All are within the winter wheat zone of the North China Plain.

Statistical yield was computed as official wheat production divided by sown area for each county-year and stored in kg/ha. Shijiazhuang reports winter wheat explicitly; Tai'an and the Henan prefectures report wheat under a summer-harvest heading, and the autumn-sown season was confirmed from the yearbook tables and local evidence. Each record keeps the yearbook edition, table number, page and source URL. County polygons were taken from a single geoBoundaries ADM3 snapshot; polygons with the same romanised name in other provinces were excluded by requiring the polygon centroid to fall inside the prefecture bounding box. Three units were excluded before pairing. Taishan district's yearbook area refers to a scenic zone that does not match the polygon. Chuanhui district and Huaiyang changed administrative status during the study period.

### 2.2. Satellite-derived yields

County yields from the ChinaWheatYield30m product [4] for 2016 to 2021 were computed as the area-weighted mean of valid positive 30 m pixels inside the county polygon. The ratio of positive-pixel area to reported sown area was recorded for every county-year. The ratio describes spatial support. Assessing map accuracy requires separate evidence. The primary analysis required the ratio to lie between 2/3 and 1.5; a strict interval of 0.80 to 1.25 and an unscreened set were retained as sensitivity analyses. Fangshan 2021 had a ratio of about 0.02 and was therefore never eligible.

### 2.3. Weather features

Daily NASA POWER data (MERRA-2) at the centroid of each county bounding box were summarised over the window 1 October of the preceding year to 30 April of the harvest year [14]. Six features were computed with fixed calendar windows: growing degree days above 0 °C for October to November, days with minimum temperature below -5 °C for December to February, cumulative precipitation for the same winter months, growing degree days above 0 °C for March to April, cumulative precipitation for March to April, and the number of April days with maximum temperature of at least 25 °C. No yield, area, yearbook or coordinate variable entered the feature set. The source response for every county was stored with its SHA-256 hash. The weather series are coarse: the 18 development units share 9 distinct daily series (6 in Hebei, 3 in Shandong), and the 8 Zhoukou counties share 7.

### 2.4. Rules fixed before pairing

The following were fixed before any paired result was produced and are recorded in the frozen design file. The primary sample is the Shijiazhuang and Tai'an county-year intersection for 2017 to 2021 passing the primary coverage screen. Three validation schemes are used: leave-region, with each prefecture in turn held out; forward-year, with the years 2019, 2020 and 2021 each predicted from earlier years only; and joint region-and-future holdout, with each prefecture in turn held out for each of those years using only earlier years from the other prefecture. Every fold contains at least two harvest years in training. Random splits and the held-out region's own labels are never used in training. County-year membership is identical for the two label arms.

### 2.5. External tests

Pingdingshan county-years were paired for 2019 to 2021 and Zhoukou for the same years, using the same yearbook, polygon, coverage and weather rules. Each external test year was predicted from all earlier development-panel years. Training membership did not change when the external coverage rule changed. The Pingdingshan primary set has 6 county-years and the Zhoukou primary set 19 (5 in 2019, 7 in 2020 and 7 in 2021).

### 2.6. Estimators

Three estimators were used without tuning: the mean of the training labels, ridge regression with within-fold standardisation and a regularisation constant of 1, and a random forest with 200 trees, a minimum of two training rows per terminal leaf and random seed 42. Each estimator was trained twice, once on statistical labels and once on satellite-derived labels, and both were scored against the same held-out statistical yields. Model parameters were not adjusted after seeing any result.

### 2.7. Metrics and decomposition

We report MAE in kg/ha as the primary metric, with root mean squared error and signed bias. For the external tests the paired MAE difference between two arms was recomputed after omitting one harvest year, one county or one weather series at a time, with predictions held fixed.

Each model's predictions were then decomposed into a level component and a pattern component. The level error is the difference between the mean prediction and the mean observation over the test set. The pattern component is the prediction after subtracting its mean. We quantify pattern agreement using Pearson correlation across test county-years. A positive value indicates linear agreement and can occur even when some county-years are misordered. We also compute MAE after re-centring the model and the baseline to the observed test mean, which removes the effect of differences in mean bias. Significance of the correlation was assessed by 20,000 permutations of the observed values and 5,000 bootstrap resamples for a 95% interval.

### 2.8. Reproducibility

Yearbook sources, paired county-years, frozen cohorts, fold membership, all out-of-fold predictions and the scripts are in the repository. Source rasters come from Zenodo and weather from NASA POWER and are checked against recorded hashes. Table 5 identifies the ledgers used for the reported results. The six-year raster comparison can be rerun with the source rasters and the W37 script identified there.

---

## 3. Results

### 3.1. Paired sample and coverage

Of the 94 county-years paired in the development panel, 79 passed the primary coverage screen (56 in Hebei and 23 in Shandong), 60 passed the strict screen and 85 were unscreened. In the Zhoukou candidates the coverage ratio ranged from 1.12 to 1.66, and 19 of 24 county-years passed the primary screen; Fugou county failed in all three years with a stable ratio of about 1.64, and Shangshui and Taikang failed marginally in 2019 (Figure 1).

### 3.2. Development panel: weather features beat the mean only forward in time

Table 1 gives MAE on the primary folds. In forward-year validation, ridge trained on statistical labels had the lowest error of the six arms (426.9 kg/ha over 45 test county-years) against a training-mean baseline of 496.0; the random forest reached 434.8. Trained on satellite labels, ridge was again the best of its arm (543.8) but worse than the statistical mean. Under leave-region validation the training mean was best for both label sources (473.6 and 563.6 kg/ha over 79 test county-years), and ridge with statistical labels rose to 810.8. Under the joint region-and-future holdout the training mean remained best (470.4 and 544.4 over 45 county-years); ridge reached 1663.9 with statistical labels because single folds extrapolated far outside the training range (Figure 2).

The best estimator thus depended on the validation scheme. It also depended on the coverage screen: under forward-year validation a different screen changed which estimator was best in the statistical arm, so that ranking is not stable.

**Table 1.** MAE (kg/ha) on the primary development folds. Test target is held-out statistical yield in every case.

| Scheme | Test county-years | Training label | Training mean | Ridge | Random forest |
|---|---|---|---|---|---|
| Forward-year | 45 | Statistics | 496.0 | 426.9 | 434.8 |
| Forward-year | 45 | Satellite | 603.2 | 543.8 | 636.4 |
| Leave-region | 79 | Statistics | 473.6 | 810.8 | 478.0 |
| Leave-region | 79 | Satellite | 563.6 | 1076.5 | 787.3 |
| Region and future year | 45 | Statistics | 470.4 | 1663.9 | 519.1 |
| Region and future year | 45 | Satellite | 544.4 | 1147.1 | 719.5 |

### 3.3. The level explains most of the development-panel error

Observed yields vary far more between county-years than the models' predictions. On the forward-year folds the standard deviation of observed yield was 593 kg/ha, against 196 for ridge predictions and 328 for random forest predictions (Table 2). A constant placed at the true mean of each test set would score 391 kg/ha, less than any fitted model. After re-centring predictions and baselines to the observed mean, the advantage of the statistical random forest fell from 61.1 to 7.7 kg/ha and that of ridge from 69.0 to -46.3. On the development folds only the forward-year random forest with statistical labels had a Pearson correlation with a permutation p below 0.05 (r = 0.32, p = 0.029), and its bootstrap interval crosses zero (-0.10 to 0.67).

**Table 2.** Level and pattern decomposition for the development folds, statistical-label arm.

| Scheme | Model | Raw advantage over mean | Pearson r | Permutation p | Advantage after re-centring | MAE of oracle constant |
|---|---|---|---|---|---|---|
| Forward-year | Ridge | 69.0 | 0.06 | 0.72 | -46.3 | 390.8 |
| Forward-year | Random forest | 61.1 | 0.32 | 0.03 | 7.7 | 390.8 |
| Leave-region | Ridge | -337.2 | -0.20 | 0.07 | -245.7 | 456.7 |
| Leave-region | Random forest | -4.5 | -0.04 | 0.73 | 13.0 | 456.7 |
| Region and future | Ridge | -1193.5 | -0.15 | 0.33 | -1478.4 | 390.8 |
| Region and future | Random forest | -48.7 | -0.12 | 0.43 | -30.3 | 390.8 |

### 3.4. Training-label source changes errors and rankings without a consistent direction

On the development folds the statistical-label arm had lower error than the satellite-label arm for every scheme and estimator. The external tests gave mixed results. In Pingdingshan the satellite-trained mean had lower MAE than the statistics-trained mean (891.7 versus 1022.2 kg/ha). In Zhoukou the satellite-trained random forest had the lowest MAE among the fitted satellite-label models (435.8 kg/ha). The statistics-trained ridge had the lowest MAE overall (380.2 kg/ha). Adding the mean difference between paired labels, computed from the training fold only, reduced the satellite-trained ridge error on the forward-year folds from 543.8 to 466.3 kg/ha. Part of the penalty of the satellite arm is therefore a level offset inherited from its labels.

### 3.5. Pingdingshan: the mean leads, yet one model ranks counties correctly

All four fitted models had a higher MAE than their own training mean in Pingdingshan (Table 3). On the six county-years of the primary set the excess ranged from 389 to 636 kg/ha and stayed positive when one harvest year, county or weather series at a time was omitted from the scoring. The satellite-trained random forest had a Pearson correlation of 0.92 across the six county-years (permutation p = 0.017; bootstrap 95% interval 0.43 to 0.999), the only significantly positive correlation among the external-test arms, although its MAE was the highest of all. After re-centring it was 102.6 kg/ha better than its baseline. Observed yields in Pingdingshan are heterogeneous (SD 757 kg/ha) and a constant set to the observed mean would still have an MAE of 628 kg/ha.

The correlation rests on one county-year. The six county-years share three weather series, and the random forest returned the same prediction (7020.2 kg/ha) for the three counties on one series, so there are only four distinct predictions. Lushan county in 2019 had the lowest observed yield (3930 kg/ha, 1861 kg/ha below the mean of the other five) and also the lowest prediction. Omitting it lowered the correlation to r = 0.52 (n = 5). The model therefore separated one low-yielding county from the rest; it did not reproduce a yield gradient across counties. On the unscreened set of nine county-years the correlation was r = 0.90 (p = 0.006), and the strict set has three county-years and cannot support a rank test.

**Table 3.** External tests on the pre-registered primary sets. Test target is held-out statistical yield in every case.

| Region | Training label | Model | n | MAE | Bias | Pearson r | Permutation p | Advantage after re-centring |
|---|---|---|---|---|---|---|---|---|
| Pingdingshan | Statistics | Mean | 6 | 1022.2 | -1022.2 | - | - | - |
| Pingdingshan | Statistics | Ridge | 6 | 1519.2 | -1519.2 | -0.14 | 0.77 | -45.7 |
| Pingdingshan | Statistics | Random forest | 6 | 1410.8 | -1410.8 | -0.20 | 0.77 | -27.3 |
| Pingdingshan | Satellite | Mean | 6 | 891.7 | -891.7 | - | - | - |
| Pingdingshan | Satellite | Ridge | 6 | 1490.6 | -1490.6 | -0.33 | 0.48 | -102.1 |
| Pingdingshan | Satellite | Random forest | 6 | 1528.1 | -1528.1 | 0.92 | 0.017 | 102.6 |
| Zhoukou | Statistics | Mean | 19 | 920.4 | -920.4 | - | - | - |
| Zhoukou | Statistics | Ridge | 19 | 380.2 | -380.2 | -0.79 | 0.0001 | -145.3 |
| Zhoukou | Statistics | Random forest | 19 | 655.3 | -655.3 | -0.60 | 0.009 | -12.4 |
| Zhoukou | Satellite | Mean | 19 | 1181.9 | -1181.9 | - | - | - |
| Zhoukou | Satellite | Ridge | 19 | 696.8 | -696.8 | -0.79 | 0.0001 | -124.6 |
| Zhoukou | Satellite | Random forest | 19 | 435.8 | -435.8 | 0.34 | 0.16 | 1.8 |

### 3.6. Zhoukou: a large apparent gain that is entirely a level effect

Statistical-label ridge reached 380.2 kg/ha in Zhoukou against a baseline of 920.4 (Table 3). The advantage of 540.2 kg/ha survived all 17 admissible group deletions, with a range from -620.1 to -424.4 kg/ha, and the satellite-trained random forest kept a 746.0 kg/ha advantage under the same procedure. Judged by MAE alone, both models transferred successfully.

The decomposition gives a different account. County yields in Zhoukou are nearly uniform: the standard deviation across the 19 test county-years was 33.9 kg/ha, so a constant at the observed mean would score 27.6 kg/ha. Ridge predictions varied much more (SD 156.1) and in the wrong direction, with a correlation to observed yield of -0.79 (permutation p = 0.0001, bootstrap interval -0.91 to -0.65). The sign did not depend on any single county-year: omitting one at a time gave r between -0.83 and -0.76. All 19 predictions were below observation, with a mean bias of -380.2 kg/ha and county means between -349.9 and -399.5. None of the 19 test county-years had all six weather features inside the training range.

The inverse order is a within-county, year-to-year effect. Observed county means in Zhoukou span only 7507 to 7543 kg/ha, and 16% of the observed variance lies between counties; the remaining 84% is variation between years within a county. County means are not ordered inversely (r = 0.21 across the seven counties). Removing county means from both series strengthens the inverse correlation to r = -0.88. The model reversed which year was the better one within a county, which is the component that weather features, varying mainly from year to year, would be expected to capture.

The gain came from the regional mean alone. Ridge moved it from the training mean of 6603.8 to 7144.0 kg/ha, closer to the observed 7524.3, by extrapolating along its linear coefficients. Re-centring the predictions to the observed level turned the 540.2 kg/ha advantage into a 145.3 kg/ha deficit (Figure 3). The satellite-trained random forest behaved differently: its predictions varied little (SD 18.5), its Pearson correlation was positive but not significant (r = 0.34), and re-centring left it 1.8 kg/ha better than its baseline.

### 3.7. Control for shared weather inputs

The satellite product uses temperature and precipitation from months that overlap our weather features. Dropping the two precipitation features from both training and test sets changed the satellite-trained random forest MAE in Zhoukou from 435.8 to 408.9 kg/ha and the statistical-label ridge from 380.2 to 384.5. Shared precipitation inputs do not explain the Zhoukou result. Shared temperature inputs remain untested, and the product's county-year calibration overlap cannot be checked because no calibration ledger is published.

### 3.8. Agreement between raw and de-levelled rankings

Figure 4 compares Pearson correlations and their bootstrap intervals. Across the 20 fitted model arms, the sign of the raw MAE advantage and the sign of the advantage after re-centring agreed in 12 cases and disagreed in 8 (Table 4). The disagreements were of both kinds. Five arms had a raw advantage that disappeared or reversed after re-centring, including both Zhoukou ridge arms and the forward-year ridge arm on the development folds. Three arms moved from a raw disadvantage to an advantage after re-centring. They were the satellite-trained random forest in Pingdingshan and both random forests under leave-region validation.

**Table 4.** Sign agreement between raw MAE advantage and de-levelled advantage across the 20 fitted arms.

| Pattern | Number of arms | Examples |
|---|---|---|
| Raw positive, de-levelled positive | 2 | Forward-year random forest, statistics (+61.1 to +7.7); Zhoukou random forest, satellite (+746.0 to +1.8) |
| Raw positive, de-levelled negative | 5 | Zhoukou ridge, statistics (+540.2 to -145.3) |
| Raw negative, de-levelled positive | 3 | Pingdingshan random forest, satellite (-636.4 to +102.6) |
| Raw negative, de-levelled negative | 10 | Joint holdout ridge, satellite (-602.7 to -420.0) |

### 3.9. Six-year consistency of the satellite product

Grid-level yields of the satellite product over 234 cells in the Pinggu district, extracted with the same window for 2016 to 2021, agreed between some years and not others. Across the 15 year pairs, each with 15 to 22 overlapping cells, the Pearson correlation ranged from -0.58 (2017 with 2018) to 0.95 (2016 with 2021), with a mean of 0.25. The lowest annual mean reported for the satellite product was 5.01 t/ha in 2018. The annual means and pairwise correlations describe variability in the retrieval. Establishing the cause of the 2018 drop would require independent observations.

---

## 4. Discussion

### 4.1. Pooled MAE does not identify transferable skill

Our main result concerns measurement. Across three regions and two label arms, the ranking of models by pooled MAE changed once the level was removed. A linear model that ordered county-years inversely reduced MAE in Zhoukou because its extrapolation happened to raise the regional mean toward the observed value. A random forest whose predictions correlated with observed county-year yields at r = 0.92 had the highest MAE in the Pingdingshan test and substantially underestimated the mean yield. An evaluation that reports pooled error alone misjudges both.

Every transferred model should therefore be reported with two numbers: the level error, which a regional yield survey can correct after the season, and the within-region pattern agreement, which is what a county-scale map depends on. The pattern agreement can be compared with that of the training mean after both are re-centred, and we suggest reporting this de-levelled comparison next to the raw one.

### 4.2. When weather features help

Weather features added skill over the training mean only when the test years were later than the training years within the same prefectures, and only with statistical labels. Once a whole prefecture was held out, with or without a year shift, the mean was better. The number of independent weather series is consistent with this: 9 series for 18 development units, so leave-region folds test whether a model fitted on six Hebei series transfers to three Shandong series. Under those conditions the fitted models mostly reproduced the training level.

Among the external-test models, the only significantly positive correlation came from the satellite-trained random forest in Pingdingshan. The finding rests on six county-years from three weather series, a bootstrap interval of 0.43 to 0.999, a single model arm and, as Section 3.5 shows, one county-year that drives the correlation. We report it as a hypothesis. A satellite training label supplies many more spatial units than yearbooks do, and a flexible estimator may learn within-region contrasts from it that a linear model cannot, but our data do not distinguish that from the model having identified one county with a different weather series. Testing this requires an external panel with more counties, more weather series and more regions.

### 4.3. Training-label source

The satellite-label arm had higher MAE in every matched development comparison. In the external tests, it had lower MAE in two Pingdingshan comparisons and one Zhoukou comparison. An offset correction that uses training-fold information only recovered part of the development penalty, which suggests that the two labels differ mainly in level. The product is also calibrated against statistical data, and a county-year calibration ledger is not published, so the independence of satellite labels from the held-out statistical target cannot be fully established. Where satellite labels are attractive for their coverage, a paired comparison on a common statistical target of the kind made here is the minimum check.

### 4.4. Relation to target-construction effects

The two findings are connected. A pooled error metric rewards a model for approaching the regional yield level, and a model-derived target supplies that level through its own construction. When a yield map or a process-model output serves both to train and to evaluate a model, the level is shared and the pooled score is high before any county is ranked. We evaluated both label arms on held-out official statistics using the same blocked folds and a training-mean baseline. Any overlap between the satellite product calibration and the official test series remains unknown. The external tests yielded one significantly positive correlation, in Pingdingshan. Re-centring showed which MAE advantages depended on the regional mean.

### 4.5. Limitations

The external evidence covers two prefectures of one province. The Pingdingshan primary set has six county-years from five counties on three weather series, two of the county-years from Yexian in successive years, and its Pearson correlation falls to 0.52 when the lowest-yielding county-year is omitted. The Zhoukou set has 19 county-years on seven weather series and no county-year inside the training range of the weather features. Weather series are too coarse to resolve within-county exposure, and county centroids of bounding boxes are not representative of cropped area. Administrative statistics and the satellite product describe different spatial supports. The six features use fixed calendar windows rather than observed phenology. Real-time availability of the same data version by 30 April was not verified. Gao et al. [15] describe a national dataset of agrometeorological station yields. We did not obtain site-level observations for an independent comparison. With a sample of this size, Pearson correlations and their intervals should be read as indicative.

---

## 5. Conclusions

Under blocked validation on official county-year statistics of North China winter wheat, six weather features and three fixed estimators, we found the following. Weather features beat a training-mean baseline only in forward-year validation within the same prefectures. Under leave-region and joint holdout the mean was best. In Zhoukou, ridge reduced MAE by moving the predicted regional mean closer to the observed mean. The predictions were negatively correlated with observed yields within counties (r = -0.88 after removing county means). In Pingdingshan, the satellite-trained random forest had the highest MAE and a positive correlation (r = 0.92 across six county-years) that was sensitive to one observation. Raw and de-levelled advantage agreed in sign for 12 of the 20 fitted model arms. We recommend that county-scale transfer studies report level error and within-region pattern agreement separately, retain the training-mean baseline, and run a paired label-source comparison on a common statistical target before adopting satellite-derived training labels.

---

---

## Declarations

Codex and Humanizer assisted with language editing in this revision. Funding, author contributions and competing-interest statements are pending author confirmation.

## Data Availability Statement

Yearbook tables were obtained from the statistics bureaus of Shijiazhuang, Tai'an, Pingdingshan and Zhoukou; every record carries the edition, table, page and URL. County boundaries are the geoBoundaries CHN ADM3 snapshot (snapshot 1c423398df24). Satellite yields are from the ChinaWheatYield30m dataset for 2016 to 2021 [16]. Weather data are from the NASA POWER daily API (MERRA-2), with request URLs and SHA-256 hashes of every response stored. Frozen cohorts, fold membership, out-of-fold predictions and all scripts are in the project repository.

---

## Figure Captions

**Figure 1.** Zhoukou external-test counties and the coverage screen. (a) County boundaries within Zhoukou prefecture; a county is drawn in green when it passed the primary coverage screen in all three years and in red otherwise. (b) Ratio of positive satellite-pixel area to yearbook sown area for each of the 24 candidate county-years; dotted lines mark the primary interval (2/3 to 1.5) and the solid line a ratio of one.

**Figure 2.** Label-source swap on the frozen development panel. MAE of the training mean, ridge and random forest under (a) forward-year, (b) leave-region and (c) joint region-and-future holdout. Solid bars are models trained on statistical labels, hatched bars models trained on satellite labels; the test target is held-out statistical yield in every case.

**Figure 3.** Level and pattern in the Zhoukou external test (n = 19). (a) Observed statistical yield against prediction for statistical-label ridge, with the fitted trend line, the observed regional mean and the training mean; the model under-predicts every county-year and orders the county-years inversely to observed yield. (b) MAE before and after re-centring predictions and baselines to the observed mean, for all four fitted arms; the oracle constant is shown for reference.

**Figure 4.** Within-region Pearson correlation of predictions with observed yield for the 20 fitted arms, with bootstrap 95% intervals. Filled markers indicate a permutation p-value below 0.05 and an interval that excludes zero. The vertical line marks zero correlation.

**Figure 5.** Six-year consistency of the satellite product in Pinggu district. Pearson correlation of grid-level satellite yield between each pair of years, 2016 to 2021 (n = 15 to 22 grids per pair).

---

**Table 5.** Source ledgers for the reported analyses.

| Section | Ledger file |
|---|---|
| 3.1 | w44_frozen_design.md; w53_zhoukou_coverage.csv |
| 3.2, Table 1 | w45_primary_metrics.csv |
| Table 3 (Pingdingshan rows) | w56_level_pattern_decomposition_preregistered.csv (pre-registered primary set, n = 6) |
| 3.3, Table 2 | w54_level_pattern_decomposition_all_sites.csv; w54_pattern_permutation_tests.csv |
| 3.4 | w45_primary_metrics.csv; w46_offset_diagnostic.csv |
| 3.5, 3.6, Table 3 | w49_pds_primary_metrics.csv; w53_zhoukou_external_scores.csv; w54_zhoukou_decomposition.json |
| 3.6 deletions | w54_zhoukou_deletion_ranges.csv; w54_zhoukou_county_bias.csv |
| 3.5 leverage; 3.6 within-county | w56_pds_leverage.json; w56_zhoukou_leverage.json; w56_zhoukou_variance_decomposition.json; w56_pds_by_set.csv; w56_pds_primary_bootstrap.json |
| 3.7 | w53_r6_control_arm.json |
| 3.8, Table 4 | w56_level_pattern_decomposition_preregistered.csv |
| 3.9 | Figure 5 and src/s2_model_validation/w37_sixyear_matrix.py. The original row-level outputs are needed to verify the reported pair statistics. |

---

## References

1. Lobell, D.B.; Roberts, M.J.; Schlenker, W.; Braun, N.; Little, B.B.; Rejesus, R.M.; Hammer, G.L. Greater Sensitivity to Drought Accompanies Maize Yield Increase in the U.S. Midwest. *Science* 2014, 344(6183), 516-519. https://doi.org/10.1126/science.1251423
2. Ray, D.K.; Gerber, J.S.; MacDonald, G.K.; West, P.C. Climate variation explains a third of global crop yield variability. *Nat. Commun.* 2015, 6, 5989. https://doi.org/10.1038/ncomms6989
3. van Klompenburg, T.; Kassahun, A.; Catal, C. Crop yield prediction using machine learning: A systematic literature review. *Comput. Electron. Agric.* 2020, 177, 105709. https://doi.org/10.1016/j.compag.2020.105709
4. Zhao, Y.; Han, S.; Zheng, J.; Xue, H.; Li, Z.; Meng, Y.; Li, X.; Yang, X.; Li, Z.; Cai, S.; Yang, G. ChinaWheatYield30m: a 30 m annual winter wheat yield dataset from 2016 to 2021 in China. *Earth Syst. Sci. Data* 2023, 15(9), 4047-4063. https://doi.org/10.5194/essd-15-4047-2023
5. Li, X.; Yu, L.; Du, Z.; Liu, X. Crop Statistic to Annual Map: Tracking spatiotemporal dynamics of crop-specific areas through machine learning and statistics disaggregating. *Sci. Data* 2025, 12(1), 1249. https://doi.org/10.1038/s41597-025-05572-x
6. Zhang, G.; Quan, L.; Zhao, Y. Integrating multi-source remote sensing and crop growth model for phenology-driven wheat yield prediction in the North China Plain. *J. Sci. Food Agric.* 2026, 106(15), 9468-9478. https://doi.org/10.1002/jsfa.70947
7. Zhao, Y.; Xiao, D.; Bai, H.; Tang, J.; Liu, D.L.; Qi, Y.; Shen, Y. The Prediction of Wheat Yield in the North China Plain by Coupling Crop Model with Machine Learning Algorithms. *Agriculture* 2023, 13(1), 99. https://doi.org/10.3390/agriculture13010099
8. Kallenberg, M.; Paudel, D.; Ofori-Ampofo, S.; Baja, H.; van Bree, R.; Potze, A.; Poudel, P.; Saleh, A.; Anderson, W.; von Bloh, M.; Castellano, A.; Ennaji, O.; Hamed, R.; Laudien, R.; Lee, D.; Luna, I.; Masiliūnas, D.; Meroni, M.; Mutuku, J.M.; Mkuhlani, S.; Richetti, J.; Ruane, A.C.; Sahajpal, R.; Shuai, G.; Sitokonstantinou, V.; Nóia-Júnior, R.D.S.; Srivastava, A.K.; Strong, R.; Sweet, L.; Vojnović, P.; de Wit, A.; Zachow, M.; Athanasiadis, I.N. CY-Bench: a comprehensive benchmark dataset for sub-national crop yield forecasting. *Earth Syst. Sci. Data* 2026, 18(6), 3997-4018. https://doi.org/10.5194/essd-18-3997-2026
9. Roberts, D.R.; Bahn, V.; Ciuti, S.; Boyce, M.S.; Elith, J.; Guillera‐Arroita, G.; Hauenstein, S.; Lahoz‐Monfort, J.J.; Schröder, B.; Thuiller, W.; Warton, D.I.; Wintle, B.A.; Hartig, F.; Dormann, C.F. Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure. *Ecography* 2017, 40(8), 913-929. https://doi.org/10.1111/ecog.02881
10. Ploton, P.; Mortier, F.; Réjou-Méchain, M.; Barbier, N.; Picard, N.; Rossi, V.; Dormann, C.; Cornu, G.; Viennois, G.; Bayol, N.; Lyapustin, A.; Gourlet-Fleury, S.; Pélissier, R. Spatial validation reveals poor predictive performance of large-scale ecological mapping models. *Nat. Commun.* 2020, 11(1), 4540. https://doi.org/10.1038/s41467-020-18321-y
11. Meyer, H.; Pebesma, E. Machine learning-based global maps of ecological variables and the challenge of assessing them. *Nat. Commun.* 2022, 13(1), 2208. https://doi.org/10.1038/s41467-022-29838-9
12. Wadoux, A.M.J.-C.; Heuvelink, G.B.M.; de Bruin, S.; Brus, D.J. Spatial cross-validation is not the right way to evaluate map accuracy. *Ecol. Model.* 2021, 457, 109692. https://doi.org/10.1016/j.ecolmodel.2021.109692
13. Yan, M.; Wang, W.; Zhang, Y.; Guo, H.; Xue, Z.; Wang, X.; Yan, J. Standardizing Benchmarks for Plant Genomic Prediction. *Agronomy* 2026, 16(12), 1131. https://doi.org/10.3390/agronomy16121131
14. NASA Langley Research Center. Prediction of Worldwide Energy Resources (POWER): Daily API. Available online: https://power.larc.nasa.gov/docs/services/api/temporal/daily/ (accessed on 29 November 2026).
15. Gao, J.; Liao, J.; Liu, Y.-Y. Development of Crop Yield Dataset for China from 1981 to 2022. *Chin. J. Agrometeorol.* 2026, 47(3), 456-472. https://doi.org/10.3969/j.issn.1000-6362.2026.03.012
16. Zhao, Y.; Han, S.; Zheng, J.; Xue, H.; Li, Z.; Meng, Y.; Li, X.; Yang, X.; Li, Z.; Cai, S.; Yang, G. ChinaWheatYield30m: A 30-m annual winter wheat yield dataset from 2016 to 2021 in China [Dataset]. Zenodo, 2022. https://doi.org/10.5281/zenodo.7360753
