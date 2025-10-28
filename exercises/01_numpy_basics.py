import numpy as np

"""
Task
- Create a (T, J, 3) array of random joint positions (T=100, J=5)
- Center the skeleton at pelvis (joint 0) for all frames
- Compute bone vectors v = joints[:, child] - joints[:, parent]
- Compute per-bone lengths over time and the mean length per bone
- Use broadcasting (no Python loops over T)
"""

def generate_joints(num_frames: int = 100, num_joints: int = 5) -> np.ndarray:
    rng = np.random.default_rng(0)
    joints = rng.normal(size=(num_frames, num_joints, 3)).astype(np.float64)
    return joints


def center_on_pelvis(joints: np.ndarray) -> np.ndarray:
    pelvis = joints[:, 0:1, :]  # (T,1,3)
    return joints - pelvis


def compute_bone_lengths(joints: np.ndarray, edges: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    # joints: (T, J, 3), edges: (B, 2) parent->child
    parent = edges[:, 0]
    child = edges[:, 1]
    vecs = joints[:, child, :] - joints[:, parent, :]  # (T, B, 3)
    lengths = np.linalg.norm(vecs, axis=-1)  # (T, B)
    mean_lengths = lengths.mean(axis=0)  # (B,)
    return lengths, mean_lengths


if __name__ == "__main__":
    T, J = 100, 5
    edges = np.array([[0,1],[1,2],[0,3],[3,4]], dtype=int)
    joints = generate_joints(T, J)
    joints = center_on_pelvis(joints)
    lengths, mean_lengths = compute_bone_lengths(joints, edges)
    print("Lengths shape:", lengths.shape)
    print("Mean bone lengths:", mean_lengths)
