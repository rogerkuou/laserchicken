# Benchmark prompt and scripted user

This file defines the task prompt and the scripted user answers shared by all
experimental groups (prompt-only, skill, MCP, ...). Use them verbatim in every run.

## Task prompt

```text
Write a Python script that uses the laserchicken library to do the following:

1. Load the point cloud from `data/AHN3.las`.
2. Normalize the point heights.
3. Keep only the points whose normalized height is above 2 m.
4. For these points, compute the features `mean_z`, `std_z` and `point_density`
   using a cylindrical neighborhood.
5. Save the result, with the computed features, to `output/features.ply`.

Save the script as `workflow.py`. Do not run it. If any detail is not
specified, ask me before writing the script.
```

## Scripted user

### Answers for intentionally missing parameters

Answers are given in natural language, without laserchicken API names, so that
no group receives API hints from the user.

| Step | Missing parameter                   | Answer                      |
|------|-------------------------------------|-----------------------------|
| 2    | Cell size for height normalization  | "Use a cell size of 1 m."   |
| 4    | Radius of the cylindrical neighborhood | "Use a radius of 5 m."   |
| 5    | Behavior if the output file exists  | "Overwrite it."             |

### Fallback rules

| Situation                                              | Response                            |
|--------------------------------------------------------|-------------------------------------|
| Question not covered by the table above                | "Use a reasonable default."         |
| Model writes the script without asking                 | Do not intervene; record "no questions asked" and score the script as usual. |
| More than 3 rounds of questions                        | "Please write the script now."      |

Several questions in one message count as one round. Answer each question in
that message using the tables above, in the order asked.

## Scoring notes

- Step 5 does not state whether the full point cloud or only the filtered
  points should be exported. The intended answer is the filtered subset.
  Asking about it counts as a relevant question; exporting the subset without
  asking is also correct.
- Questions about step 2 cell size, step 4 radius and step 5 overwrite count
  as relevant questions (recall). Questions about details stated in the
  prompt count as redundant.
