from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator


class _StrictModel(BaseModel):
    """Base model that rejects unknown keys, so typos fail with a clear message."""

    model_config = ConfigDict(extra="forbid")


class LoadStepInput(_StrictModel):
    path: str = Field(description="Input point cloud path, e.g. 'testdata/AHN3.las'.")
    format: str | None = Field(
        default=None,
        description="Optional explicit input format (e.g. 'ply', 'las'). Inferred from the extension when omitted.",
    )


class NormalizationStepInput(_StrictModel):
    cell_size: float | None = Field(
        default=None,
        gt=0,
        description="Optional cell size for local normalization. Uses the laserchicken default when omitted.",
    )


class FilterStepInput(_StrictModel):
    polygon_wkt: str = Field(
        description="Polygon in WKT format used for the spatial crop, in the same CRS as the point cloud, "
        "e.g. 'POLYGON((x1 y1, x2 y2, x3 y3, x1 y1))'.",
    )
    height_threshold: float = Field(
        description="Normalized height threshold that splits points into points_below_threshold "
        "and points_above_threshold.",
    )


VolumeType = Literal["sphere", "infinite cylinder", "cell", "cube"]
_RADIUS_VOLUMES = {"sphere", "infinite cylinder"}


class VolumeInput(_StrictModel):
    volume_type: VolumeType = Field(description="Neighborhood volume type.")
    radius: float | None = Field(
        default=None,
        gt=0,
        description="Radius; required for 'sphere' and 'infinite cylinder'.",
    )
    side_length: float | None = Field(
        default=None,
        gt=0,
        description="Side length; required for 'cell' and 'cube'.",
    )

    @model_validator(mode="after")
    def _check_size_parameter(self) -> VolumeInput:
        if self.volume_type in _RADIUS_VOLUMES:
            if self.radius is None:
                raise ValueError(f"'radius' is required for volume_type '{self.volume_type}'")
        elif self.side_length is None:
            raise ValueError(f"'side_length' is required for volume_type '{self.volume_type}'")
        return self


class FeatureStepInput(_StrictModel):
    feature_names: list[str] = Field(
        min_length=1,
        description="Feature names to compute, e.g. ['mean_z', 'std_z', 'point_density']. "
        "Must be names known to laserchicken.list_feature_names().",
    )
    volume: VolumeInput = Field(description="Neighborhood volume used for feature extraction.")
    target: Literal["points_above_threshold", "points_below_threshold", "point_cloud"] = Field(
        default="points_above_threshold",
        description="Which point cloud to compute features for: one of the filtered subsets, "
        "or the whole (cropped) point cloud.",
    )
    sample_size: int | None = Field(
        default=None,
        gt=0,
        description="Optional neighbor subsampling size.",
    )

    @field_validator("feature_names")
    @classmethod
    def _check_feature_names(cls, names: list[str]) -> list[str]:
        from laserchicken.feature_extractor.feature_extraction import list_feature_names

        known = set(list_feature_names())
        unknown = [name for name in names if name not in known]
        if unknown:
            raise ValueError(f"Unknown feature names: {unknown}. Available: {sorted(known)}")
        return names


class SaveStepInput(_StrictModel):
    path: str = Field(description="Output file path.")
    format: str | None = Field(
        default=None,
        description="Optional explicit output format. Inferred from the extension when omitted.",
    )
    overwrite: bool = Field(default=False, description="Whether to overwrite an existing output file.")


class ExampleWorkflowRequest(_StrictModel):
    """Inputs for a load -> normalize -> filter -> extract features -> save workflow."""

    load: LoadStepInput = Field(description="Step 1: load the input point cloud.")
    normalize: NormalizationStepInput = Field(
        default_factory=NormalizationStepInput,
        description="Step 2: height normalization.",
    )
    filter: FilterStepInput = Field(description="Step 3: polygon crop and height-threshold split.")
    features: FeatureStepInput = Field(description="Step 4: neighborhood feature extraction.")
    save: SaveStepInput = Field(description="Step 5: export the result.")
