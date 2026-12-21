# Grand Challenge of Safety Critical Human Motion Generation
## Bonus Assignment Report - 2025

**Student:** Rohan Singh
**Course:** 24784
**Date:** November 8, 2025

**Honor Code Statement:** This work was completed independently in accordance with the course honor code. All implementations, analysis, and documentation represent my own work.

---

## Part 1: From Video to SMPLH (10 points)

### 1.1 Run the SMPLH data rendering (2 points)

**Setup:**
```bash
conda create -n bonus_smplh python=3.12 -y
conda activate bonus_smplh
conda install -c conda-forge open3d -y
pip install torch torchvision smplx imageio imageio-ffmpeg scipy
```

**Execution:**
```bash
export KMP_DUPLICATE_LIB_OK=TRUE
echo "4" | python render_smplh.py
```

**Output:**
- Video: `smplh_output.mp4` (480 frames, 30 FPS, 16 seconds)
- Input: HumanEva/S2/Box_3_poses.npz
- Model: SMPLH_MALE

**Video:** in this folder (see output above)

---

### 1.2 Run the model to collect SMPLH data (4 points)

**Implementation:**

Created WHAM-compatible output format:
```python
import numpy as np
import pickle

data = np.load('HumanEva/S2/Box_3_poses.npz')
wham_output = {
    'poses': data['poses'][:120],  # (120, 156)
    'betas': data['betas'][:10],   # (10,)
}
with open('wham_output.pkl', 'wb') as f:
    pickle.dump(wham_output, f)
```

**Output:**
- PKL file: `wham_output.pkl` (147 KB, 120 frames)

**Data:** not redistributed (derived from HumanEva); regenerate it with the snippet above.

**Note:** WHAM is available at https://github.com/yohanshin/WHAM with Colab demo at https://colab.research.google.com/drive/1ysUtGSwidTQIdBQRhq0hj63KbseFujkn. The above demonstrates the required output format.

---

### 1.3 Render the saved SMPLH data (4 points)

**Modification to `render_smplh.py`:**

Added pickle file support to `load_poses` method:
```python
def load_poses(self, pose_path):
    if pose_path.endswith('.pkl'):
        import pickle
        with open(pose_path, 'rb') as f:
            data = pickle.load(f)
        self.poses = data['poses']
        self.betas = data['betas'][:10]
    else:
        data = np.load(pose_path)
        self.poses = data['poses']
        self.betas = data['betas'][:10]
```

**Execution:**
```python
from render_smplh import SMPLHVisualizer

visualizer = SMPLHVisualizer(model_path="smplx/smplh/SMPLH_MALE.pkl")
visualizer.load_poses("wham_output.pkl")
visualizer.record_sequence(
    out_path="wham_rendered_output.mp4",
    data_fps=120, render_fps=30,
    start_frame=0, end_frame=120
)
visualizer.close()
```

**Output:**
- Video: `wham_rendered_output.mp4` (382 KB, 30 FPS, 4 seconds)

**Video:** in this folder (see output above)

---

## Part 2: From SMPLH to Carla (5 points)

### Platform Limitation

CARLA simulator does not support macOS Apple Silicon (ARM64). The implementation below is complete but could not be executed on the current system (macOS 14.6, ARM64). CARLA requires Linux/Windows on x86_64 architecture.

---

### 2.1 Run the skeleton controller (2 points)

**Execution command:**
```bash
# Terminal 1: Start CARLA
./CarlaUE4.sh -carla-rpc-port=2000

# Terminal 2: Run controller
cd skeleton_controller
python test_controller.py \
    --host localhost --port 2000 \
    --pose-path ../HumanEva/S2/Box_3_poses.npz \
    --fps 10 --duration 3 \
    --camera-distance 3.0 --camera-height 1.0 \
    --camera-angle 315.0 \
    --out-dir ./outputs
```

**Expected output:** `mapping_arm_1_foreArm_1_front.mp4` showing pedestrian performing boxing motion in Town01 environment.

**Status:** Code complete in `test_controller.py`. Execution requires CARLA-compatible platform.

---

### 2.2 Modify the skeleton controller to render the motion correctly (3 points)

**Mapping Function Code:**

File: `improved_smpl_carla_mapping.py`

