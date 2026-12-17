# laserchicken public API (subset used in workflows)

```python
import laserchicken as lc
```

## Load and export

- `lc.load(path, format=None)` -> point cloud. Format inferred from extension (`las`, `laz`, `ply`).
- `lc.export(point_cloud, path, format=None, overwrite=False)`. Raises if the file exists and `overwrite=False`.

## Normalize

- `lc.normalize(point_cloud, cell_size=None)`: adds the attribute `normalized_height`
  in place. `cell_size` (meters) sets the grid cell used to find the local ground
  minimum; `None` treats the whole cloud as one cell.

## Filter

- `lc.select_polygon(point_cloud, polygon_string, read_from_file=False)`: crop with a
  WKT polygon (or a `.wkt`/`.shp` file when `read_from_file=True`). Returns a new cloud.
- `lc.select_above(point_cloud, attribute, threshold)`: points with `attribute > threshold`.
- `lc.select_below(point_cloud, attribute, threshold)`: points with `attribute < threshold`.

## Features

- `lc.build_volume(volume_type, **kwargs)`:
  - `"sphere"`, `"infinite cylinder"`: `radius=`
  - `"cell"`, `"cube"`: `side_length=`
- `lc.compute_neighborhoods(environment, targets, volume, sample_size=None)`:
  neighbors are searched in `environment` (usually the full cloud) around each point
  of `targets`. Returns a generator; pass it straight to `compute_features`.
- `lc.compute_features(environment, neighborhoods, targets, feature_names, volume)`:
  adds one attribute per feature to `targets` in place.
- `lc.list_feature_names()`: all valid feature names, e.g. `mean_z`, `std_z`,
  `point_density`, `max_z`, `min_z`, `coeff_var_z`, `pulse_penetration_ratio`.
