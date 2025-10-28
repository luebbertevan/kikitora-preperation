# Skeleton Retargeting Mini-Project (1 Hour)

## The Problem

You have two skeletons with **different bone lengths**:

### Source Skeleton ("Tom")

-   Simple 2-bone arm: shoulder→elbow→wrist
-   Bone lengths: [0.3, 0.25]
-   Currently in T-pose (arm straight horizontally)

### Target Skeleton ("Alex")

-   Same 2-bone arm structure
-   Bone lengths: [0.35, 0.20] ← Different!
-   Need to be in A-pose (arm down at 45° from T-pose)

## Task

1. Load Tom's animation from a `.npz` file (already provided: `tom_animation.npz`)
2. Load Alex's target skeleton definition from a `.npz` file (already provided: `alex_skeleton.npz`)
3. **Retarget**: Convert Tom's animation onto Alex's skeleton while:
    - Preserving Tom's motion characteristics
    - Using Alex's bone lengths
    - Ensuring frame 0 is in A-pose for Alex
4. Save the retargeted animation as a `.npz` file
5. Visualize with matplotlib (before/after pose)

## What You Need to Implement

In `solution.py`:

1. **Parse the data** - Load `.npz` files (use `np.load()`)
2. **Forward Kinematics** - Given joint rotations, compute joint positions
    - Hint: World position = parent position + local rotation applied to bone vector
3. **A-Pose Alignment** - Compute rotation to align frame 0 to A-pose
    - Hint: Compare end-effector direction with target A-pose direction
4. **Retargeting** - Recompute bone vectors using target bone lengths
    - Hint: Compute new end-effector positions, then solve for rotations (IK-like)

## Hints

-   Use SciPy's `Rotation` class for quaternion math
-   Frame 0 joint rotations in Tom's file: `[shoulder_rot, elbow_rot]`
-   Tom's bone vectors: `[[0.3, 0, 0], [0.25, 0, 0]]` in local space
-   Alex's A-pose target: end-effector pointing down at 45°: `[cos(45°), 0, sin(45°)]`

## Success Criteria

When you run:

```bash
source .venv/bin/activate
python solution.py
```

You should see:

-   A matplotlib plot showing Tom's T-pose → Alex's A-pose
-   Files `alex_animation.npz` created
-   Both animations should have motion but frame 0 should differ