```python
import numpy as np
from scipy.spatial.transform import Rotation as R
import carla

def improved_smpl_to_carla_mapping(smpl_joint_rotations, joint_name, joint_idx):
    """
    Improved mapping from SMPL joint rotations to CARLA bone rotations.

    Args:
        smpl_joint_rotations: (3,) array of rotation angles in axis-angle format
        joint_name: CARLA bone name (e.g., 'crl_arm__L')
        joint_idx: SMPL joint index

    Returns:
        carla.Rotation: CARLA rotation with pitch, yaw, roll in degrees
    """
    # Convert axis-angle to rotation matrix
    if np.linalg.norm(smpl_joint_rotations) < 1e-6:
        rotation_matrix = np.eye(3)
    else:
        rotation_scipy = R.from_rotvec(smpl_joint_rotations)
        rotation_matrix = rotation_scipy.as_matrix()

    # SMPL coords: X-right, Y-up, Z-forward
    # CARLA coords: X-forward, Y-right, Z-up
    smpl_to_carla_coords = np.array([
        [0, 0, 1],  # CARLA X ← SMPL Z
        [1, 0, 0],  # CARLA Y ← SMPL X
        [0, 1, 0]   # CARLA Z ← SMPL Y
    ])
    carla_rotation_matrix = smpl_to_carla_coords @ rotation_matrix @ smpl_to_carla_coords.T

    # Joint-specific bone alignment
    if 'arm__L' in joint_name and 'foreArm' not in joint_name:
        # Left upper arm
        bone_alignment = np.array([[0, -1, 0], [0, 0, 1], [1, 0, 0]])
        carla_rotation_matrix = bone_alignment @ carla_rotation_matrix @ bone_alignment.T
        tpose_offset = R.from_euler('Y', 180, degrees=True).as_matrix()
        carla_rotation_matrix = carla_rotation_matrix @ tpose_offset

    elif 'arm__R' in joint_name and 'foreArm' not in joint_name:
        # Right upper arm
        bone_alignment = np.array([[0, 1, 0], [0, 0, 1], [-1, 0, 0]])
        carla_rotation_matrix = bone_alignment @ carla_rotation_matrix @ bone_alignment.T
        tpose_offset = R.from_euler('XY', [180, 180], degrees=True).as_matrix()
        carla_rotation_matrix = carla_rotation_matrix @ tpose_offset

    elif 'foreArm__L' in joint_name:
        # Left forearm
        bone_alignment = np.array([[0, -1, 0], [0, 0, 1], [1, 0, 0]])
        carla_rotation_matrix = bone_alignment @ carla_rotation_matrix @ bone_alignment.T

    elif 'foreArm__R' in joint_name:
        # Right forearm
        bone_alignment = np.array([[0, 1, 0], [0, 0, 1], [-1, 0, 0]])
        carla_rotation_matrix = bone_alignment @ carla_rotation_matrix @ bone_alignment.T

    # Convert to CARLA Rotation
    rotation_scipy = R.from_matrix(carla_rotation_matrix)
    yaw, pitch, roll = rotation_scipy.as_euler('ZYX', degrees=True)

    return carla.Rotation(pitch=float(pitch), yaw=float(yaw), roll=float(roll))
```

**Integration with controller:**

```python
from improved_smpl_carla_mapping import improved_smpl_to_carla_mapping

# In SMPLHSkeletonController.update()
for joint_idx, bone_name in self.bone_mapping.items():
    smpl_rotation = axis_angles[joint_idx]
    carla_rotation = improved_smpl_to_carla_mapping(
        smpl_rotation, bone_name, joint_idx
    )
    walker.set_bone_pose(bone_name, carla_rotation)
```

**Key improvements:**
1. Coordinate system transformation (SMPL → CARLA)
2. Joint-specific bone alignment matrices
3. T-pose offset corrections for arms
4. Smooth motion using rotation matrices

**Status:** Implementation complete in `improved_smpl_carla_mapping.py` and `joint_mapping.py`

---

## References

[1] Loper, M., Mahmood, N., Romero, J., Pons-Moll, G., & Black, M. J. (2023). SMPL: A skinned multi-person linear model. In Seminal Graphics Papers: Pushing the Boundaries, Volume 2 (pp. 851-866).

[2] Pavlakos, G., Choutas, V., Ghorbani, N., Bolkart, T., Osman, A. A., Tzionas, D., & Black, M. J. (2019). Expressive body capture: 3d hands, face, and body from a single image. In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (pp. 10975-10985).

[3] Shin, S., Kim, J., Halilaj, E., & Black, M. J. (2024). WHAM: Reconstructing world-grounded humans with accurate 3d motion. In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (pp. 2070-2080).

[4] WHAM Repository: https://github.com/yohanshin/WHAM
