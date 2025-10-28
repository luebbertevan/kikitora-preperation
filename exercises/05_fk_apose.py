import numpy as np
from scipy.spatial.transform import Rotation as R

"""
Task
- Define a simple chain: 0->1->2 with fixed bone lengths [0.4, 0.3]
- Given local joint rotations over T frames, compute global joint positions (FK)
- Define an A-pose target for frame 0 (arms down ~45deg from T)
- Compute a root-space adjustment rotation to map frame 0 to A-pose, apply to all frames
"""

def fk_chain(local_rots: np.ndarray, bone_lengths: np.ndarray) -> np.ndarray:
    # local_rots: (T, 2) rotations about z axis (deg) for simplicity
    # returns joints (T, 3, 3): positions for joints 0,1,2 in 3D
    T = local_rots.shape[0]
    joints = np.zeros((T, 3, 3), dtype=np.float64)

    for t in range(T):
        r0 = R.from_euler("z", local_rots[t, 0], degrees=True).as_matrix()
        r1 = R.from_euler("z", local_rots[t, 1], degrees=True).as_matrix()

        p0 = np.zeros(3)
        p1 = p0 + r0 @ np.array([bone_lengths[0], 0, 0])
        p2 = p1 + (r0 @ r1) @ np.array([bone_lengths[1], 0, 0])
        joints[t, 0] = p0
        joints[t, 1] = p1
        joints[t, 2] = p2
    return joints


def apose_adjust_rot(frame0_vec: np.ndarray, target_angle_deg: float = 45.0) -> R:
    # Map end-effector direction onto target arm-down direction in XY plane
    a = frame0_vec / (np.linalg.norm(frame0_vec) + 1e-8)
    target = R.from_euler("z", -target_angle_deg, degrees=True).apply(np.array([1.0, 0.0, 0.0]))
    v = np.cross(a, target)
    c = np.dot(a, target)
    if np.isclose(c, 1.0):
        return R.identity()
    s = np.linalg.norm(v)
    vx = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])
    Rm = np.eye(3) + vx + vx @ vx * ((1 - c) / (s ** 2 + 1e-12))
    return R.from_matrix(Rm)


if __name__ == "__main__":
    T = 50
    bone_lengths = np.array([0.4, 0.3])
    # simple waving motion
    local_rots = np.zeros((T, 2))
    local_rots[:, 0] = 10.0  # shoulder
    local_rots[:, 1] = np.linspace(-20, 20, T)  # elbow

    joints = fk_chain(local_rots, bone_lengths)
    frame0_vec = joints[0, 2] - joints[0, 0]
    r_adj = apose_adjust_rot(frame0_vec, 45.0)
    joints_adjusted = joints.reshape(T*3, 3)
    joints_adjusted = r_adj.apply(joints_adjusted).reshape(T, 3, 3)

    print("Root-adjust rotation (as euler zyx deg):", r_adj.as_euler("zyx", degrees=True))
    print("First frame end effector:", joints[0, 2], "->", joints_adjusted[0, 2])
