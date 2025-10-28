"""Generate test data files for the retargeting problem."""
import numpy as np
from scipy.spatial.transform import Rotation as R


def create_tom_animation():
    """Create Tom's 30-frame animation in T-pose starting position."""
    n_frames = 30
    n_joints = 2  # shoulder, elbow (wrist is end-effector)
    
    # Frame 0: T-pose (arm straight out horizontally)
    shoulder_rot_q = R.from_euler('z', 0, degrees=True).as_quat()
    elbow_rot_q = R.from_euler('z', 0, degrees=True).as_quat()
    
    # Tom's bone lengths
    bone_lengths = np.array([0.3, 0.25])
    
    rotations = np.zeros((n_frames, n_joints, 4))
    positions = np.zeros((n_frames, n_joints + 1, 3))  # +1 for wrist
    
    for frame in range(n_frames):
        # Add some waving motion
        t = frame / n_frames
        
        # Shoulder rotation (waving arm)
        shoulder_yaw = 30 * np.sin(2 * np.pi * t)
        shoulder_rot = R.from_euler('z', shoulder_yaw, degrees=True)
        rotations[frame, 0] = shoulder_rot.as_quat()
        
        # Elbow bending (flex)
        elbow_angle = 45 * (1 + np.sin(2 * np.pi * t * 1.5))
        elbow_rot = R.from_euler('z', elbow_angle, degrees=True)
        rotations[frame, 1] = elbow_rot.as_quat()
        
        # Forward kinematics to get positions
        rot0 = R.from_quat(rotations[frame, 0])
        rot1 = R.from_quat(rotations[frame, 1])
        
        positions[frame, 0] = [0, 0, 0]  # shoulder origin
        positions[frame, 1] = positions[frame, 0] + rot0.apply([bone_lengths[0], 0, 0])
        positions[frame, 2] = positions[frame, 1] + (rot0 * rot1).apply([bone_lengths[1], 0, 0])
    
    return {
        'rotations': rotations,
        'positions': positions,
        'bone_lengths': bone_lengths,
        'joint_names': ['shoulder', 'elbow'],
        'frame0_pose': 'T-pose'
    }


def create_alex_skeleton():
    """Create Alex's target skeleton definition with different bone lengths."""
    return {
        'bone_lengths': np.array([0.35, 0.20]),  # Different lengths
        'joint_names': ['shoulder', 'elbow'],
        'frame0_pose': 'A-pose'
    }


if __name__ == "__main__":
    print("Creating test data files...")
    
    tom_data = create_tom_animation()
    np.savez('tom_animation.npz', **tom_data)
    print("✓ Created tom_animation.npz")
    
    alex_data = create_alex_skeleton()
    np.savez('alex_skeleton.npz', **alex_data)
    print("✓ Created alex_skeleton.npz")
    
    print("\nData structure:")
    print("tom_animation.npz contains:")
    print("  - rotations: (30, 2, 4) - quaternions [shoulder, elbow]")
    print("  - positions: (30, 3, 3) - 3D positions [shoulder, elbow, wrist]")
    print("  - bone_lengths: [0.3, 0.25]")
    print("\nalex_skeleton.npz contains:")
    print("  - bone_lengths: [0.35, 0.20]")
    print("  - joint_names: ['shoulder', 'elbow']")

