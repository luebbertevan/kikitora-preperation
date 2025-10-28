"""
Skeleton Retargeting Solution - Implement the TODOs below.

Your task:
1. Load Tom's animation and Alex's skeleton
2. Implement forward kinematics
3. Implement A-pose alignment
4. Implement retargeting (preserve motion, use Alex's bone lengths)
5. Save and visualize
"""
import numpy as np
from scipy.spatial.transform import Rotation as R
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D


def load_data():
    """Load Tom's animation and Alex's skeleton from .npz files."""
    # TODO 1: Load tom_animation.npz and alex_skeleton.npz using np.load()
    # Return both as dictionaries
    tom = np.load('tom_animation.npz')
    alex = np.load('alex_skeleton.npz')
    print("tom", tom.keys())
    print("tom rotations", tom["rotations"])
    print("tom positions", tom["positions"].shape)
    print("tom bone lengths", tom["bone_lengths"])
    print("tom joint names", tom["joint_names"])
    print("tom frame0 pose", tom["frame0_pose"])
    print("alex", alex.keys())
    print("alex bone lengths", alex["bone_lengths"])
    print("alex joint names", alex["joint_names"])
    print("alex frame0 pose", alex["frame0_pose"])
    return tom, alex


def forward_kinematics(rotations, bone_lengths):
    """
    Compute joint positions from rotations using FK.
    
    Args:
        rotations: (T, 2, 4) quaternions for [shoulder, elbow]
        bone_lengths: (2,) bone lengths [upper, lower]
    
    Returns:
        positions: (T, 3, 3) 3D positions for [shoulder, elbow, wrist]
    """
    T = rotations.shape[0]
    positions = np.zeros((T, 3, 3))
    
    for t in range(T):
        # Shoulder is at origin (0, 0, 0)
        positions[t, 0] = np.array([0, 0, 0])
        
        # Elbow position = shoulder + shoulder_rot @ [bone0, 0, 0]
        shoulder_rot = R.from_quat(rotations[t, 0])
        bone0_vec = np.array([bone_lengths[0], 0, 0])
        positions[t, 1] = positions[t, 0] + shoulder_rot.apply(bone0_vec)
        
        # Wrist position = elbow + (shoulder_rot * elbow_rot) @ [bone1, 0, 0]
        elbow_rot = R.from_quat(rotations[t, 1])
        composite_rot = shoulder_rot * elbow_rot  # Compose rotations
        bone1_vec = np.array([bone_lengths[1], 0, 0])
        positions[t, 2] = positions[t, 1] + composite_rot.apply(bone1_vec)
    
    return positions


def compute_apose_alignment(vec_frame0, target_apose_dir):
    """
    Compute rotation to align vec_frame0 to target A-pose direction.
    
    Args:
        vec_frame0: (3,) end-effector direction in frame 0
        target_apose_dir: (3,) desired A-pose end-effector direction (e.g., [0.707, 0, 0.707] for 45° down)
    
    Returns:
        R: Rotation object to apply
    """
    # TODO 3: Compute rotation that maps vec_frame0 -> target_apose_dir
    # Hint: Normalize both vectors first
    # Hint: Use scipy's Rotation.align_vectors() - it's the easiest way!
    pass


def retarget_to_alex(tom_rotations, tom_bone_lengths, alex_bone_lengths):
    """
    Retarget Tom's animation onto Alex's skeleton.
    
    Strategy:
    - Keep Tom's motion (same rotations)
    - But compute new FK with Alex's bone lengths
    - Then align frame 0 to A-pose
    
    Args:
        tom_rotations: (T, 2, 4) quaternions
        tom_bone_lengths: (2,) 
        alex_bone_lengths: (2,)
    
    Returns:
        alex_positions: (T, 3, 3) 
    """
    # TODO 4: Implement retargeting
    # - Run FK with Alex's bone lengths but Tom's rotations
    # - Compute A-pose alignment rotation from frame 0
    # - Apply alignment to all frames
    pass


def visualize_comparison(tom_pos, alex_pos, frame_idx=0):
    """Plot Tom vs Alex poses in 3D."""
    fig = plt.figure(figsize=(12, 5))
    
    ax1 = fig.add_subplot(121, projection='3d')
    ax1.plot(tom_pos[frame_idx, :, 0], tom_pos[frame_idx, :, 1], tom_pos[frame_idx, :, 2], 'b-o', label='Tom')
    ax1.set_title("Tom's T-pose")
    ax1.legend()
    
    ax2 = fig.add_subplot(122, projection='3d')
    ax2.plot(alex_pos[frame_idx, :, 0], alex_pos[frame_idx, :, 1], alex_pos[frame_idx, :, 2], 'r-o', label='Alex')
    ax2.set_title("Alex's A-pose")
    ax2.legend()
    
    plt.tight_layout()
    plt.savefig('comparison.png', dpi=150)
    print("✓ Saved comparison.png")


def main():
    print("Loading data...")
    # TODO 1: Load data
    tom_data, alex_data = load_data()
    
    print(f"Tom's bone lengths: {tom_data['bone_lengths']}")
    print(f"Alex's bone lengths: {alex_data['bone_lengths']}")
    
    print("\nComputing Tom's FK...")
    # TODO 2: Implement FK to get Tom's positions
    tom_positions = forward_kinematics(tom_data['rotations'], tom_data['bone_lengths'])
    
    print("\nRetargeting to Alex's skeleton...")
    # TODO 4: Implement retargeting
    alex_positions = retarget_to_alex(
        tom_data['rotations'], 
        tom_data['bone_lengths'],
        alex_data['bone_lengths']
    )
    
    print("\nSaving Alex's animation...")
    # Save
    np.savez('alex_animation.npz', 
             positions=alex_positions,
             bone_lengths=alex_data['bone_lengths'])
    print("✓ Saved alex_animation.npz")
    
    print("\nVisualizing...")
    visualize_comparison(tom_positions, alex_positions)
    
    print("\nDone! Check comparison.png")


if __name__ == "__main__":
    main()

