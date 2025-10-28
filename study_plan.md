## 1-hour Prep: Python + Tools for Retargeting

Timeboxed to ~60 minutes. Prioritize hands-on.

### Goals

-   Refresh Python: arrays, broadcasting, linear algebra, file IO, packaging.
-   Practice transforms relevant to skeletons: rotations, quaternions, FK basics.
-   Verify environment for NumPy/SciPy/Matplotlib/mesh/GLB and Blender.

### Schedule

-   0–10m: NumPy vectors, broadcasting, slicing (exercise 01)
-   10–20m: SciPy spatial transforms (Rotations, quats, matrices) (exercise 02)
-   20–30m: Matplotlib quick plots for debugging joints/trajectories (exercise 03)
-   30–45m: GLB I/O with trimesh/pygltflib; write a simple skeleton (exercise 04)
-   45–55m: Alignment: compute global transforms from local joints; A-pose normalization (exercise 05)
-   55–60m: Skim `verify_env.py` results; note gaps/to-dos

### Concepts to focus

-   NumPy: shapes, broadcasting, einsum, stack/concatenate, view vs copy.
-   Rotations: Euler pitfalls, quaternion composition, matrix <-> quat, axis-angle.
-   Kinematics: parent-child chains, local->global transforms, rest pose vs animation pose.
-   GLB basics: nodes, transforms, skins, joints, accessors, buffer views.
-   Blender headless usage: running Python with `blender --background --python script.py`.

### Next steps after review

-   Choose canonical template skeleton (e.g., SMPL-H). Define bone hierarchy and rest lengths.
-   Implement retarget: solve per-frame rotations to match marker/joint data while preserving template lengths.
-   Enforce uniform A-pose on frame 0 via rest-pose alignment and offset animation.
