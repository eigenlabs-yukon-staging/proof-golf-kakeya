# Outline of the protected paper

One row per result: its unit id (the paper's own label), printed number, blocks, printed lines at the standard format, and the units whose text refers to it. `python3 checkers/kakeya.py show <unit or block>` prints the text.

| unit | printed as | blocks | lines | pages | referred to by |
|---|---|---|---|---|---|
| `kakeyaSetThm` | Theorem 1.1 | b0003..b0003 (1) | 2.0 | 0.04 | `frame:1` |
| `maximalFnBdpThm` | Theorem 1.2 | b0005..b0005 (1) | 8.8 | 0.16 | `frame:1`, `frame:1.1`, `frame:1.2`, `frame:1.3` |
| `equivDE` | Proposition 1.6 | b0030..b0287 (3) | 18.0 | 0.33 | `cDAndcEAreTrue`, `frame:1.3`, `frame:6` |
| `improvingProp` | Proposition 1.7 | b0032..b0702 (2) | 12.2 | 0.23 | `cDAndcEAreTrue`, `frame:1.3`, `frame:10`, `frame:11`, `frame:7` |
| `WolffHairbrush` | Proposition 1.8 | b0035..b0761 (3) | 38.2 | 0.71 | `cDAndcEAreTrue`, `frame:1.3`, `frame:B` |
| `cDAndcEAreTrue` | Theorem 1.9 | b0037..b0039 (3) | 11.5 | 0.21 | `frame:1.3` |
| `maximalFnCor` | Corollary 1.10 | b0041..b0041 (1) | 6.8 | 0.12 | `frame:1.3` |
| `factoringConvexSetsProp` | Proposition 4.6 | b0076..b0099 (20) | 156.8 | 2.90 | `WiderGrainsSmallCKT`, `aLLbProp`, `frame:4.2`, `frame:5`, `refinedInductionOnScaleProp`, `tubeTricotProp`, `weakerPropEquivDE` |
| `graphRefinementLemma` | Lemma 4.7 | b0079..b0079 (1) | 3.0 | 0.06 | `factoringConvexSetsProp`, `frame:4.2` |
| `slabWolffFactoring` | Proposition 4.8 | b0102..b0120 (6) | 49.8 | 0.92 | `WiderGrainsSmallCKT`, `bigVolOrFactorFrostmanSlabLem`, `frame:4.3`, `frame:5.2`, `frame:7.2` |
| `ellipsoidLem` | Lemma 4.9 | b0104..b0106 (3) | 8.5 | 0.16 | `cordobaLem`, `findingSlabsLem`, `frame:4.3`, `frostmanSlabTransitiveUnderCovers` |
| `findingSlabsLem` | Lemma 4.10 | b0108..b0114 (7) | 74.2 | 1.38 | `frame:4.3`, `slabWolffFactoring` |
| `frostmanSlabTransitiveUnderCovers` | Lemma 4.11 | b0123..b0131 (9) | 54.0 | 1.00 | `PropALLbPropGen` |
| `KTWSubMultiplicativeTubes` | Lemma 4.12 | b0133..b0135 (3) | 32.2 | 0.60 | `bigVolumeOrKatzTaoAllScales`, `factorizationProp` |
| `aLLbProp` | Proposition 5.1 | b0138..b0238 (19) | 140.0 | 2.59 | `PropALLbPropGen`, `frame:5`, `frame:5.3`, `frame:6`, `tubeTricotProp`, `weakerPropEquivDE` |
| `PropALLbPropGen` | Proposition 5.2 | b0141..b0244 (6) | 47.8 | 0.88 | `frame:5`, `frame:5.4`, `refinedInductionOnScaleProp` |
| `cordobaLem` | Lemma 5.7 | b0157..b0158 (2) | 29.5 | 0.55 | `OnePrismWithTangentPlanes`, `aLLbProp`, `bigVolOrFactorFrostmanSlabLem`, `frame:5.1` |
| `everySetHasARegularShadingLem` | Lemma 5.9 | b0164..b0164 (1) | 3.0 | 0.06 | `OnePrismWithTangentPlanes`, `WiderGrainsSmallCKT`, `bigVolOrFactorFrostmanSlabLem`, `frame:5.2`, `squareGrainsGetLonger` |
| `OnePrismWithTangentPlanes` | Lemma 5.10 | b0166..b0177 (10) | 81.5 | 1.51 | `WiderGrainsSmallCKT`, `frame:5.1`, `squareGrainsGetLonger` |
| `prismsWithTangentPlanes` | Corollary 5.13 | b0181..b0181 (1) | 7.8 | 0.14 | `EiffF`, `OnePrismWithTangentPlanes`, `frame:5.1`, `frame:5.2` |
| `EiffF` | Proposition 5.14 | b0184..b0218 (24) | 134.0 | 2.48 | `aLLbProp`, `equivDE`, `frame:5.2`, `inflateTubesToSlabsLem` |
| `isolatePrismsBroad` | Lemma 5.15 | b0191..b0194 (2) | 21.5 | 0.40 | `EiffF`, `frame:5.2` |
| `inflateTubesToSlabsLem` | Lemma 5.17 | b0247..b0250 (3) | 49.2 | 0.91 | `bigVolOrFactorFrostmanSlabLem`, `frame:5.5`, `frame:7.2` |
| `corOfInflateTubesToSlabsLem` | Corollary 5.19 | b0252..b0252 (1) | 9.8 | 0.18 | `WiderGrainsSmallCKT`, `squareGrainsGetLonger` |
| `WZThm52` | Theorem 6.2 | b0257..b0257 (1) | 7.8 | 0.14 | `frame:10`, `frame:6`, `katzTaoEveryScaleStickyKakeyaThm`, `weakerPropEquivDE` |
| `tubeTricotProp` | Proposition 6.3 | b0259..b0319 (31) | 210.0 | 3.89 | `frame:6`, `frame:6.1`, `weakerPropEquivDE` |
| `weakerPropEquivDE` | Lemma 6.4 | b0262..b0284 (23) | 159.0 | 2.94 | `equivDE`, `frame:6` |
| `grainsDecomposition` | Proposition 7.5 | b0332..b0429 (7) | 56.0 | 1.04 | `frame:7`, `frame:7.5`, `refinedInductionOnScaleProp` |
| `findingGoodBroadness` | Lemma 7.8 | b0341..b0345 (5) | 30.0 | 0.56 | `coveringTubesBroadCor`, `frame:7.1` |
| `coveringTubesBroadCor` | Corollary 7.10 | b0347..b0350 (4) | 32.2 | 0.60 | `WiderGrainsSmallCKT`, `findingBroadScale`, `squareGrainsGetLonger` |
| `findingBroadScale` | Lemma 7.11 | b0352..b0358 (7) | 36.8 | 0.68 | `frame:7.2`, `frame:7.3` |
| `broadnessUnion` | Lemma 7.12 | b0360..b0360 (1) | 4.0 | 0.07 | `squareGrainsGetLonger` |
| `broadnessAcrossScales` | Lemma 7.13 | b0362..b0365 (4) | 25.8 | 0.48 | `WiderGrainsSmallCKT` |
| `bigVolOrFactorFrostmanSlabLem` | Lemma 7.14 | b0368..b0388 (17) | 98.0 | 1.81 | `frame:7.5`, `grainsDecomposition` |
| `GuthGrainsProp` | Proposition 7.15 | b0391..b0756 (12) | 90.2 | 1.67 | `frame:7.3`, `frame:A` |
| `grainsDecompFromBroadCor` | Corollary 7.17 | b0395..b0395 (1) | 7.0 | 0.13 | `frame:7.3`, `replaceGrainsWLongerEnsureLargeC` |
| `existsTwoScaleGrainsLem` | Lemma 7.18 | b0398..b0398 (1) | 17.8 | 0.33 | `frame:7.3`, `frame:7.4`, `grainsDecomposition` |
| `replaceGrainsWLongerEnsureLargeC` | Lemma 8.1 | b0433..b0434 (2) | 17.2 | 0.32 | `frame:7.5` |
| `squareGrainsGetLonger` | Lemma 8.2 | b0437..b0500 (64) | 419.5 | 7.77 | `WiderGrainsSmallCKT`, `frame:7.5` |
| `WiderGrainsSmallCKT` | Lemma 8.3 | b0502..b0595 (94) | 668.5 | 12.38 | `frame:7.5`, `refinedInductionOnScaleProp` |
| `refinedInductionOnScaleProp` | Proposition 9.1 | b0598..b0625 (28) | 162.8 | 3.01 | `bigVolumeOrFineDivisions`, `frame:10`, `frame:11` |
| `katzTaoEveryScaleStickyKakeyaThm` | Theorem 10.2 | b0629..b0634 (4) | 23.0 | 0.43 | `frame:10`, `frame:11`, `improvingProp` |
| `factorizationProp` | Proposition 10.3 | b0631..b0680 (19) | 101.8 | 1.88 | `frame:10`, `frame:10.1`, `katzTaoEveryScaleStickyKakeyaThm` |
| `findingGoodRotationManyFamilies` | Lemma 10.6 | b0640..b0658 (18) | 144.0 | 2.67 | `frame:10.1` |
| `corFactoringSingleScale` | Corollary 10.8 | b0660..b0660 (1) | 13.5 | 0.25 | `factorizationProp`, `frame:10.1` |
| `bigVolumeOrFineDivisions` | Lemma 11.1 | b0683..b0697 (15) | 114.5 | 2.12 | `bigVolumeOrKatzTaoAllScales` |
| `bigVolumeOrKatzTaoAllScales` | Lemma 11.2 | b0698..b0701 (4) | 29.0 | 0.54 | `improvingProp` |
| `wonkewCor` | Corollary A.3 | b0711..b0711 (1) | 6.8 | 0.12 | `grainsDecompBroad` |
| `grainsDecompProp` | Proposition A.4 | b0713..b0713 (1) | 21.2 | 0.39 | `frame:A`, `grainsDecompBroad` |
| `grainsDecompBroad` | Lemma A.5 | b0716..b0735 (20) | 158.2 | 2.93 | `GuthGrainsProp`, `frame:A` |
| `EiContainedInPlane` | Lemma A.6 | b0737..b0742 (6) | 94.8 | 1.75 | `frame:A` |
| `LemEiContainedInPlaneRescaled` | Corollary A.7 | b0744..b0744 (1) | 22.2 | 0.41 | `GuthGrainsProp`, `frame:A` |

Fixed text (definitions, notation, remarks, connective text; in `paper-skeleton.md`): 943.5 lines. Results: 3771.5 lines. Total 4715 lines, 88 pages.
