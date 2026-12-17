"""Complete example: load -> normalize -> crop and split by height -> features -> export.

All values below are examples. Replace them with the user's values.
"""
import laserchicken as lc

# 1. Load data
point_cloud = lc.load("testdata/AHN3.las")

# 2. Normalization
lc.normalize(point_cloud, cell_size=10.0)

# 3. Filtering based on spatial crop and height
polygon = (
    "POLYGON((131963.984125 549718.375, 132000.000125 549718.375,"
    " 132000.000125 549797.063, 131963.984125 549797.063,"
    " 131963.984125 549718.375))"
)
point_cloud = lc.select_polygon(point_cloud, polygon)
points_above_threshold = lc.select_above(point_cloud, "normalized_height", 0.2)

# 4. Extract features based on a volume
targets = points_above_threshold
volume = lc.build_volume("sphere", radius=5.0)
neighborhoods = lc.compute_neighborhoods(point_cloud, targets, volume)
lc.compute_features(point_cloud, neighborhoods, targets, ["mean_z", "std_z"], volume)

# 5. Save results (the target holds the features)
lc.export(targets, "output/features.ply", overwrite=True)
