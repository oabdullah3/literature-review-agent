# Literature review: exoplanet atmospheres

arXiv papers first submitted 2026-09-01 to 2026-09-30.

## Papers

### Interplanetary Dust Ablation Seeds Silicate Clouds in Exoplanet Atmospheres

[2609.08960](https://arxiv.org/abs/2609.08960v1) · 2026-09-08 · Sven Kiefer, Gregory J. Gosselin, Caroline V. Morley et al.

**Theme:** Clouds, hazes, and aerosols  
**Why it is included:** Models how interplanetary dust ablation seeds silicate clouds and enhances spectral features in exoplanet atmospheres, including WASP-107 b.

Interplanetary dust particles (IDPs) are small solid grains drifting through planetary systems; in the Solar System they strike Earth at roughly 100 tonnes per day and ablate (burn up) in the upper atmosphere, seeding clouds. Because exoplanet systems host analogous dust disks (exozodis), the authors applied the microphysical cloud model Nimbus to the Sonora Diamondback model grid to test how IDP infall changes clouds on gas-giant exoplanets and brown dwarfs across a range of temperatures, gravities, mixing strengths and dust fluxes. They found that IDP infall increases cloud particle number densities, decreases particle radii, and enhances silicate features in transmission and thermal emission spectra, with lower-mixing, cooler and lower-gravity planets most sensitive. Most notably, the dust can produce observable silicate absorption features in colder planets where silicate clouds would otherwise not be observable, and a flux 100 times Earth-like with a Solar-System-like composition of quartz (SiO2), enstatite (MgSiO3) and iron (Fe) can explain the high-altitude silicate particles reported for WASP-107 b.

### WASP-43b TESS Phase Curve Mapping: Evidence for a Hot Interior

[2609.10719](https://arxiv.org/abs/2609.10719v1) · 2026-09-09 · Maura Lally, Ryan C. Challener, Elspeth Lee et al.

**Theme:** Atmospheric dynamics and climate  
**Why it is included:** Analyzes TESS phase curves of WASP-43b to infer albedo, cloud coverage, and atmospheric offset.

Phase-curve mapping uses the changing brightness of a planet as it orbits to infer atmospheric properties, and the phase curve offset (the longitude of peak brightness relative to the substellar point, the point facing the star) differs between emission-dominated and reflection-dominated wavelengths. The authors analysed five sectors of TESS phase-curve observations of the hot Jupiter WASP-43b and compared them with previous multi-band analyses to test for dayside clouds. They measured a mid-eclipse depth of 130 ± 34 ppm, indicating excess TESS planetary brightness above expectations from observed and modelled thermal emission; attributing this excess to reflection gives a low geometric albedo of Ag ≈ 0.05 - 0.10. They also found a large eastward phase-curve offset of 44 ± 18 degrees, significantly eastward of offsets measured at longer wavelengths with JWST, and conclude that WASP-43b lacks significant dayside cloud coverage and has a hot deep atmosphere probed at short wavelengths.

### Graph neural networks for exoplanet atmospheres

[2609.17894](https://arxiv.org/abs/2609.17894v1) · 2026-09-15 · Antonia Vojtekova, Kai Hou Yip, Ingo P. Waldmann et al.

**Theme:** Atmospheric retrievals and composition  
**Why it is included:** Presents a graph neural network surrogate for disequilibrium chemistry aimed at exoplanet atmospheric retrievals.

Computing disequilibrium chemistry (reaction networks not in steady balance) is a major computational bottleneck for atmospheric retrievals, the statistical fits of models to spectra, and the precision of JWST and the Ariel mission makes it harder to ignore. The authors built a graph neural network surrogate in which chemical species are nodes and temperature-dependent reaction rates are edges, so information flows along chemical pathways rather than spatial neighbours; it was trained on atmospheres from the Venot+2020 chemical scheme with Guillot temperature-pressure profiles. The model accurately reconstructs disequilibrium abundances and reduces the mean abundance error by a factor of approximately 3 compared with the previous U-Net model. In transmission spectra, most predictions fall within expected JWST and Ariel precision, with only about 7% of test atmospheres exceeding a 20 ppm mean spectral error, and performance varies mainly near a carbon-to-oxygen ratio of one and at low temperatures. A test on WASP-39b showed effective performance under a moderate domain shift, and perturbation tests confirmed that disturbances propagate along chemical connectivity rather than spatial adjacency.

### Revealing the Shiny Nature of Lava Worlds: Small Planet Phase Curves with TESS

[2609.26874](https://arxiv.org/abs/2609.26874v1) · 2026-09-22 · Brandon Park Coy, Michael Zhang, Fei Dai et al.

**Theme:** Transmission and emission spectroscopy  
**Why it is included:** Analyzes TESS visible-light phase curves of lava worlds to derive geometric albedos and constrain reflective silicate clouds.

Lava worlds are Earth-sized exoplanets hot enough to melt their silicate surfaces, and recent thermal emission observations suggest they commonly have atmospheres, but the evidence is degenerate between a thick atmosphere redistributing heat to the nightside and a high albedo (reflectivity) bouncing incoming light away. Visible-light phase curves can break this degeneracy by measuring reflected light, so the authors performed a population-level analysis of TESS visible-light phase curves of planets with radii R ≲ 5 Earth radii, selected with a new 'Reflection Spectroscopy Metric' quantifying the signal-to-noise of reflected-light observations. They report new >3σ detections of phase-curve signals for LTT 9779 b and the lava worlds TOI-2431 b, TOI-561 b, 55 Cancri e, K2-141 b and TOI-1444 b, and combined these with previous Kepler and CHEOPS results to derive geometric albedos homogeneously. Lava worlds generally show high albedos compared with the low geometric albedos of hot Jupiters at similar temperatures, supporting a picture of reflective silicate clouds cooling their daysides, and the upcoming PLATO mission is expected to constrain these phase curves tightly.

### Inhomogeneous Cloud Coverage and Altitude-Dependent Heat Transport on the Hot-Jupiter NGTS-10 Ab from its Optical-to-Infrared Phase Curve

[2609.16115](https://arxiv.org/abs/2609.16115v1) · 2026-09-14 · Louis-Philippe Coulombe, Vivien Parmentier, Kevin B. Stevenson et al.

**Theme:** Atmospheric dynamics and climate  
**Why it is included:** JWST phase curve retrieves thermal/reflected light maps, clouds, and heat transport of NGTS-10 Ab.

Hot Jupiters have permanent day-night temperature contrasts and circulation with no Solar System analogue, and past Kepler and Spitzer data show phase curves peaking west of the substellar point at optical wavelengths but east in the infrared, hinting at an interplay between circulation and clouds; however, few hot Jupiters have joint reflected-light and thermal measurements. The authors present the first hot-Jupiter phase curve that separates thermal emission from reflected light, using JWST NIRSpec PRISM observations of NGTS-10 Ab from 0.5 to 5.5 μm, and jointly retrieve thermal and reflected-light maps. They find the temperature and reflectance distributions are anti-correlated, best explained by clouds evaporating from the eastern substellar region (φ ≈ -17 to 48 degrees) where temperatures are highest, and comparison with three-dimensional circulation models indicates inhomogeneous cloud coverage, likely μm-sized silicate particles, and weak atmospheric drag (τ_drag > 10^6 s). From the spectral variation of the thermal phase-curve offsets they infer a slope of 7.1 ± 1.9 degrees per pressure dex, indicating heat transport that becomes more efficient at depth.

### JWST MIRI reveals a potential atmosphere on the ultra-hot rocky planet TOI-431b

[2609.03029](https://arxiv.org/abs/2609.03029v1) · 2026-09-02 · Cole Smith, Brandon Park Coy, Megan Weiner Mansfield et al.

**Theme:** Transmission and emission spectroscopy  
**Why it is included:** MIRI secondary eclipse measures brightness temperature and infers an atmosphere on TOI-431b.

Whether lava worlds, rocky planets extremely close to their stars, can retain significant atmospheres is an open question, and secondary eclipse (when the planet passes behind its star) thermal emission can test this because an atmosphere can raise albedo and/or redistribute heat away from the dayside, reducing the eclipse depth. The authors present a single JWST MIRI/LRS partial secondary eclipse of the lava planet TOI-431b. They measure an eclipse depth of 81 ± 16 ppm, corresponding to a brightness temperature of 1967^{+237}_{-253} K and a brightness temperature ratio R = 0.81 ± 0.10, which is 1.2σ higher than the Spitzer value and 1.8σ below the R = 1 expected for a zero-albedo, zero-heat-redistribution bare rock. Since magma pools are expected to have low albedos, they conclude the results are best explained by an atmosphere, and note that future work on composition and lava-planet atmosphere models would better constrain the nature and evolution of such planets.

### Steepening Optical Slopes in Exoplanet Transmission Spectra with Charged Hazes

[2609.12240](https://arxiv.org/abs/2609.12240v1) · 2026-09-10 · Masayuki Inai, Kazumasa Ohno, Shota Notsu

**Theme:** Clouds, hazes, and aerosols  
**Why it is included:** Microphysical haze charging model and its effects on exoplanet transmission spectra.

Aerosols (hazes and clouds) are ubiquitous in exoplanet atmospheres but their microphysics is uncertain, and haze charging, a key process in aerosol-rich Solar System atmospheres, had been ignored in exoplanet haze models. The authors developed a microphysical framework including haze charging and studied its effects on transmission spectra. Electrostatic repulsion suppresses coagulation (particles sticking together), maintaining smaller particle radii and higher mixing ratios in the upper atmosphere, and charging steepens the optical spectral slopes when vertical mixing is weak, through the combination of reduced particle sizes and a steepened vertical gradient in haze opacity. The spectral response differs by haze analogue: for absorption-dominated materials such as soot, particle-size reduction has little impact on opacity and charging-induced changes are minor, whereas scattering-dominated materials such as tholin and diamond show a stronger signature because scattering opacity depends strongly on particle size. The authors show that highly charged scattering haze can produce super-Rayleigh optical slopes (steeper-than-expected slopes) even under weak-to-moderate vertical mixing, whereas previous studies invoked haze formation under vigorous mixing.

### Cool, Cloudy Nights on an Ultrahot Neptune: A Panchromatic NIRISS/NIRSpec Transmission Spectrum of LTT 9779 b

[2609.36206](https://arxiv.org/abs/2609.36206v1) · 2026-09-28 · Sarah Stamer, Diana Dragomir, Annabella Meech et al.

**Theme:** Transmission and emission spectroscopy  
**Why it is included:** Panchromatic JWST transmission spectrum and retrievals of LTT 9779 b's clouds and composition.

Planets in the hot Neptune desert, a sparsely populated region of the planet radius-irradiation plane, test how atmospheres survive intense stellar flux, and LTT 9779 b is a member with a confirmed atmosphere but differing published results on its content. The authors present a panchromatic JWST transmission spectrum from 0.63 to 5.165 μm, combining a re-reduction of NIRISS/SOSS data with a reduction of new NIRSpec/G395H data, and run atmospheric retrievals. They find muted spectral features consistent with clouds and a low terminator temperature (about 560 K for free chemistry and about 910-950 K for equilibrium chemistry), with a range of possible metallicities depending on temperature and cloud coverage. Forward modelling suggests that, if clouds are present, small sub-micron particles, moderate-to-high sedimentation efficiency (f_sed = 1 - 3, a relatively compact vertical cloud extent), low particle column densities and high eddy diffusion coefficients (k_zz ≥ 10^10 cm^2 s^-1) are preferred. Probing silicate cloud absorption in the mid-infrared is needed to confirm the cloud species and break the cloud-metallicity degeneracy.

### A Homogeneous Survey of JWST MIRI Transmission Spectra of 10 Exoplanets

[2609.05264](https://arxiv.org/abs/2609.05264v1) · 2026-09-04 · Martin Binet, Nikku Madhusudhan, Måns Holmberg et al.

**Theme:** Transmission and emission spectroscopy  
**Why it is included:** Homogeneous survey of JWST MIRI transmission spectra with extensive atmospheric retrievals of 10 exoplanets.

JWST's MIRI instrument in the mid-infrared probes molecules that are harder to detect in the near-infrared, and the first MIRI-LRS observation of the candidate hycean world (a hypothetical hydrogen-rich planet with a liquid-water ocean) K2-18 b suggested possible dimethyl sulfide, though the significance has been debated as possibly noise, instrumental systematics or a different molecule. The authors performed a homogeneous survey of MIRI-LRS transmission spectra of 10 diverse exoplanets, from temperate sub-Neptunes to hot rocky planets and gas giants, first comparing fits with featureless models and pairwise correlations, then running extensive retrievals searching for over 150 trace species per planet. They find hints of complex molecules in the temperate sub-Neptunes and candidate hycean worlds K2-18 b, TOI-732 c and TOI-270 d, similar to previous works, but not in the other seven planets. The results suggest the spectral features are likely due to molecular absorption rather than instrument systematics or noise, and highlight these temperate sub-Neptunes as a unique class, though more observations are needed to identify the specific molecules and constrain the underlying chemical processes, biotic or abiotic.

### Recovering the Morning and Evening Limbs of WASP-94Ab from Its Limb-Averaged JWST Transmission Spectrum

[2609.20923](https://arxiv.org/abs/2609.20923v2) · 2026-09-17 · Tyler R. Fairnington, Michael Radica, Michael Zhang et al.

**Theme:** Atmospheric retrievals and composition  
**Why it is included:** Analyzes JWST transmission spectra of WASP-94Ab with new two-temperature-profile atmospheric retrievals.

JWST observations have shown that the morning and evening limbs (the two edges of the planet's atmosphere crossed during transit) of the hot Jupiter WASP-94Ab have very different transmission spectra, and an analysis of the resolved limb spectra gave a metallicity more than an order of magnitude below that from the limb-averaged spectrum, questioning traditional retrievals for heterogeneous planets. The authors analysed the limb-averaged JWST NIRISS and NIRSpec spectra of WASP-94Ab with both a standard one-temperature-profile (1-TP) retrieval with patchy clouds and a new two-temperature-profile (2-TP) retrieval, which combines two atmospheric components sharing bulk elemental composition but with independent thermal structures, chemistries and aerosols, implemented in the JAX-accelerated PLATON 7.0 code (over 100 times faster than its predecessor). The 2-TP model is favoured over the 1-TP model (K ≃ 1.4x^5) and yields Zatm/Zsun = 13^{+10}_{-5}, compared with 170^{+30}_{-24} for the 1-TP model, broadly consistent with the 2.9_{-1.6}^{+3.7}x solar derived from NIRISS/SOSS limb spectra alone, with the remaining offset likely reflecting additional constraints on carbon-bearing species from the NIRSpec/G395H data. The 2-TP retrieval predicts two equally weighted components that reproduce the limb-resolved spectra across both instruments without prior knowledge of them, suggesting compositional information survives limb averaging for WASP-94Ab.

### The asymmetric limbs of HD 209458 b observed with JWST NIRCam F322W2/F444W

[2609.16834](https://arxiv.org/abs/2609.16834v1) · 2026-09-15 · Cathal Maguire, Eva-Maria Ahrer, Charlotte Fairman et al.

**Theme:** Transmission and emission spectroscopy  
**Why it is included:** Extracts limb-resolved JWST transmission spectra of HD 209458 b and interprets them with 1D and 1.5D atmospheric retrievals.

The authors reanalysed JWST NIRCam F322W2/F444W transit observations of the hot Jupiter HD 209458 b to extract separate morning and evening transmission spectra, first refining the system parameters from archival transit and radial velocity data and then extracting limb-resolved spectra with two independent light-curve modelling frameworks, Harmonica and catwoman, which gave consistent results. They interpreted the spectra with both 1D and 1.5D retrievals, the latter modelling each limb independently. From 1.5D free-chemistry retrievals they find a strong preference (Delta ln Z = 2.81 +/- 0.49) for independent limbs over shared parameters despite the extra free parameters, with the asymmetry most pronounced in retrieved cloud properties, consistent with 3D circulation models predicting longitudinally varying clouds, and to a lesser extent in CH4 and CO abundances, while H2O, CO2 and the isothermal temperature structure remain largely consistent between limbs. A 1.5D equilibrium-chemistry retrieval reveals uniform composition between limbs alongside a marginally hotter evening limb, and although temperatures, abundances, metallicities and carbon-to-oxygen ratios are uniform across limbs, they differ significantly from the 1D retrieval results, highlighting the importance of multidimensional modelling in mitigating 1D biases.

### JWST NIRSpec G395H Transmission Spectra of Two Similar Sub-Neptunes in the TOI-125 System

[2609.35607](https://arxiv.org/abs/2609.35607v1) · 2026-09-28 · Yiwei Chai, Néstor Espinoza, Chloe Fisher et al.

**Theme:** Transmission and emission spectroscopy  
**Why it is included:** Presents JWST transmission spectra and atmospheric retrievals of two sub-Neptunes.

JWST has enabled the first in-depth characterisations of sub-Neptune atmospheres, revealing diverse compositions and cloud properties, and multi-planet systems allow comparison of atmospheres while controlling for formation in the same protoplanetary disk. The authors present JWST NIRSpec G395H 3-5 μm observations of two similarly sized sub-Neptunes in the TOI-125 system: TOI-125 b (P = 4.65 d, Rp = 2.7 Earth radii, Mp = 10 Earth masses, Teq = 1100 K) and TOI-125 c (P = 9.15 d, Rp = 2.85 Earth radii, Mp = 6.8 Earth masses, Teq = 825 K), comprising one full transit of TOI-125 b but only 70% of TOI-125 c's transit due to larger than predicted transit timing variations (TTVs). They obtain precise R~100 transmission spectra for both planets, with median error bars of 50 ppm for TOI-125 b and 85 ppm for TOI-125 c, and retrievals are compatible with a ~150x solar metallicity atmosphere or clouds above ~3 mbar for TOI-125 b, and a ~100x solar metallicity atmosphere or clouds above ~10 mbar for TOI-125 c. The results may support recent evidence for metal enrichment in sub-Neptunes while further complicating the proposed trend in atmospheric feature size with planet temperature, and shorter-wavelength follow-up is needed to establish whether the spectra are truly muted or feature-rich.

## How the papers fit together

Across these studies, clouds and aerosols emerge as a central and recurring theme, appearing in gas giants, hot Neptunes and lava worlds alike. Several papers argue that silicate clouds shape what we observe: interplanetary dust infall can seed observable silicate features even in planets where such clouds would otherwise be absent ([2609.08960](https://arxiv.org/abs/2609.08960v1)), inhomogeneous silicate clouds on NGTS-10 Ab are inferred from an anti-correlation between temperature and reflectance ([2609.16115](https://arxiv.org/abs/2609.16115v1)), and reflective silicate clouds are invoked to explain the high albedos of lava worlds ([2609.26874](https://arxiv.org/abs/2609.26874v1)). Cloud coverage also drives disagreements: WASP-43b appears cloud-free on its dayside ([2609.10719](https://arxiv.org/abs/2609.10719v1)), while LTT 9779 b's muted transmission spectrum points to clouds with small sub-micron particles and a compact vertical extent ([2609.36206](https://arxiv.org/abs/2609.36206v1)). Charged hazes add another microphysical channel, steepening optical slopes under weak-to-moderate mixing for scattering-dominated materials ([2609.12240](https://arxiv.org/abs/2609.12240v1)).

A second shared concern is that one-dimensional or limb-averaged analyses can mislead. The WASP-94Ab and HD 209458 b studies both find that modelling the morning and evening limbs separately is statistically preferred and changes retrieved quantities such as metallicity, with the two-temperature-profile retrieval for WASP-94Ab giving Zatm/Zsun = 13^{+10}_{-5} versus 170^{+30}_{-24} for the one-profile model ([2609.20923](https://arxiv.org/abs/2609.20923v2)), and the 1.5D retrievals of HD 209458 b differing significantly from 1D results ([2609.16834](https://arxiv.org/abs/2609.16834v1)). These methodological advances are complemented by efforts to make complex chemistry tractable: a graph neural network emulates disequilibrium chemistry with roughly a factor of 3 lower mean abundance error than a previous U-Net and most spectra within JWST/Ariel precision ([2609.17894](https://arxiv.org/abs/2609.17894v1)).

On rocky and small planets, the evidence for atmospheres is suggestive but not decisive. TOI-431b's brightness temperature ratio of 0.81 ± 0.10 sits 1.8σ below the bare-rock value and is best explained by an atmosphere ([2609.03029](https://arxiv.org/abs/2609.03029v1)), while the high albedos of several lava worlds favour reflective clouds over thick heat-redistributing atmospheres ([2609.26874](https://arxiv.org/abs/2609.26874v1)). For sub-Neptunes, a homogeneous MIRI survey finds hints of complex molecules only in the temperate planets K2-18 b, TOI-732 c and TOI-270 d, not in the other seven targets ([2609.05264](https://arxiv.org/abs/2609.05264v1)), and the two TOI-125 planets are compatible with high-metallicity atmospheres or high clouds, though the authors note this complicates the proposed trend of feature size with temperature ([2609.35607](https://arxiv.org/abs/2609.35607v1)). What remains open is the identity of the cloud species and molecules, the degeneracy between clouds and metallicity ([2609.36206](https://arxiv.org/abs/2609.36206v1)), and whether the muted or feature-rich nature of these spectra can be settled with shorter-wavelength follow-up ([2609.35607](https://arxiv.org/abs/2609.35607v1)).

## Reading path for a beginner

**Know first**

- **Transmission and emission spectroscopy:** Needed to interpret spectra in most papers (e.g., 2609.12240, 2609.36206, 2609.05264).
- **Phase curves and secondary eclipses:** Central to 2609.10719, 2609.26874, 2609.16115, 2609.03029.
- **Atmospheric retrieval and forward modelling:** Used in 2609.17894, 2609.36206, 2609.05264, 2609.20923, 2609.16834, 2609.35607.
- **Cloud and haze microphysics:** Key to 2609.08960, 2609.12240, 2609.36206, 2609.16115, 2609.26874.
- **Chemical disequilibrium and reaction networks:** Required for 2609.17894 and relevant to 2609.05264.

**Read in this order**

1. [JWST MIRI reveals a potential atmosphere on the ultra-hot rocky planet TOI-431b](https://arxiv.org/abs/2609.03029v1)
   - Why now: Starts with a single secondary eclipse of a rocky planet, requiring only basic eclipse and brightness-temperature concepts.
   - Goal: Explain how an eclipse depth constrains brightness temperature and why a value below the bare-rock expectation hints at an atmosphere.
2. [WASP-43b TESS Phase Curve Mapping: Evidence for a Hot Interior](https://arxiv.org/abs/2609.10719v1)
   - Why now: Introduces phase-curve offsets and dayside cloud tests for a hot Jupiter, building on eclipse concepts from the previous step.
   - Goal: Describe what a phase-curve offset is and how a measured offset can indicate the absence of dayside clouds.
3. [Revealing the Shiny Nature of Lava Worlds: Small Planet Phase Curves with TESS](https://arxiv.org/abs/2609.26874v1)
   - Why now: Extends phase curves to reflected light and albedo for lava worlds, using the phase-curve ideas just established.
   - Goal: Explain how visible-light phase curves break the degeneracy between a thick atmosphere and high albedo.
4. [Inhomogeneous Cloud Coverage and Altitude-Dependent Heat Transport on the Hot-Jupiter NGTS-10 Ab from its Optical-to-Infrared Phase Curve](https://arxiv.org/abs/2609.16115v1)
   - Why now: Combines reflected-light and thermal phase curves to map clouds and heat transport, building on the previous two phase-curve papers.
   - Goal: Summarise how anti-correlated temperature and reflectance maps imply inhomogeneous clouds and depth-dependent heat transport.
5. [Interplanetary Dust Ablation Seeds Silicate Clouds in Exoplanet Atmospheres](https://arxiv.org/abs/2609.08960v1)
   - Why now: Introduces cloud microphysics and dust seeding, which underpins later cloud discussions.
   - Goal: State how interplanetary dust infall changes cloud particle number density, size, and spectral features.
6. [Steepening Optical Slopes in Exoplanet Transmission Spectra with Charged Hazes](https://arxiv.org/abs/2609.12240v1)
   - Why now: Adds haze charging and aerosol microphysics, extending the cloud/haze framework from the previous step.
   - Goal: Explain how electrostatic charging suppresses coagulation and can steepen optical spectral slopes.
7. [Cool, Cloudy Nights on an Ultrahot Neptune: A Panchromatic NIRISS/NIRSpec Transmission Spectrum of LTT 9779 b](https://arxiv.org/abs/2609.36206v1)
   - Why now: Applies cloud and haze retrieval ideas to a hot Neptune transmission spectrum, using concepts from the two preceding microphysics papers.
   - Goal: Identify the cloud parameters (particle size, sedimentation efficiency, eddy diffusion) preferred by the forward modelling.
8. [A Homogeneous Survey of JWST MIRI Transmission Spectra of 10 Exoplanets](https://arxiv.org/abs/2609.05264v1)
   - Why now: Surveys MIRI transmission spectra across ten planets, building on transmission-spectrum and retrieval concepts from the previous step.
   - Goal: Describe the evidence for molecular absorption in temperate sub-Neptunes and why it is not yet a detection of specific molecules.
9. [JWST NIRSpec G395H Transmission Spectra of Two Similar Sub-Neptunes in the TOI-125 System](https://arxiv.org/abs/2609.35607v1)
   - Why now: Compares two sub-Neptunes in one system with NIRSpec transmission spectra, reinforcing retrieval and metallicity ideas.
   - Goal: Compare the retrieved metallicities and cloud pressures for TOI-125 b and c.
10. [Recovering the Morning and Evening Limbs of WASP-94Ab from Its Limb-Averaged JWST Transmission Spectrum](https://arxiv.org/abs/2609.20923v2)
   - Why now: Introduces limb-resolved versus limb-averaged retrievals and a two-temperature-profile model, building on earlier retrieval experience.
   - Goal: Explain why the 2-TP model gives a lower metallicity than the 1-TP model for WASP-94Ab.
11. [The asymmetric limbs of HD 209458 b observed with JWST NIRCam F322W2/F444W](https://arxiv.org/abs/2609.16834v1)
   - Why now: Provides a parallel limb-asymmetry analysis with independent modelling frameworks, consolidating the limb-resolved retrieval concepts.
   - Goal: State which atmospheric properties show strong morning-evening asymmetry and which remain consistent.
12. [Graph neural networks for exoplanet atmospheres](https://arxiv.org/abs/2609.17894v1)
   - Why now: Ends with a machine-learning surrogate for disequilibrium chemistry, requiring familiarity with retrieval bottlenecks and chemical networks from earlier papers.
   - Goal: Explain how the graph neural network represents chemical species and reactions and why it improves on a U-Net.

**Open question:** How can we robustly distinguish the effects of clouds, hazes, and atmospheric circulation from those of instrumental systematics and noise in JWST spectra of exoplanet atmospheres?

## Also relevant

These 29 papers were included too, but are over the limit for summaries. The notes come from the screening step and were not checked.

**Atmospheric dynamics and climate**

- [Atmospheric dynamics and variability of periodically irradiated tidally locked planets](https://arxiv.org/abs/2609.38128v1): Models atmospheric dynamics and phase curve variability of variably irradiated tidally locked planets.
- [Can the Long-Term Impact of Stellar M-Dwarf Flares Alter the Spectral Features of a Giant Gaseous Exoplanet?](https://arxiv.org/abs/2609.09970v1): Models how stellar flares alter composition and spectral features of a giant exoplanet atmosphere, interpreting atmospheric properties.
- [Faithful Neural Embeddings for 3D Exoplanet Climate Modeling](https://arxiv.org/abs/2609.21706v1): Develops ML latent-space method for 3D exoplanet climate modeling to interpret atmospheric observations.
- [High-CO2 Climates and Observables in the Outer Habitable Zone](https://arxiv.org/abs/2609.36697v1): Models high-CO2 habitable-zone planet climates and their transmission, emission, and direct-imaging spectra.

**Transmission and emission spectroscopy**

- [The First Hubble Detection of a Secondary Eclipse from a Rocky Exoplanet: the 5.4-hour planet TOI-2431 b](https://arxiv.org/abs/2609.31966v1): Detects secondary eclipse and constrains dayside temperature and heat redistribution of rocky planet TOI-2431 b.
- [JWST-SUPER I: New insights into irradiated warm Neptunes atmospheres from MIRI observations of HD 106315 c](https://arxiv.org/abs/2609.09893v1): Reports JWST MIRI transmission spectrum and retrievals of HD 106315 c's atmospheric composition.
- [The GAPS programme at TNG LXXVIII. Phase-resolved detection of multiple atomic species in the atmosphere of KELT-20b/MASCARA-2b](https://arxiv.org/abs/2609.09278v1): Phase-resolved HARPS-N detection of multiple atomic species in KELT-20b's atmosphere.
- [Detecting atmospheres in the presence of stellar contamination: an empirically calibrated framework applied to four JWST/NIRSpec PRISM transits of TRAPPIST-1c](https://arxiv.org/abs/2609.37722v1): Main contribution is a framework for detecting/constraining CO2, H2O, CH4 in TRAPPIST-1c's atmosphere from JWST transmission spectra.
- [JWST MEP - A World Under Spotty Starlight: Detection of CO2 and H2O in the Hot Saturn WASP-52b with JWST NIRSpec G395H](https://arxiv.org/abs/2609.21810v1): Presents JWST NIRSpec transmission spectrum of WASP-52b detecting CO2 and H2O and retrieving clouds and metallicity.
- [Hot Rocks Survey VI: An anomalously hot dayside for the rocky planet GJ 357 b](https://arxiv.org/abs/2609.30552v1): Measures a JWST/MIRI secondary-eclipse dayside brightness temperature and tests atmospheric and surface models for a rocky exoplanet.
- [Sorting a mess I: Addressing velocity-axis correlation of cross-correlation functions. A census of atomic and ionised species in KELT-9b's atmosphere](https://arxiv.org/abs/2609.10695v1): Census of atomic and ionized species in KELT-9b's atmosphere via high-resolution cross-correlation, including wind measurements.
- [Beyond Five Scale Heights: Composition- and Cloud-dependent Ariel Tier-2 Requirements for sub-Neptunes](https://arxiv.org/abs/2609.01577v1): Models composition- and cloud-dependent transmission spectra to set Ariel Tier-2 requirements.
- [Improved Constraints on the Surface of LHS 3844 b from its Mid-Infrared Spectrum](https://arxiv.org/abs/2609.37982v2): Analyzes JWST MIRI emission spectrum to constrain surface and atmosphere of LHS 3844 b.
- [Rotational broadening of exoplanet spectra in arbitrarily oriented systems: Application to reflected light](https://arxiv.org/abs/2609.05619v1): Derives rotational broadening kernels for interpreting high-resolution exoplanet reflected-light spectra.
- [Correcting stellar contamination in transmission spectroscopy with contemporaneous monitoring: Application to GJ 1214 b](https://arxiv.org/abs/2609.35721v2): Develops and applies stellar contamination corrections to improve GJ 1214 b transmission spectroscopy and atmospheric retrievals.

**Direct imaging of exoplanet atmospheres**

- [Molecular mapping of an exoplanet with JWST: detection of NH$_3$ and HCN in the temperate super-Jupiter Epsilon Indi Ab](https://arxiv.org/abs/2609.25784v2): JWST MIRI/NIRSpec detection of NH3, HCN, and other molecules in directly imaged Epsilon Indi Ab.
- [Retrieving Ocean Glint Reflectance Signatures from Directly Imaged Earth-like Exoplanets](https://arxiv.org/abs/2609.04597v1): Assesses retrievals of ocean glint signatures in direct imaging spectra of Earth-like exoplanets.
- [The Science Potential of Characterizing Gas Giant Exoplanets with HWO](https://arxiv.org/abs/2609.22653v2): Models HWO direct imaging spectroscopy to detect gas giant atmospheric features and variability.
- [The JWST Sub-Jupiters Survey: Direct Imaging Discovery of a Giant Planet and a Debris Disk Around the Young M-dwarf RX J0534.0-0221](https://arxiv.org/abs/2609.20748v1): Direct imaging discovery with atmospheric grid model fits indicating disequilibrium chemistry or enhanced metallicity in the planet.
- [Hybrid Spin-Orbit Tomography for Earth-like Planets: Simultaneous Mapping of Static Surfaces and Dynamic Clouds from Multicolor Light Curves](https://arxiv.org/abs/2609.09803v1): Presents a method to retrieve surface and cloud components and reflection spectra from multicolor light curves of directly imaged exoplanets.

**Atmospheric retrievals and composition**

- [Neither gas dwarfs nor water worlds, yet: what current atmospheric constraints establish about the eight M-dwarf sub-Neptunes characterised with JWST](https://arxiv.org/abs/2609.34635v3): Synthesizes JWST transmission spectra constraints to interpret sub-Neptune atmospheric composition and mean molecular weight.
- [The atomic C/O ratio of KELT-9b](https://arxiv.org/abs/2609.13051v1): Retrieves the atomic C/O ratio and temperature structure of KELT-9b from high-resolution transit spectroscopy.
- [A Missing Latent, Not a Missing Simulator: Radius-Augmented Inference for Real JWST Retrieval](https://arxiv.org/abs/2610.02245v1): Presents a radius-augmented retrieval method applied to real JWST exoplanet spectra including WASP-39b.
- [The effect of the atmospheric C/O ratio on interiors of hot Jupiters](https://arxiv.org/abs/2609.07278v1): Couples atmospheric C/O boundary conditions to hot Jupiter interior structure and radii.
- [Exoplanet Atmosphere Spectral Sensitivity Analysis with PICASO: Jacobians, Linear-Gaussian Approximations, and Information Content](https://arxiv.org/abs/2609.22634v1): Presents a new Jacobian/sensitivity toolkit in PICASO for exoplanet atmospheric spectral characterization and retrieval diagnostics.
- [Probing Exoplanetary Chemistry with Ariel: Scientific Priorities and Observational Strategies](https://arxiv.org/abs/2609.27622v1): White paper on Ariel strategies for probing exoplanet atmospheric chemistry and disequilibrium processes.

**Clouds, hazes, and aerosols**

- [Investigating potential causes for high inferred intrinsic temperatures of warm transiting Neptune and Sub-Neptune planets](https://arxiv.org/abs/2609.32044v1): Interprets JWST atmospheric characterization of sub-Neptunes, testing cloud condensation and silicate rainout against inferred intrinsic temperatures.

**Atmospheric escape and evolution**

- [Evolutionary pathways toward survival of a thick CO2- or SO2-rich atmosphere on the lava world TOI-561 b](https://arxiv.org/abs/2609.03144v1): Models interior-atmosphere evolution and composition of TOI-561 b's atmosphere.
- [Thermal Evolution of Lava Planets Across System Ages: Predictions for Hell of a Survey](https://arxiv.org/abs/2609.20155v2): Models coupled interior-atmosphere evolution and outgassed envelopes of lava planets to predict observable signatures.

## Coverage and limits

- 135 papers found, 135 screened: 41 included, 17 borderline, 77 excluded.
- Included but not summarised: 29, listed under Also relevant.
- Borderline, worth a look: [2609.22982](https://arxiv.org/abs/2609.22982v1), [2609.22026](https://arxiv.org/abs/2609.22026v1), [2609.10688](https://arxiv.org/abs/2609.10688v2), [2609.20664](https://arxiv.org/abs/2609.20664v1), [2609.13433](https://arxiv.org/abs/2609.13433v1), [2609.26917](https://arxiv.org/abs/2609.26917v1), [2609.14704](https://arxiv.org/abs/2609.14704v1), [2609.31859](https://arxiv.org/abs/2609.31859v1), [2609.23091](https://arxiv.org/abs/2609.23091v1), [2609.21881](https://arxiv.org/abs/2609.21881v1), [2609.17273](https://arxiv.org/abs/2609.17273v1), [2609.11827](https://arxiv.org/abs/2609.11827v1), [2609.19339](https://arxiv.org/abs/2609.19339v1), [2609.11828](https://arxiv.org/abs/2609.11828v1), [2609.37597](https://arxiv.org/abs/2609.37597v2), [2609.19133](https://arxiv.org/abs/2609.19133v2), [2609.13107](https://arxiv.org/abs/2609.13107v1).
- Based on titles and abstracts only. No full paper was read.
- arXiv keyword search misses papers that use other words for the topic.
