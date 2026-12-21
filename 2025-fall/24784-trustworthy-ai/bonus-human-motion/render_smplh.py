import numpy as np
import torch
import open3d as o3d
from smplx import SMPLH
import time
import imageio  # <-- add

class SMPLHVisualizer:
    def __init__(self, model_path=''):
        self.smpl_model = SMPLH(
            model_path=model_path,
            use_pca=False,
            flat_hand_mean=False
        )
        
        # Create Open3D visualizer
        self.vis = o3d.visualization.Visualizer()
        self.vis.create_window(window_name="SMPL+H Viewer", width=800, height=600)
        
        # Initialize with a dummy mesh first
        self.mesh = None
        self.mesh_added = False
        
        # Set up rendering options
        render_option = self.vis.get_render_option()
        render_option.mesh_show_wireframe = False
        render_option.mesh_show_back_face = True
    
    def load_poses(self, pose_path):
        """Load pose sequence"""
        # Check if it's a pickle file (WHAM output) or npz file
        if pose_path.endswith('.pkl'):
            import pickle
            with open(pose_path, 'rb') as f:
                data = pickle.load(f)
            self.poses = data['poses']
            self.betas = data['betas'][:10] if len(data['betas']) >= 10 else data['betas']
        else:
            data = np.load(pose_path)
            try:
                self.poses = data['poses']
                self.betas = data['betas'][:10]
            except:
                self.poses = data.f.poses
                self.betas = data.f.betas[:10]
        print(f"Loaded {len(self.poses)} poses")
        print(f"Pose shape: {self.poses[0].shape}")
        print(f"Betas shape: {self.betas.shape}")
    
    def _grab_rgb_frame(self):
        """
        Capture the current Open3D framebuffer as an RGB uint8 image (H, W, 3).
        """
        # Force render to ensure the latest frame is in the buffer
        img_float = np.asarray(self.vis.capture_screen_float_buffer(do_render=True))  # float32 in [0,1]
        img_u8 = (np.clip(img_float, 0.0, 1.0) * 255.0).astype(np.uint8)
        # Open3D returns RGB already; ensure contiguous
        return np.ascontiguousarray(img_u8)

    def render_frame(self, frame_idx):
        """Render a single frame"""
        pose = self.poses[frame_idx % len(self.poses)]
        
        pose_tensor = torch.tensor(pose, dtype=torch.float32).unsqueeze(0)
        betas_tensor = torch.tensor(self.betas, dtype=torch.float32).unsqueeze(0)
        
        global_orient = pose_tensor[:, :3]
        body_pose = pose_tensor[:, 3:66]
        left_hand = pose_tensor[:, 66:111]
        right_hand = pose_tensor[:, 111:156]
        
        print(f"Frame {frame_idx}: global_orient {global_orient.shape}, body_pose {body_pose.shape}")
        
        output = self.smpl_model(
            global_orient=global_orient,
            body_pose=body_pose,
            left_hand_pose=left_hand,
            right_hand_pose=right_hand,
            betas=betas_tensor
        )
        
        if True:
            # Extract axis-angle representations (not rotation matrices yet)
            body_pose_np = body_pose[0].detach().numpy().reshape(-1, 3)
            global_orient_np = global_orient[0].detach().numpy()
            all_poses = np.vstack([global_orient_np.reshape(1, 3), body_pose_np])
            
            # Store as axis-angle for coordinate transformation
            axis_angles = {}
            # Global orientation (root joint - index 0)
            axis_angles[0] = global_orient[0].detach().numpy()
            
            # Body pose joints (indices 1-21 for SMPL+H)
            body_pose_reshaped = body_pose[0].detach().numpy().reshape(-1, 3)
            for i in range(len(body_pose_reshaped)):
                joint_idx = i + 1  # Body pose starts from joint 1
                axis_angles[joint_idx] = body_pose_reshaped[i]

            print(f"axis angles 18 (right forearm): {axis_angles[18]}, 19 (left forearm): {axis_angles[19]}")

    
        vertices = output.vertices[0].detach().numpy()
        faces = self.smpl_model.faces
        
        print(f"Vertices shape: {vertices.shape}, Faces shape: {faces.shape}")
        print(f"Vertex range: X[{vertices[:,0].min():.3f}, {vertices[:,0].max():.3f}], "
              f"Y[{vertices[:,1].min():.3f}, {vertices[:,1].max():.3f}], "
              f"Z[{vertices[:,2].min():.3f}, {vertices[:,2].max():.3f}]")
        
        # Create or update mesh
        if not self.mesh_added:
            # First time - create mesh
            self.mesh = o3d.geometry.TriangleMesh()
            self.mesh.vertices = o3d.utility.Vector3dVector(vertices)
            self.mesh.triangles = o3d.utility.Vector3iVector(faces)
            self.mesh.compute_vertex_normals()
            self.mesh.paint_uniform_color([0.8, 0.8, 0.9])
            
            self.vis.add_geometry(self.mesh)
            self.mesh_added = True
            
            # Set up camera to look at the mesh
            view_control = self.vis.get_view_control()
            view_control.set_front([0, -1, 0])  # Look from front
            view_control.set_up([0, 0, 1])     # Z is up
            view_control.set_zoom(0.6)
            
            # Set camera to look at center of mesh
            center = vertices.mean(axis=0)
            view_control.set_lookat(center)
            
        else:
            # Update existing mesh
            self.mesh.vertices = o3d.utility.Vector3dVector(vertices)
            self.mesh.triangles = o3d.utility.Vector3iVector(faces)
            self.mesh.compute_vertex_normals()
            self.vis.update_geometry(self.mesh)
        
        # Update visualization
        self.vis.poll_events()
        self.vis.update_renderer()
    
    def play_sequence(self, data_fps=120, render_fps=10, start_frame=0, end_frame=None):
        """Play the pose sequence with different data and render FPS"""
        if end_frame is None:
            end_frame = len(self.poses)
        
        # extract data at render_fps from data_fps
        step = int(data_fps / render_fps)
        frame_indices = list(range(start_frame, end_frame, step))
        for frame_idx in frame_indices:
            self.render_frame(frame_idx)
            print(f"Playing frame {frame_idx}/{len(self.poses)}")
            time.sleep(1.0 / render_fps)
            
            # Check if window was closed
            if not self.vis.poll_events():
                break
    
    def record_sequence(self, out_path, data_fps=120, render_fps=30, start_frame=0, end_frame=None):
        """
        Render frames and save an MP4 video via ffmpeg.
        - out_path: path/to/output.mp4
        - data_fps: source pose sequence FPS
        - render_fps: video FPS to encode
        - start_frame/end_frame: range in pose sequence
        """
        if end_frame is None:
            end_frame = len(self.poses)

        # Pick frame sampling step
        step = max(1, int(round(float(data_fps) / float(render_fps))))
        frame_indices = list(range(start_frame, end_frame, step))
        print(f"Recording video: {out_path} | frames={len(frame_indices)} | render_fps={render_fps}")

        # Use a widely compatible pixel format and BT.709 metadata to avoid "washed out" videos
        writer = imageio.get_writer(
            out_path,
            format='ffmpeg',
            mode='I',
            fps=render_fps,
            codec='libx264',
            quality=8,
            ffmpeg_params=[
                '-pix_fmt', 'yuv420p',
                '-vf', 'scale=trunc(iw/2)*2:trunc(ih/2)*2',
                '-colorspace', 'bt709',
                '-color_trc', 'bt709',
                '-color_primaries', 'bt709',
            ],
        )

        try:
            for i, frame_idx in enumerate(frame_indices):
                self.render_frame(frame_idx)
                img = self._grab_rgb_frame()  # RGB uint8

                # Optional: sanity print and shape check
                if i == 0:
                    h, w = img.shape[:2]
                    print(f"First captured frame size: {w}x{h}")

                writer.append_data(img)

                # Pace to render_fps for visible playback while recording
                time.sleep(1.0 / render_fps)
        finally:
            writer.close()
            print(f"Saved video to {out_path}")

    def show_single_frame(self, frame_idx):
        """Show a single frame and wait"""
        self.render_frame(frame_idx)
        print(f"Showing frame {frame_idx}. Close window to continue.")
        self.vis.run()
    
    def compare_with_carla_frame(self, frame_idx, carla_frame_idx=None):
        """Render specific frame for comparison"""
        if carla_frame_idx is None:
            carla_frame_idx = frame_idx
        
        print(f"SMPL+H Frame {frame_idx} (CARLA equivalent: {carla_frame_idx})")
        self.show_single_frame(frame_idx)
    
    def close(self):
        if hasattr(self, 'vis'):
            self.vis.destroy_window()


