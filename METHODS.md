# Methods

Trishuli Flood Trace is created and maintained by **Ibaad Sidik**. © 2026 Ibaad Sidik for the original code and project text. Code is licensed under [MIT](LICENSE); third-party material retains the [licences and credits of its sources](DATA-LICENCES.md).

This project reconstructs the 26 August 2026 rock-ice avalanche, debris flow and flood that travelled from the Lirung massif (Langtang) down the Lende Khola, Bhote Koshi and Trishuli to the Narayani at Devghat. It uses public, citable data (see `sources.csv`). Arrival times are interpolated between observations. The flow itself is not modelled, and the arrival times have not been validated beyond the checks below.

## Observed and constructed elements

| Element | Status |
|---|---|
| Mapped extent (UNOSAT 4256) | Observed: preliminary satellite interpretation (Sentinel-2, Planet; 26–28 Aug), not field-validated |
| Mapped landslides, building and road grading (Copernicus EMS EMSR927) | Observed: photo-interpreted, within four mapped areas only. Shown separately, never timed |
| Gauge stage series (DHM, ten-minute) | Observed: instrument record archived on Zenodo (10.5281/zenodo.22679444). Stage is relative to each station's datum, not water depth |
| Barrier lakes (UNOSAT 4260) | Observed on 28 Aug (Cartosat-3). Formed during the disaster cascade; mapped on 28 Aug |
| Progression marker, extent reveal, implied rate | **Constructed** (below) |
| Channel elevation profile | **Derived** from a DEM (below), not a surveyed bed |

## Route

1. OSM waterways in the corridor (Overpass) form an undirected graph. Dijkstra's shortest path runs from the node nearest a source reference point to the node nearest the Devghat gauge. The reference point is the UNOSAT detachment-zone centroid rounded to 0.001° (28.289° N, 85.521° E); the nearest river node is at 28.29014° N, 85.51192° E, 898 m away (`meta.json` → `origin`).
2. The route origin is therefore ~0.9 km from the source reference, at ~3,750 m DEM elevation, while the failure began at ~5,100–5,200 m. **The source-to-channel runout is not part of the route and is not timed.** The map draws it as a dashed red line: the shortest gap (~209 m) from the UNOSAT detachment-zone edge to the route origin, a schematic link, not a mapped flow path. Distances ("km along route") start at the route origin.
3. The path is densified to 40 m spacing. Each evidence point is then placed at its nearest route point; the offset is recorded as `snap_m` in `anchors.csv` (4–223 m for the gauges, 296 m for the Mugling check). Shortest-path routing does not verify hydrological direction or the event's actual flow path at confluences.

## Timing evidence

All times are minutes after the 08:37 NPT seismic signal. That signal is a **time reference**, not the measured start of the failure: Guo et al. (2026) caution that neither the catalogue time nor the waveform can be equated with physical initiation.

Each piece of evidence is a time **window** (`anchors.csv`), typed by what it actually constrains. The `basis` column gives its strength (observed, reported, inferred or assumed) and `bound_reason` gives the reason for each limit:

| Evidence type | Basis | Meaning |
|---|---|---|
| Seismic origin time | assumed | USGS us7000tbwb, 02:52:10 UTC = 08:37 NPT. Applied at the route origin with a 0–2 min window, an assumption since the runout is untimed |
| Impact (surveillance camera) | reported | Gyirong Port surveillance video, 10:59 Beijing time = 08:44 NPT (Guo et al. 2026, peer reviewed; CHWRR gives the same time); camera clock not independently verified (±1 min window, a chosen margin) |
| Telemetry loss | inferred | Destroyed gauge (Syabrubesi, Betrawati): last transmission → next report absent. Brackets arrival **only if** the flood caused the loss |
| Rising-wave onset | observed | Gauge (Galchhi, Malekhu, Kali Khola, Devghat): last sample at local background → first clearly risen sample. Malekhu (Phurke) is from the BIPAD river record (station 261, series 31967): background 3.35 m at 11:10, risen 3.96 m at 11:20, then lost after 11:40 |

These are reports used **only as checks**, never fitted:

| Report | Check result |
|---|---|
| Rasuwagadhi telemetry loss (08:40–08:50) | consistent |
| Malekhu/Phurke warning-level crossing 11:26 (CHWRR) | consistent with the gauge's own record: warning 7.0 m crossed 11:20–11:30, danger 8.0 m 11:30–11:40 |
| "Crossed Mugling" 13:00 (CHWRR; upper bound) | **conflict with the interpolation**, which puts the front at Mugling ~13:07. The Kali Khola gauge onset ~3 km downstream (13:10–13:20) is consistent with the report. The map keeps the gauge windows |

Peaks, threshold crossings, alerts and forecasts appear in the chronology but never constrain the timing.

## Interpolation

- The estimated minute at each route point is a piecewise-linear interpolation of window **midpoints** against route distance.
- Interpolating the window **earliest** and **latest** values gives a deterministic scenario envelope. It is not a statistical confidence interval, and it ignores route and location uncertainty.
- The "implied average rate" is the slope of this interpolation: a reach-average rate implied by the chosen windows, **not** a measured flow velocity or wave celerity.

