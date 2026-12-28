# Literature review: exoplanet atmospheres

arXiv papers first submitted 2026-09-01 to 2026-09-30.

## Papers

### Graph neural networks for exoplanet atmospheres

[2609.17894](https://arxiv.org/abs/2609.17894v1) · 2026-09-15 · Antonia Vojtekova, Kai Hou Yip, Ingo P. Waldmann et al.

**Theme:** Atmospheric retrievals and composition  
**Why it is included:** Graph neural network surrogate for disequilibrium chemistry in exoplanet atmospheres, applied to transmission spectra and retrievals.

Disequilibrium chemistry—chemical abundances that depart from equilibrium because reaction rates are slow compared with mixing—is a computational bottleneck in exoplanet atmospheric retrievals (the statistical fitting of spectra to infer atmospheric properties). The authors introduce a graph neural network surrogate that represents chemical species as nodes and temperature-dependent reaction rates as edges, trained on atmospheres generated with the Venot+2020 chemical scheme and Guillot temperature-pressure profiles. The model reconstructs disequilibrium abundances across the sampled parameter space and reduces the mean abundance error by a factor of approximately 3 compared to a previous U-Net model. In transmission spectra, only about 7% of test atmospheres exceed a 20 ppm mean spectral error, with performance variations mainly near a carbon-to-oxygen ratio of one and at low temperatures. A perturbation analysis indicates that disturbances propagate along chemical connectivity rather than spatial adjacency.

### The First Hubble Detection of a Secondary Eclipse from a Rocky Exoplanet: the 5.4-hour planet TOI-2431 b

[2609.31966](https://arxiv.org/abs/2609.31966v1) · 2026-09-25 · Sebastian Zieba, Billy Edwards, Samuel N. Quinn et al.

**Theme:** Emission spectroscopy and phase curves  
**Why it is included:** HST/WFC3 phase-curve detection of secondary eclipse of rocky planet TOI-2431 b, constraining brightness temperature and heat redistribution.

The authors present an HST/WFC3 G141 phase-curve observation of the ultra-short-period rocky planet TOI-2431 b and detect its secondary eclipse (the planet passing behind its star) in the near infrared. Combined with the TESS optical eclipse, they measure planet-to-star flux ratios of 37+/-10 ppm and 69(+14/-13) ppm, respectively. Assuming negligible reflected light, the joint TESS+HST fit yields a brightness temperature T_b,joint=2524(+77/-84) K and a brightness temperature ratio R_joint=0.980(+0.032/-0.034), consistent with the zero-albedo, no-redistribution limit T_p,max=2574(+36/-35) K. The HST phase curve is consistent with zero nightside emission and no measurable hotspot offset. For a geometric albedo of A_g=0.1, reflected light would contribute approximately 11 ppm in each bandpass, reducing the temperature to T_b,joint(A_g=0.1)=2407(+91/-102) K.

### WASP-43b TESS Phase Curve Mapping: Evidence for a Hot Interior

[2609.10719](https://arxiv.org/abs/2609.10719v1) · 2026-09-09 · Maura Lally, Ryan C. Challener, Elspeth Lee et al.

**Theme:** Emission spectroscopy and phase curves  
**Why it is included:** TESS phase-curve mapping of WASP-43b constraining albedo, clouds, and atmospheric dynamics.

Phase-curve mapping probes atmospheric properties, and the phase-curve offset—the longitudinal offset of the hemisphere of peak brightness from the substellar point—is sensitive to emission versus reflection processes. The authors analyze five sectors of TESS phase-curve observations of the hot Jupiter WASP-43b and compare them to previous multi-band analyses to investigate dayside cloud coverage. They measure a mid-eclipse depth of 130 ± 34 ppm, indicating excess TESS planetary brightness above expectations from observed and modeled thermal emission. Attributing this excess to reflection, they estimate a low geometric albedo of A_g ≈ 0.05 - 0.10. They also find a large eastward phase-curve offset of 44 ± 18 degrees, significantly eastward of offsets measured at longer wavelengths with JWST.

### A Homogeneous Survey of JWST MIRI Transmission Spectra of 10 Exoplanets

[2609.05264](https://arxiv.org/abs/2609.05264v1) · 2026-09-04 · Martin Binet, Nikku Madhusudhan, Måns Holmberg et al.

**Theme:** Transmission spectroscopy  
**Why it is included:** Homogeneous survey of JWST MIRI transmission spectra and atmospheric retrievals for 10 exoplanets.

JWST-MIRI mid-infrared spectra enable probing of molecules harder to detect in the near infrared, but the significance of features such as a potential dimethyl sulfide detection in K2-18 b has been debated. The authors perform a homogeneous survey of MIRI-LRS transmission spectra of 10 diverse exoplanets, from temperate sub-Neptunes to hot rocky planets and gas giants, first comparing fits with featureless models and pairwise correlations, then running extensive atmospheric retrievals searching for over 150 trace species per planet. They find hints of complex molecules in the temperate sub-Neptunes and candidate hycean worlds K2-18 b, TOI-732 c and TOI-270 d, similar to previous works, but not in the other seven planets. The results indicate that the observed spectral features are likely due to molecular absorption rather than instrument systematics or noise, though more observations are required to robustly identify the specific molecules.

### JWST MIRI reveals a potential atmosphere on the ultra-hot rocky planet TOI-431b

[2609.03029](https://arxiv.org/abs/2609.03029v1) · 2026-09-02 · Cole Smith, Brandon Park Coy, Megan Weiner Mansfield et al.

**Theme:** Emission spectroscopy and phase curves  
**Why it is included:** JWST MIRI secondary eclipse of lava planet TOI-431b interpreted as evidence for an atmosphere.

Whether rocky exoplanets extremely close to their host stars, called lava worlds, can retain significant atmospheres is an open question, and secondary-eclipse thermal emission observations can test this. The authors present a single JWST MIRI/LRS partial secondary eclipse of the lava planet TOI-431b. They measure an eclipse depth of 81 ± 16 ppm, corresponding to a brightness temperature of 1967^{+237}_{-253} K and a brightness temperature ratio R = 0.81±0.10, which is 1.2 σ higher than the value reported by Spitzer. The observed brightness temperature ratio is 1.8σ below that of a zero-albedo, zero heat redistribution bare rock (R=1). Given that magma pools are expected to have low albedos, the authors find the results are best explained by the presence of an atmosphere.

### Hot Rocks Survey VI: An anomalously hot dayside for the rocky planet GJ 357 b

[2609.30552](https://arxiv.org/abs/2609.30552v1) · 2026-09-24 · Merlin Zgraggen, Brice-Olivier Demory, Hannah Diamond-Lowe et al.

**Theme:** Emission spectroscopy and phase curves  
**Why it is included:** Measures a JWST/MIRI secondary-eclipse spectrum and dayside brightness temperature of rocky exoplanet GJ 357 b, testing atmospheric models.

As part of the JWST Hot Rocks Survey, the authors analyze a JWST/MIRI F1500W secondary-eclipse observation of the rocky planet GJ 357 b and perform a new global analysis of the system combining TESS photometry, JWST/NIRSpec transit, MIRI secondary eclipse, radial velocities, and Gaia parallax. They measure an occultation depth of 200.5 ± 12.7 ppm, corresponding to a dayside brightness temperature at 15 μm of T_b,15μm=923^{+39}_{-38} K. This substantially exceeds the zero-Bond-albedo, no-redistribution, disk-integrated bolometric dayside reference temperature of 686 ± 14 K. The measured eclipse depth differs from the tested zero-albedo, grey airless-surface model by 5.2σ and is also inconsistent with the high-mean-molecular-weight atmospheric models considered, including pure CO2, pure H2O, and N2 with 100 ppm CO2. Possible explanations include wavelength-dependent surface emissivity, localized hot regions, or atmospheric temperature structures and opacity sources not included in the tested models.

### Can the Long-Term Impact of Stellar M-Dwarf Flares Alter the Spectral Features of a Giant Gaseous Exoplanet?

[2609.09970](https://arxiv.org/abs/2609.09970v1) · 2026-09-09 · Amy Louca, Shang-Min Tsai, Yamila Miguel

**Theme:** Atmospheric retrievals and composition  
**Why it is included:** Models flare-driven photochemical and spectral variability in giant exoplanet atmospheres, directly interpreting atmospheric composition and features.

The authors model the long-term impact of recurrent stellar flares on the atmospheres of metal-rich gaseous exoplanets, using synthetic flare spectra integrated with a photochemical kinetics code and feeding the resulting abundance profiles into a radiative transfer code. They find variability and persistent changes in key species such as CH4, CO2, and SO2 compared to their quiescent state. Extreme flares cause rapid depletion of molecules in the upper atmosphere and a temporary disappearance of spectral features, especially the SO2 feature at 7-8 microns, which shifted by about 75 ppm. Many species did not fully return to their quiescent state, and recurrent flares produced decreasing abundance trends for H2O and CH4 with half-lives of around 28 to 31 years. The authors suggest that a probabilistic approach to atmospheric abundances may be more appropriate than static retrievals for planets orbiting active stars.

### Transport and Thermochemical Kinetics of Alkali Species in Hot Jupiter Atmospheres: Implications for Magnetic Models

[2609.26432](https://arxiv.org/abs/2609.26432v1) · 2026-09-22 · D. A. Christie, T. M. Evans-Soma, N. J. Mayne et al.

**Theme:** Atmospheric dynamics and climate  
**Why it is included:** Models alkali thermochemical kinetics and resulting magnetic drag and circulation in hot Jupiter atmospheres.

Models of magnetic effects in hot Jupiter atmospheres have typically assumed that charged species, primarily potassium and sodium atoms at solar metallicity between 10 and 10^{-4} bar, exist in equilibrium abundances. The authors investigate the thermochemical kinetics of alkali species in a hot Jupiter atmosphere, allowing the thermal ionisation fraction to depart from equilibrium. They demonstrate that quenching of ions occurs between 1 and 10 mbar, and that the resulting increase in ionisation fraction on the nightside and at mid-latitudes strengthens magnetic interaction, further slowing the jet and altering global circulation. Large magnetic resistivities from low electron abundances persist on the nightside between 10 and 100 mbar, in tension with magnetohydrodynamic models that assume horizontally uniform resistivities. At lower pressures (~0.1 mbar), where electrons become horizontally homogenised, the magnetic Reynolds number approaches or exceeds unity, signalling the breakdown of the magnetic drag approximation.

### Cool, Cloudy Nights on an Ultrahot Neptune: A Panchromatic NIRISS/NIRSpec Transmission Spectrum of LTT 9779 b

[2609.36206](https://arxiv.org/abs/2609.36206v1) · 2026-09-28 · Sarah Stamer, Diana Dragomir, Annabella Meech et al.

**Theme:** Transmission spectroscopy  
**Why it is included:** Presents a panchromatic JWST transmission spectrum and retrievals of LTT 9779 b, constraining clouds and metallicity.

The authors present a panchromatic (λ= 0.63 - 5.165 μm) JWST transmission spectrum of the ultrahot Neptune LTT 9779 b, including a re-reduction of previously obtained NIRISS/SOSS data and a reduction of recent NIRSpec/G395H data. Through atmospheric retrievals, they find muted spectral features consistent with the presence of clouds and a low terminator temperature (~560 K for free chemistry, and ~910-950 K for equilibrium chemistry), with a range of possible atmospheric metallicity values dependent on atmospheric temperature and cloud coverage. Forward modeling suggests that, if clouds are present, small sub-micron particle sizes, moderate-to-high sedimentation efficiency (f_sed = 1 - 3), low particle column densities, and high eddy diffusion coefficients (k_zz ≥ 10^{10} cm^2 s^{-1}) are preferred. Probing silicate cloud absorption features in the mid-infrared is needed to confirm the cloud species and break the cloud-metallicity degeneracy.

### Atmospheric dynamics and variability of periodically irradiated tidally locked planets

[2609.38128](https://arxiv.org/abs/2609.38128v1) · 2026-09-29 · Deepayan Banik, Vasilii Pustovoit, Thaddeus D. Komacek et al.

**Theme:** Atmospheric dynamics and climate  
**Why it is included:** Models atmospheric dynamics and synthetic phase curves of variably irradiated tidally locked exoplanets.

Planets on eccentric orbits, circumbinary planets, and planets on polar orbits around gravity-darkened stars receive variable irradiation, but such variably irradiated planets have not been studied from a fundamental dynamical perspective. The authors present a generalized study of the atmospheric response of variably irradiated tidally locked planets using a 1.5-layer shallow-water model forced toward a time-dependent radiative equilibrium, deriving linearized analytic expressions for the mean, amplitude, and phase lag of the response. When the instellation variation and wave timescales match and damping is weak, a resonance occurs, producing a global standing wave mode and a temporarily warmer nightside. Linear and nonlinear simulations show that the hotspot oscillates longitudinally at the forcing frequency and reaches the antistellar point at resonance, with synthetic phase curves inverting in shape at resonance. Among observed systems, they find 11 planets with at least 10% phase curve modulation from variable irradiation, with HAT-P-2b having the largest predicted modulation.

### WINERED Detects a Strong Atmospheric Outflow on the Sub-Neptune GJ 3090b

[2609.14704](https://arxiv.org/abs/2609.14704v1) · 2026-09-13 · Shreyas Vissapragada, Zifan Lin, Annabella Meech et al.

**Theme:** Transmission spectroscopy  
**Why it is included:** Detects He* transmission signal and models the atmospheric outflow of sub-Neptune GJ 3090b.

The authors report the detection of metastable helium (He*) in the atmosphere of the sub-Neptune GJ 3090b at high spectral resolution using two consecutive transits observed with Magellan II/WINERED. They detect peak He* absorptions during transit of 2.033±0.086% (23.6σ) and 1.619±0.122% (13.3σ), respectively, with the first transit affected by a stellar flare near egress. The signal is variable in amplitude and deeper than anticipated by JWST/NIRISS observations, shows no significant Doppler shift, and has a FWHM of 25 km s^{-1}, implicating photoevaporation. Outflow modeling suggests Z_atm ≲ 100× solar, and to match muted JWST and VLT/CRIRES+ spectra the lower atmosphere is likely covered by aerosols. They also find an atmospheric lifetime of ~300 Myr, much shorter than previously reported.

### Revealing the Shiny Nature of Lava Worlds: Small Planet Phase Curves with TESS

[2609.26874](https://arxiv.org/abs/2609.26874v1) · 2026-09-22 · Brandon Park Coy, Michael Zhang, Fei Dai et al.

**Theme:** Emission spectroscopy and phase curves  
**Why it is included:** Measures visible-light phase curves and geometric albedos to characterize lava world atmospheres and clouds.

Recent thermal emission observations suggest that lava worlds have atmospheres on a population level, but these results are degenerate between a thick atmosphere advecting heat to the nightside and a high albedo reflecting incoming radiation. The authors present a population-level analysis of visible-light TESS phase curves of R ≲ 5 R_earth exoplanets, selected using a defined 'Reflection Spectroscopy Metric' that quantifies the relative signal-to-noise of reflected light observations. They report new >3σ detections of TESS phase curve signals of LTT 9779 b and the lava worlds TOI-2431 b, TOI-561 b, 55 Cancri e, K2-141 b, and TOI-1444 b. Using these and previous Kepler and CHEOPS results, they homogeneously derive geometric albedos, revealing that lava worlds generally show high albedos compared to the low geometric albedos measured for hot Jupiters at similar temperatures, supporting a picture of reflective silicate clouds cooling their daysides.

## How the papers fit together

The papers share a focus on using new observational capabilities, especially JWST and TESS, to characterize exoplanet atmospheres and surfaces, and on the interpretive degeneracies that arise. Several studies address rocky 'lava worlds' and whether they possess atmospheres. ([2609.03029](https://arxiv.org/abs/2609.03029v1)) finds that the eclipse depth of TOI-431b is best explained by an atmosphere, while ([2609.30552](https://arxiv.org/abs/2609.30552v1)) reports excess emission for GJ 357 b that is inconsistent with the tested airless and high-mean-molecular-weight atmospheric models. ([2609.31966](https://arxiv.org/abs/2609.31966v1)) finds TOI-2431 b consistent with the zero-albedo, no-redistribution limit, and ([2609.26874](https://arxiv.org/abs/2609.26874v1)) reports high geometric albedos for lava worlds including TOI-2431 b, TOI-561 b, 55 Cancri e, K2-141 b, and TOI-1444 b, supporting reflective silicate clouds. These results differ in whether an atmosphere, a reflective surface, or another explanation is favored, and ([2609.31966](https://arxiv.org/abs/2609.31966v1)) and ([2609.26874](https://arxiv.org/abs/2609.26874v1)) both note the degeneracy between thermal emission and reflected light that longer-wavelength observations may resolve.

A second theme is the role of atmospheric dynamics and chemistry in shaping observable spectra. ([2609.10719](https://arxiv.org/abs/2609.10719v1)) measures a large eastward phase-curve offset for WASP-43b and attributes excess TESS brightness to a low geometric albedo, while ([2609.38128](https://arxiv.org/abs/2609.38128v1)) shows that variable irradiation can produce resonant standing waves and phase-curve modulation in 11 observed planets. ([2609.26432](https://arxiv.org/abs/2609.26432v1)) demonstrates that non-equilibrium alkali kinetics can alter ionisation and magnetic drag in hot Jupiter atmospheres, and ([2609.17894](https://arxiv.org/abs/2609.17894v1)) introduces a graph neural network that emulates disequilibrium chemistry efficiently enough for retrieval pipelines. ([2609.09970](https://arxiv.org/abs/2609.09970v1)) shows that stellar flares can persistently change abundances and spectral features of giant planets, suggesting that static retrievals may be inadequate for active stars.

A third theme concerns the interpretation of spectra from temperate sub-Neptunes and hot Neptunes. ([2609.05264](https://arxiv.org/abs/2609.05264v1)) finds hints of complex molecules in K2-18 b, TOI-732 c, and TOI-270 d but not in the other seven planets surveyed, and ([2609.36206](https://arxiv.org/abs/2609.36206v1)) finds muted features for LTT 9779 b consistent with clouds and a low terminator temperature. ([2609.14704](https://arxiv.org/abs/2609.14704v1)) detects a strong, variable He* outflow from GJ 3090b and infers a short atmospheric lifetime, adding to the picture of atmospheric escape. Across these papers, the abstracts leave open the specific molecular identifications, the nature of clouds and aerosols, and the extent to which stellar activity and non-equilibrium chemistry must be accounted for in future retrievals.

## Reading path for a beginner

**Know first**

- **Transit and secondary-eclipse photometry:** Needed to interpret eclipse depths, phase curves, and brightness temperatures in the observational papers.
- **Radiative transfer and atmospheric retrieval:** Needed to understand how spectra are fitted to infer abundances, temperatures, and clouds.
- **Thermal emission and reflected light:** Needed to separate brightness temperature, geometric albedo, and heat redistribution in phase-curve and eclipse analyses.
- **Chemical equilibrium and disequilibrium kinetics:** Needed for the modeling papers on quenching, ionisation, and flare-driven chemistry.
- **Global atmospheric circulation:** Needed to interpret phase-curve offsets, hotspot positions, and shallow-water dynamics.

**Read in this order**

1. [The First Hubble Detection of a Secondary Eclipse from a Rocky Exoplanet: the 5.4-hour planet TOI-2431 b](https://arxiv.org/abs/2609.31966v1)
   - Why now: Starts from a single rocky-planet secondary eclipse and introduces brightness temperature, flux ratios, and albedo assumptions with minimal modeling background.
   - Goal: Explain how the joint TESS+HST fit yields a brightness temperature and why it is consistent with the zero-albedo, no-redistribution limit.
2. [JWST MIRI reveals a potential atmosphere on the ultra-hot rocky planet TOI-431b](https://arxiv.org/abs/2609.03029v1)
   - Why now: Extends the single-eclipse rocky-planet picture to a lava world and tests whether an atmosphere is needed beyond a bare-rock model.
   - Goal: State why the measured brightness temperature ratio favors an atmosphere over a zero-albedo bare rock.
3. [Hot Rocks Survey VI: An anomalously hot dayside for the rocky planet GJ 357 b](https://arxiv.org/abs/2609.30552v1)
   - Why now: Adds a multi-wavelength, multi-dataset global analysis of a rocky planet and shows where simple airless and atmospheric models fail.
   - Goal: Identify the measured eclipse depth, the reference temperature, and the possible explanations for the discrepancy.
4. [Revealing the Shiny Nature of Lava Worlds: Small Planet Phase Curves with TESS](https://arxiv.org/abs/2609.26874v1)
   - Why now: Moves from individual rocky planets to a population-level phase-curve analysis, introducing geometric albedo and reflective silicate clouds.
   - Goal: Explain how TESS phase curves separate a thick atmosphere from a high albedo and why lava worlds appear reflective.
5. [WASP-43b TESS Phase Curve Mapping: Evidence for a Hot Interior](https://arxiv.org/abs/2609.10719v1)
   - Why now: Applies phase-curve mapping to a hot Jupiter, introducing phase-curve offsets and the emission-versus-reflection degeneracy.
   - Goal: Describe what the eastward offset and excess TESS brightness imply about clouds, albedo, and circulation.
6. [Atmospheric dynamics and variability of periodically irradiated tidally locked planets](https://arxiv.org/abs/2609.38128v1)
   - Why now: Generalizes phase-curve dynamics to periodically irradiated tidally locked planets and explains resonant hotspot behavior.
   - Goal: Explain when resonance occurs and how it changes the phase-curve shape and nightside temperature.
7. [Cool, Cloudy Nights on an Ultrahot Neptune: A Panchromatic NIRISS/NIRSpec Transmission Spectrum of LTT 9779 b](https://arxiv.org/abs/2609.36206v1)
   - Why now: Uses a panchromatic transmission spectrum and retrievals to show how clouds, metallicity, and temperature are inferred and degenerate.
   - Goal: Summarize the evidence for clouds and the cloud-metallicity degeneracy in LTT 9779 b.
8. [A Homogeneous Survey of JWST MIRI Transmission Spectra of 10 Exoplanets](https://arxiv.org/abs/2609.05264v1)
   - Why now: Broadens transmission spectroscopy to a homogeneous MIRI survey of ten planets and tests the significance of molecular features.
   - Goal: Explain how the survey distinguishes molecular absorption from instrument systematics and why specific molecule identifications remain uncertain.
9. [WINERED Detects a Strong Atmospheric Outflow on the Sub-Neptune GJ 3090b](https://arxiv.org/abs/2609.14704v1)
   - Why now: Introduces atmospheric escape and variable He* absorption, connecting transmission spectra to outflow and aerosol coverage.
   - Goal: Describe the evidence for photoevaporation and why the lower atmosphere is likely aerosol-covered.
10. [Can the Long-Term Impact of Stellar M-Dwarf Flares Alter the Spectral Features of a Giant Gaseous Exoplanet?](https://arxiv.org/abs/2609.09970v1)
   - Why now: Adds time-dependent stellar forcing and photochemistry, showing that flare activity can change or erase spectral features.
   - Goal: Explain how recurrent flares alter CH4, CO2, SO2, and H2O abundances and why static retrievals may be inadequate.
11. [Transport and Thermochemical Kinetics of Alkali Species in Hot Jupiter Atmospheres: Implications for Magnetic Models](https://arxiv.org/abs/2609.26432v1)
   - Why now: Introduces thermochemical kinetics of alkali species and magnetic coupling, building on disequilibrium chemistry concepts.
   - Goal: Explain where ion quenching occurs and how non-equilibrium ionisation affects magnetic drag and circulation.
12. [Graph neural networks for exoplanet atmospheres](https://arxiv.org/abs/2609.17894v1)
   - Why now: Closes with a machine-learning surrogate for disequilibrium chemistry, requiring the chemistry and retrieval background from earlier papers.
   - Goal: Explain how the graph neural network represents species and reactions and why it improves on a U-Net surrogate.

**Open question:** How can observations distinguish reflective clouds, thick atmospheres, and wavelength-dependent surface emissivity on rocky and ultra-short-period planets when current models remain degenerate?

## Coverage and limits

- 156 papers found, 156 screened: 47 included, 30 borderline, 79 excluded.
- Included but not summarised, over the size limit: [2609.08960](https://arxiv.org/abs/2609.08960v1), [2609.12240](https://arxiv.org/abs/2609.12240v1), [2609.16115](https://arxiv.org/abs/2609.16115v1), [2609.21810](https://arxiv.org/abs/2609.21810v1), [2609.20923](https://arxiv.org/abs/2609.20923v2), [2609.09278](https://arxiv.org/abs/2609.09278v1), [2609.09893](https://arxiv.org/abs/2609.09893v1), [2609.37722](https://arxiv.org/abs/2609.37722v1), [2609.34635](https://arxiv.org/abs/2609.34635v3), [2609.13051](https://arxiv.org/abs/2609.13051v1), [2609.25784](https://arxiv.org/abs/2609.25784v2), [2609.10695](https://arxiv.org/abs/2609.10695v1), [2609.16834](https://arxiv.org/abs/2609.16834v1), [2609.35607](https://arxiv.org/abs/2609.35607v1), [2610.02245](https://arxiv.org/abs/2610.02245v1), [2609.17675](https://arxiv.org/abs/2609.17675v2), [2609.07278](https://arxiv.org/abs/2609.07278v1), [2609.03144](https://arxiv.org/abs/2609.03144v1), [2609.35721](https://arxiv.org/abs/2609.35721v2), [2609.27622](https://arxiv.org/abs/2609.27622v1), [2609.22634](https://arxiv.org/abs/2609.22634v1), [2609.20155](https://arxiv.org/abs/2609.20155v2), [2609.21706](https://arxiv.org/abs/2609.21706v1), [2609.37982](https://arxiv.org/abs/2609.37982v2), [2609.04597](https://arxiv.org/abs/2609.04597v1), [2609.32044](https://arxiv.org/abs/2609.32044v1), [2609.36697](https://arxiv.org/abs/2609.36697v1), [2609.05619](https://arxiv.org/abs/2609.05619v1), [2609.22653](https://arxiv.org/abs/2609.22653v2), [2609.01577](https://arxiv.org/abs/2609.01577v1), [2609.02577](https://arxiv.org/abs/2609.02577v2), [2609.19131](https://arxiv.org/abs/2609.19131v2), [2609.31859](https://arxiv.org/abs/2609.31859v1), [2609.38566](https://arxiv.org/abs/2609.38566v1), [2609.25540](https://arxiv.org/abs/2609.25540v1).
- Borderline, worth a look: [2609.10688](https://arxiv.org/abs/2609.10688v2), [2609.36291](https://arxiv.org/abs/2609.36291v1), [2609.05599](https://arxiv.org/abs/2609.05599v1), [2609.35676](https://arxiv.org/abs/2609.35676v2), [2609.26917](https://arxiv.org/abs/2609.26917v1), [2609.37597](https://arxiv.org/abs/2609.37597v2), [2609.28001](https://arxiv.org/abs/2609.28001v1), [2609.22982](https://arxiv.org/abs/2609.22982v1), [2609.04944](https://arxiv.org/abs/2609.04944v2), [2609.20748](https://arxiv.org/abs/2609.20748v1), [2609.01790](https://arxiv.org/abs/2609.01790v1), [2609.07818](https://arxiv.org/abs/2609.07818v1), [2609.36160](https://arxiv.org/abs/2609.36160v1), [2609.23091](https://arxiv.org/abs/2609.23091v1), [2609.35747](https://arxiv.org/abs/2609.35747v1), [2609.03568](https://arxiv.org/abs/2609.03568v1), [2609.20880](https://arxiv.org/abs/2609.20880v1), [2609.37909](https://arxiv.org/abs/2609.37909v1), [2609.20611](https://arxiv.org/abs/2609.20611v1), [2609.04318](https://arxiv.org/abs/2609.04318v3), [2609.09803](https://arxiv.org/abs/2609.09803v1), [2609.17792](https://arxiv.org/abs/2609.17792v1), [2609.19133](https://arxiv.org/abs/2609.19133v2), [2609.24970](https://arxiv.org/abs/2609.24970v1), [2609.09329](https://arxiv.org/abs/2609.09329v1), [2609.13107](https://arxiv.org/abs/2609.13107v1), [2609.17273](https://arxiv.org/abs/2609.17273v1), [2609.25234](https://arxiv.org/abs/2609.25234v1), [2609.13514](https://arxiv.org/abs/2609.13514v1), [2609.05413](https://arxiv.org/abs/2609.05413v2).
- Based on titles and abstracts only. No full paper was read.
- arXiv keyword search misses papers that use other words for the topic.
