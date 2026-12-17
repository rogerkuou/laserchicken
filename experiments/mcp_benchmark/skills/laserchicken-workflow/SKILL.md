---
name: laserchicken-workflow
description: Write Python scripts that use the laserchicken library to process point clouds - load, normalize heights, filter (polygon crop, height threshold), compute neighborhood features and export. Use when the user asks for a laserchicken script or workflow.
---

# Writing laserchicken workflow scripts

laserchicken scripts follow a fixed pipeline. Write each step only if the task needs it:

1. Load: `lc.load(path)`
2. Normalize heights: `lc.normalize(point_cloud, cell_size=...)`
3. Filter: `lc.select_polygon`, `lc.select_above`, `lc.select_below`
4. Features: `lc.build_volume` -> `lc.compute_neighborhoods` -> `lc.compute_features`
5. Export: `lc.export(point_cloud, path, overwrite=...)`

See [references/api.md](references/api.md) for signatures and
[references/example_workflow.py](references/example_workflow.py) for a complete script.

## Step 1: collect missing details before writing

Check the request against this list. Ask the user for every **required**
value that the request does not give. Ask all questions in one message.
Do not ask about values the request already states. Do not invent values
for required details.

| Step | Detail | Required | Default when not given |
|---|---|---|---|
| Load | input path | yes | - |
| Load | format | no | inferred from extension |
| Normalize | cell size | ask | laserchicken default (whole cloud as one cell) |
| Filter | polygon for spatial crop | only if a crop is requested | no crop |
| Filter | height threshold | if height filtering is requested | - |
| Features | feature names | yes | - |
| Features | volume type | yes | - |
| Features | radius (sphere, infinite cylinder) or side length (cell, cube) | yes | - |
| Features | which points get features (target) | ask if ambiguous | the filtered subset |
| Features | sample size | no | all neighbors |
| Export | output path | yes | - |
| Export | which point cloud to save | ask if ambiguous | the point cloud that holds the features |
| Export | overwrite existing file | ask | `False` |

"ask" means: the value changes the result and the user is likely to care,
so ask even though a default exists.

## Step 2: write the script

- `import laserchicken as lc` and use only the public functions in
  [references/api.md](references/api.md).
- Height filters use the attribute `"normalized_height"`, which only exists
  after `lc.normalize`.
- Features are written onto the **target** point cloud. Export the target,
  not the full cloud, unless the user asked otherwise.
- `"cylindrical neighborhood"` means volume type `"infinite cylinder"`.
- Check feature names against `lc.list_feature_names()` if unsure.
- Save the script to the path the user asked for. Do not run it unless asked.