# Test different approaches
def test_basic_smpl():
    """Test basic SMPL+H loading without visualization"""
    print("Testing basic SMPL+H loading...")
    
    model = SMPLH(
        model_path='smplx/smplh/SMPLH_MALE.pkl',
        use_pca=False,
        flat_hand_mean=False
    )
    
    # Load poses
    data = np.load('poses.npz')
    try:
        poses = data['poses']
        betas = data['betas'][:10]
    except:
        poses = data.f.poses
        betas = data.f.betas[:10]
    
    print(f"Loaded {len(poses)} poses")
    print(f"Pose shape: {poses[0].shape}")
    print(f"Betas shape: {betas.shape}")
    
    # Test first pose
    pose = poses[0]
    pose_tensor = torch.tensor(pose, dtype=torch.float32).unsqueeze(0)
    betas_tensor = torch.tensor(betas, dtype=torch.float32).unsqueeze(0)
    
    global_orient = pose_tensor[:, :3]
    body_pose = pose_tensor[:, 3:66]
    left_hand = pose_tensor[:, 66:111]
    right_hand = pose_tensor[:, 111:156]
    
    output = model(
        global_orient=global_orient,
        body_pose=body_pose,
        left_hand_pose=left_hand,
        right_hand_pose=right_hand,
        betas=betas_tensor
    )
    
    vertices = output.vertices[0].detach().numpy()
    print(f"Generated {len(vertices)} vertices")
    print(f"Vertex range: X[{vertices[:,0].min():.3f}, {vertices[:,0].max():.3f}], "
          f"Y[{vertices[:,1].min():.3f}, {vertices[:,1].max():.3f}], "
          f"Z[{vertices[:,2].min():.3f}, {vertices[:,2].max():.3f}]")
    
    return True

