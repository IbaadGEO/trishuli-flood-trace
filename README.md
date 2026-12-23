<div align="center">

# Trishuli Flood Trace

**3D reconstruction of the debris flow and flood of the 26th of August 2026, from Langtang Lirung to Devghat, Nepal**

[![Live map](https://img.shields.io/badge/live_map-trishuli--flood--trace.vercel.app-c8432b?style=flat-square)](https://trishuli-flood-trace.vercel.app) ![Data: public and cited](https://img.shields.io/badge/data-public_%26_cited-2f9e44?style=flat-square) [![Code: MIT](https://img.shields.io/badge/code-MIT-868e96?style=flat-square)](LICENSE)

<a href="https://trishuli-flood-trace.vercel.app"><picture>
  <source type="image/avif" media="(prefers-reduced-motion: no-preference)" srcset="docs/media/map_run.avif">
  <img src="docs/media/app.jpg" width="100%" alt="3D map following the estimated flood front from the Lirung massif through the Lende Khola and Bhote Koshi gorges to Malekhu, with event captions and the time below">
</picture></a>

<sub>Estimated flood front from the Lirung massif to Malekhu.</sub>

| **203&nbsp;km** | **7** | **8** | **17** |
|:---:|:---:|:---:|:---:|
| river route | river gauges | timing windows | dated events |

**[Open the live map](https://trishuli-flood-trace.vercel.app)** · [Arrival times](#arrival-times) · [Sites](#before-and-after-by-site) · [Method](#method) · [Simulations](#published-simulations) · [References](#references)

<sub>By [Ibaad Sidik](https://github.com/IbaadGEO)</sub>

</div>

On the 26th of August 2026, about 100 million m³ of rock and glacier ice detached from the Langtang Lirung massif in Nepal. It became a debris flow, crossed the China–Nepal border at Gyirong Port and continued as a flood down the Bhote Koshi and Trishuli. This project estimates when the front reached each point along 203 km of river, from gauge records, a seismic signal, a port camera and satellite mapping. All times are Nepal time (NPT).

## Main results

- The front reached Gyirong Port, 21 km along the route, about 7 minutes after the 08:37 seismic signal (Guo et al., 2026).
- Gauges at Rasuwagadhi, Syabrubesi and Betrawati stopped transmitting between 08:40 and 09:30, which brackets the arrival in the upper valley.
- Four gauges further downstream recorded the rise of the wave. It reached Devghat between 14:30 and 14:40, about 6 hours after the signal.
- The estimated arrival agrees with one of two independent reports. It is about 7 minutes later than the other, at Mugling.
- By the 7th of November 2026, 1,459 deaths had been reported in Nepal and 5,285 people were still missing (The Guardian, 7 November 2026). These figures are provisional.

## Arrival times

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/media/descent-dark.svg">
  <img src="docs/media/descent-light.svg" width="100%" alt="River profile from 3,755 m at the source to 179 m at Devghat, 203 km downstream, with arrival times: Lirung massif 08:37, Gyirong Port 08:44, Syabrubesi 08:50 to 09:00, Betrawati 09:20 to 09:30, Galchhi 10:20 to 10:30, Malekhu 11:10 to 11:20, Kali Khola 13:10 to 13:20 and Devghat 14:30 to 14:40.">
</picture>

| Location | Distance | Arrival (NPT) | Evidence |
|---|---:|:---:|---|
| Lirung massif | 0 km | 08:37 | Seismic signal, used as the time reference |
| Gyirong Port | 21 km | 08:44 | Port camera, clock not independently verified |
| Syabrubesi | 34 km | 08:50–09:00 | Gauge stopped transmitting |
| Betrawati | 67 km | 09:20–09:30 | Gauge stopped transmitting |
| Galchhi | 101 km | 10:20–10:30 | Gauge rise |
| Malekhu | 122 km | 11:10–11:20 | Gauge rise |
| Kali Khola | 169 km | 13:10–13:20 | Gauge rise |
| Devghat | 203 km | 14:30–14:40 | Gauge rise |

<sub>Gauge data: Acharya and Paudel (2026) and NDRRMA (2026c). Where a gauge stopped transmitting, the window assumes that the flood caused the loss.</sub>

<img width="100%" src="docs/media/charts.webp" alt="Three charts: estimated front position with evidence windows, channel elevation profile, and gauge hydrographs from the DHM ten-minute record">

Xu (2026) attributes this first wave to the debris flow itself, possibly with a brief breach of debris deposited across the river. The barrier lakes formed during the event were mapped on the 28th of August and began to overflow that afternoon.

## Before and after, by site

### Source: Langtang Lirung

<img src="docs/media/wipe_source.webp" width="560" alt="Collapse source on the Lirung massif before and after. A bare failure surface replaces glacier ice.">

The failure began on the north side of the massif at about 5,150–5,200 m (Roy et al., 2026; Li, H. et al., 2026; Clarke et al., 2026). The detached body covered about 0.72 km² (Guo et al., 2026). Published central estimates of its volume range from 99 to 132 million m³.

The USGS (2026a) catalogue lists a magnitude 5.2 landslide signal at 08:37. It is used here as the time reference, because the start of the failure cannot be read from the signal (Guo et al., 2026). Distances start where the debris entered the river channel, at about 3,755 m. The descent from the source to the channel is not timed.

### Border crossing, km 21

<img src="docs/media/wipe_timure.webp" width="560" alt="Rasuwagadhi–Timure confluence before and after. Riverside buildings are gone and the channel is much wider.">

The mass had become a debris flow by about 4,000 m. It reached Gyirong Port after roughly 22 km and 3,400 m of descent, at 10:59 Beijing time on the port's surveillance camera (Guo et al., 2026). Part of the flow moved about 2 km up the side valley into China (Guo et al., 2026; Clarke et al., 2026). Copernicus EMS graded 372 building points in its Timure mapping area as destroyed.

### Syabrubesi, km 34

<img src="docs/media/wipe_syabrubesi.webp" width="560" alt="Syabrubesi before and after. Flood deposits cover the low ground where the bazaar stood.">

The gauge last transmitted at 08:50. Flood deposits cover the site of the bazaar, and Copernicus EMS graded 323 building points as destroyed. Below Syabrubesi the flow deposited its coarsest rock and continued as a more dilute flood (Clarke et al., 2026).

### Bidur and Trishuli Bazaar, km 75

<img src="docs/media/wipe_bidur.webp" width="560" alt="Bidur and Trishuli Bazaar before and after. A broad sheet of sediment replaces the river and canal.">

The estimated arrival is between 09:34 and 09:44, interpolated from the Betrawati and Galchhi gauges. Sediment replaced the river and its canal. Copernicus EMS graded 2,479 building points in its wider Bidur mapping area as destroyed.

## Method

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/media/method-dark.svg">
  <img src="docs/media/method.svg" alt="Left: five stages, from observations to evidence windows, interpolation, uncertainty and 3D display. Right: distance along the route against time, with eight evidence windows, the interpolated arrival, the earliest to latest envelope and two reports used as checks.">
</picture>

Eight timing windows were placed along the river route. Arrival is interpolated linearly between their midpoints, with an earliest and a latest estimate from the window limits. Each flooded pixel takes the time of its nearest point on the river. The result is an interpolation of evidence and does not simulate the flow.

Two reports were excluded from the interpolation and used as checks. The loss of the Rasuwagadhi gauge is consistent with it. Nepal's hydrological centre (CHWRR, 2026) reports the wave crossing Mugling by 13:00, against an estimate of about 13:07. Both are shown on the map.

Every timing decision is in [METHODS.md](METHODS.md), and the evidence windows are in [anchors.csv](anchors.csv).

| Layer | Status | Source |
|---|---|---|
| Flood extent, affected buildings, barrier lakes, detachment zone | Observed (satellite interpretation, 26–28 August) | UNITAR-UNOSAT (2026a, 2026b) |
| Landslides, building and road damage | Observed (photo-interpreted, four mapping areas) | Copernicus EMS (2026) |
| River stage at seven gauges | Observed (ten-minute record) | Acharya and Paudel (2026); NDRRMA (2026c) |
| Seismic signal time | Observed | USGS (2026a) |
| Arrival at Gyirong Port | Reported (camera) | Guo et al. (2026) |
| Arrival along the rest of the route | **Estimated** between evidence windows | This project |
| Channel elevation profile | **Derived** from the GLO-30 elevation model | This project |
| Source size, volume, precursors, weather | Reported, with ranges where studies differ | See references |

## Published simulations

The app includes animations from two independent modelling studies, with the authors' caveats. They were not used for the arrival times.

<table>
<tr>
<td width="56%"><img src="docs/media/sim_huang_s7.webp" alt="Simulated flow height of rock, ice and water from the source to Gyirong, first ten minutes"><br><b>First ten minutes.</b> Rock–ice–water flow model (r.avaflow) from an imposed 200 million m³ release. With frictional melting the flow reaches Gyirong at 457 s, against the authors' benchmark of 458 s. Runs without melting take 593 s or more.<br><sub>Huang, Chen and Wang (2026), Movie S7, CC BY 4.0. Paper in preparation.</sub></td>
<td width="44%"><img src="docs/media/sim_park_gorge.webp" alt="Oblique 3D view of a simulated flow from the source to Syabrubesi"><br><b>Upper gorge, first 24 minutes.</b> 30 m rock–ice flow model from the source to Syabrubesi. Flow thickness is exaggerated four times.<br><sub>Park (2026), v2.0.0, CC BY 4.0. Preprint, not peer reviewed.</sub></td>
</tr></table>

<sub>Shown at 2× speed as animated WebP. The app plays the original files, and two further full-corridor animations by Park.</sub>

## Reports published during the flood

<img src="docs/media/reporting.jpg" width="320" align="right" alt="Reporting tab at 13:12 NPT, with 3 of 6 reports published: a Xinhua report with a note on what was unconfirmed at the time, and the earlier Red Cross field report">

The Reporting tab lists six news and responder reports at the time each version was published. Publication times come from archived copies or from records with no later edits. Early explanations that were later replaced, such as a glacial lake outburst, are labelled as unconfirmed at the time.

The image shows the tab at 13:12, when three of the six had been published.

<br clear="right">

## Live map

The [map](https://trishuli-flood-trace.vercel.app) has 17 dated events, six before-and-after image pairs, stage records from the gauges and a time slider. It holds no names or personal details of victims.

<details>
<summary>Full app view</summary>

<img src="docs/media/app.jpg" alt="Full app: 3D map with the flood front near Betrawati, evidence panel on the right, event list and charts along the bottom">

</details>

It is written in plain JavaScript with MapLibre GL JS 6.17 and SVG charts, has no build step and is hosted on Vercel. The data pipeline is in Python (rasterio, GeoPandas, Shapely, NumPy, SciPy). Terrain is Copernicus GLO-30 via Mapterhorn, and the basemap is EOxCloudless 2025.

## Run it

```bash
python -m http.server 5173 -d web
```

Then open http://localhost:5173. Steps for rebuilding the data from the public inputs are in [METHODS.md](METHODS.md#reproducing). All sources, versions and licences are in [sources.csv](sources.csv).

<sub>Before-and-after imagery: collapse source, EOxCloudless 2025 (10 m mosaic) and Planet Pelican, 29 Sep 2026; border and Timure, PlanetScope, 27 May 2026 and Planet Pelican, 1 Sep 2026; Syabrubesi, PlanetScope, 27 May 2026 and Vantor WorldView Legion, 7 Sep 2026; Bidur, Vantor WorldView Legion, 5 Feb 2026 and Vantor WorldView-2, 8 Sep 2026. Imagery © Planet Labs PBC (Crisis Response Program) and © Vantor (Open Data Program), CC BY-NC 4.0; EOxCloudless 2025 by EOX IT Services GmbH, CC BY-NC-SA 4.0. Cropped, warped and contrast-stretched. Scene IDs are in <a href="web/data/sites.json"><code>web/data/sites.json</code></a>. The figures are drawn by <a href="docs/descent_figure.py"><code>descent_figure.py</code></a> and <a href="docs/method_figure.py"><code>method_figure.py</code></a>, and the app images are recorded by <a href="docs/record_media.py"><code>record_media.py</code></a>.</sub>

## References

<details>
<summary><b>27 sources</b>: research papers, agency reports, imagery and records</summary>

**Research papers, preprints and reports**

- Acharya, S. and Paudel, A. (2026) *The Bhote Koshi-Trishuli flash flood of 26 August 2026, Rasuwa, Nepal: data and analysis code*. Version 3.0.0. Zenodo. doi:10.5281/zenodo.22679444.
- Clarke, B., Zachariah, M., Davies, B., Hock, R., Immerzeel, W. et al. (2026) *Rapid warming in the Himalaya exacerbates geohazard cascades beyond adaptation limits*. World Weather Attribution scientific report No. 92 (corrected 28 September 2026). doi:10.25560/136420.
- Guo, L., Xu, J., Wang, Y. et al. (2026) 'Progressive entrainment transformed a high-elevation ice–rock avalanche in Nepal into the 26 August debris flow in Gyirong, Xizang' [in Chinese], *Chinese Science Bulletin*, published online 1 September 2026. doi:10.1360/CSB-2026-1255.
- Huang, S., Chen, C.-M. and Wang, B. (2026) *Datasets and analysis scripts for 'The first minutes of the 2026 Nepal rock-ice avalanche and flash flood'*. Zenodo. doi:10.5281/zenodo.22884627.
- Li, H., Li, P., Hu, K., Liu, J., Liu, S., Kang, S., Su, P. and You, Y. (2026) 'The 26 August 2026 Chhochen Khola ice-rock avalanche–debris flow cascade on the Nepal–China border: dynamics, numerical computation, and causes', *Journal of Mountain Science*, 23(10), pp. 4663–4681. doi:10.1007/s11629-026-1482-y.
- Li, R. (2026) 'When a high-mountain slope failure cascades downstream: physical footprint and evolving exposure of the 2026 Gyirong mixed rock–ice cascade', *arXiv* preprint 2609.04563.
- Park, H. (2026) *Langtang 2026 rock-ice avalanche and flood: revised simulation animations and supporting outputs*. Version 2.0.0. Zenodo. doi:10.5281/zenodo.22566624.
- Roy, P., Majumdar, R., Chauhan, P. et al. (2026) '26 August 2026 rock–ice avalanche in Nepal: rapid assessment of the cascading disaster using satellite data', *Journal of the Indian Society of Remote Sensing*, 54(13), pp. 4901–4909. doi:10.1007/s12524-026-02611-x.
- Xu, D. (2026) 'The 26 August 2026 Langtang Lirung ice–rock avalanche and its transboundary cascade: a multi-source observational reconstruction in the Bhote Koshi basin', *EarthArXiv* preprint, version 2. doi:10.31223/X56793.

**Agency reports, mapping and records**

- CHWRR (2026) *Assessment Report II: Rasuwa-Bhote Koshi Flood Event 2026* (revised 13 September 2026). Kathmandu: Centre for Hydrological Warning and Risk Reduction, Government of Nepal.
- Copernicus EMS (2026) *EMSR927: Flood in Nepal, grading products for AOI01, AOI02, AOI03 and AOI05*. © 2026 European Union. Available at: https://mapping.emergency.copernicus.eu/activations/EMSR927/.
- ICIMOD (2026) *Second major Himalayan flood in seven weeks raises new questions about mountain risk*. Press release, 13 October 2026. Kathmandu: ICIMOD.
- International Charter Space and Major Disasters (2026) *Activation 1052: Flood in Nepal*.
- NDRRMA (2026a) *Rapid Damage and Needs Assessment: Rasuwa-Bhotekoshi Flood 2026*. Kathmandu: National Disaster Risk Reduction and Management Authority.
- NDRRMA (2026b) *Situation Report 19*, 20 September 2026. Kathmandu: NDRRMA.
- NDRRMA (2026c) *BIPAD portal river-station register and stage record, Trishuli at Furke Khola (Malekhu), station 261*. Available at: https://bipadportal.gov.np/.
- UNITAR-UNOSAT (2026a) *Product 4256: flood extent, affected buildings, detachment zone and barrier lakes, Rasuwa, Nepal (FL20260826NPL)*. Available at: https://unosat.org/products/4256.
- UNITAR-UNOSAT (2026b) *Product 4260: satellite-detected barrier lakes*. Available at: https://unosat.org/products/4260.
- USGS (2026a) *M 5.2 landslide, Nepal–China border region (us7000tbwb)*. ANSS Comprehensive Catalog.
- USGS (2026b) *M 4.2 landslide signal (us7000tc90)*. ANSS Comprehensive Catalog.

**Imagery, terrain and media**

- ESA (2026) *Nepal flash flood imaged by satellites*. Sentinel-2 (24 August) and Landsat 9 (26 August) renderings, published 31 August 2026.
- EOX IT Services GmbH (n.d.) *EOxCloudless 2025*. CC BY-NC-SA 4.0. Available at: https://cloudless.eox.at.
- Mapterhorn (n.d.) *Terrain tiles* (Copernicus GLO-30 DEM; © DLR e.V. 2010–2014 and © Airbus Defence and Space GmbH 2014–2018, provided under COPERNICUS by the EU and ESA). Available at: https://mapterhorn.com.
- OpenStreetMap contributors (2026) *Waterways, Bhote Koshi–Trishuli corridor*. ODbL 1.0.
- Planet Labs PBC (2026) *Crisis Response Program: nepal-flash-flood-2026-08-26*. Source Cooperative. CC BY-NC 4.0.
- Vantor (2026) *Open Data Program: Nepal-Flooding-Aug-2026*. CC BY-NC 4.0.
- Wikimedia Commons (2026) *Mudslide at Gyirong Port 1.webm* (revision 1279062472).

Accessed 8–9 November 2026. Links, versions and licences for every source are in [sources.csv](sources.csv). Secondary summaries used for cross-checks (Wikipedia timeline; The Guardian, 7 November 2026) are listed there too.

</details>

## Notices

This is a learning project.

## Licence

© 2026 Ibaad Sidik. The original code and project text are my work; the cited data, imagery and simulations remain the work of their respective creators.

Code: [MIT](LICENSE). Data and imagery keep their sources' terms, several of them non-commercial; see [DATA-LICENCES.md](DATA-LICENCES.md). The animations and images in `docs/media/` are screen recordings of the app and adaptations of the imagery and simulations credited above, shared under the same terms.