## Extent reveal

1. UNOSAT 4256 extent polygons are rasterised on a Web Mercator zoom-12 grid (~34 m, `all_touched=True`).
2. Each pixel takes the estimated minute of its **nearest route point** (Euclidean). Pixels more than 3 km from the route are dropped.
3. Pixels inside the UNOSAT detachment zone, or whose nearest route point is the route origin, are source or runout ground upstream of the timed route (~223 ha). They are shown as **untimed** grey, never animated, and the hover tooltip labels them untimed.
4. The reveal is **cumulative**: once revealed, a pixel stays. This is the mapped affected footprint appearing at its estimated time, not instantaneous inundation or depth. The fade from pale to brown over 25 min is illustrative only.

Known limits: nearest-point assignment can mis-time pixels across meander necks, on tributary backwater or on slope deposits, and the 3 km cutoff is an inclusion rule, not a connectivity test. Rasterisation and clipping make the revealed total (~6,491 ha timed + 223 ha untimed) about 3.4% larger than UNOSAT's vector area (6,491 ha). The vector area is the observational figure; the raster totals are display-derived. Tributary backflow (for example ~2 km up the side valley at the border) is documented in the sources but not reconstructed.

## Channel elevation profile

Copernicus GLO-30 DEM via Mapterhorn tiles (sampled on a zoom-12 grid, ~34 m pixels), a 3×3 minimum filter at each route point, then forced non-increasing downstream (`np.minimum.accumulate`) for display. Real channel beds have pools, steps and local adverse slopes, so this is **not** a bed survey. "m above DEM channel" in the tooltip uses this conditioned profile.

## Imagery

- The "before" and "after" layers are per-pixel **median** composites of the rendered Sentinel-2 L2A true-colour (TCI) assets. Pixels are kept if the scene classification is not cloud, shadow or cirrus and the blue band is below 150; the bright pixels are a fallback only. They use up to 16 scenes nearest the event within the windows shown in the app.
- They are for orientation only, not a reflectance change-analysis product.
- The before/after site pairs (`sites.py`) are cut from scenes of different native resolution (0.35–10 m, as labelled) and resampled to a common 1,200 px grid, so each crop is 1.7–2.7 m per pixel. Finer detail in the high-resolution scenes is not shown.
- Gaps in "after" show the 2025 EOxCloudless basemap, which is pre-event.
- `imagery.py` now writes the Sentinel-2 scene IDs used and its processing parameters to `s2.json`. The published composite was made before this change, so its scene IDs are not yet recorded; they will be on the next imagery run. Per-pixel observation counts are not exported.

## Reports published during the flood

The Reporting tab shows reports that news outlets and responders published during the flood (`web/data/reporting.json`). Each card appears at the time that **version** became public, not the time of the events it describes. News pages were revised through the day, so every summary is taken from an Internet Archive capture, or from a record that shows it was not edited afterwards (the IFRC field report, whose created and last-updated times are identical). The time comes from the timestamp printed in that capture, or from its page metadata, and the capture time is an upper bound. Explanations later shown to be wrong (for example a glacial lake outburst) are labelled "unconfirmed at the time" rather than removed. Reports published after 18:43 are kept in a separate "Later coverage" list. Broadcast clips are not included because no on-air times could be verified, and gaps are left empty. A status line gives the feed time and the wait until the next report, and each card shows how long ago it was published.

## Reproducing

Python 3.13.

```bash
pip install -r requirements.txt
python -P build.py      # data; downloads are cached in raw/ (not committed)
python -P imagery.py    # imagery (~40 min)
python -P sites.py      # before/after site images
python -P docs/method_figure.py   # README method figure, from web/data/meta.json
python -P docs/record_media.py    # README images of the app; also needs playwright and Google Chrome
```

Inputs placed by hand in `raw/`: the EMSR927 grading "vectors" zips, unzipped (`raw/ems/`), the UNOSAT 4256 geodatabase `FL20260826NPL.gdb.zip`, unzipped (`raw/unosat/`), and the Zenodo 22679444 archive `zenodo_upload.zip`, unzipped into `raw/zenodo/extracted/`. `build.py` stops with instructions if one is missing, checks that the UNOSAT and EMS layers are in WGS 84, and refuses to run if any input listed in `inputs_manifest.json` is missing, added or changed (use `--update-manifest` after a deliberate change, and once on a fresh clone, because the OSM and terrain downloads are fetched new and may differ slightly from the ones I used). The manifest covers the downloaded zips, the extracted files the build reads and the cached DEM tiles (`raw/dem/`); a folder's hash is the SHA-256 of its `sha256  relative/path` lines.

The Malekhu (Phurke) readings came from the BIPAD river API, which serves the current record and can change. The saved response is hashed in `inputs_manifest.json` with its request URL and retrieval date, and the 26 August readings are kept in `archive/bipad_malekhu_261_20260826.csv`.
