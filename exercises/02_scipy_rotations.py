import numpy as np
from scipy.spatial.transform import Rotation as R

"""
Task
- Construct rotations from axis-angle, Euler, and quaternion
- Convert between representations
- Compose rotations to align vector a to vector b
- Verify that composition equals expected rotation matrix
"""

def align_vec(a: np.ndarray, b: np.ndarray) -> R:
    a = a / np.linalg.norm(a)
    b = b / np.linalg.norm(b)
    v = np.cross(a, b)
    c = np.dot(a, b)
    if np.isclose(c, 1.0):
        return R.identity()
    if np.isclose(c, -1.0):
        # 180 deg around any orthogonal axis
        axis = np.array([1.0, 0.0, 0.0])
        if np.allclose(a, axis):
            axis = np.array([0.0, 1.0, 0.0])
        axis = axis - a * np.dot(axis, a)
        axis = axis / np.linalg.norm(axis)
        return R.from_rotvec(np.pi * axis)
    s = np.linalg.norm(v)
    vx = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])
    Rm = np.eye(3) + vx + vx @ vx * ((1 - c) / (s ** 2))
    return R.from_matrix(Rm)


if __name__ == "__main__":
    r_axis = R.from_rotvec(np.deg2rad(45) * np.array([0, 1, 0]))
    r_euler = R.from_euler("xyz", [10, 20, 30], degrees=True)
    r_quat = R.from_quat([0, 0, np.sin(np.pi/8), np.cos(np.pi/8)])

    print("Axis->Euler:", r_axis.as_euler("xyz", degrees=True))
    print("Euler->Quat:", r_euler.as_quat())
    print("Quat->Matrix:\n", r_quat.as_matrix())

    a = np.array([1.0, 0.0, 0.0])
    b = np.array([0.0, 1.0, 0.0])
    r_align = align_vec(a, b)
    print("Align a to b matrix:\n", r_align.as_matrix())
    print("r_align * a:", r_align.apply(a))