# Usage example
if __name__ == "__main__":
    print("Option 1: Test basic SMPL+H loading")
    print("Option 2: Show single frame")
    print("Option 3: Play sequence")
    print("Option 4: Record sequence to video")
    
    choice = input("Choose option (1/2/3/4): ").strip()

    file = 'HumanEva/S2/Box_3_poses.npz'
    
    if choice == "1":
        test_basic_smpl()
    
    elif choice == "2":
        visualizer = SMPLHVisualizer(
            model_path='smplx/smplh/SMPLH_MALE.pkl'
        )
        visualizer.load_poses(file)
        visualizer.show_single_frame(12)  # Show first frame
        visualizer.close()
    
    elif choice == "3":
        visualizer = SMPLHVisualizer(
            model_path='smplx/smplh/SMPLH_MALE.pkl'
            )
        visualizer.load_poses(file)
        visualizer.play_sequence(render_fps=120, data_fps=40, start_frame=0, end_frame=480)  # Play first 30 frames slowly
        visualizer.close()

    elif choice == "4":
        visualizer = SMPLHVisualizer(
            model_path='smplx/smplh/SMPLH_MALE.pkl'
            )
        visualizer.load_poses(file)
        visualizer.record_sequence(
            out_path='smplh_output.mp4',
            data_fps=120,
            render_fps=30,
            start_frame=0,
            end_frame=480
        )
        visualizer.close()

    else:
        print("Invalid choice")