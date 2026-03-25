# PB2025 哨兵导航仿真启动流程

## 环境要求

- WSL2 + Ubuntu 22.04
- ROS2 Humble
- Gazebo (Ignition)
- NVIDIA GPU (可选)

## 启动步骤

### 1. 启动 Gazebo 仿真

```bash
export LIBGL_ALWAYS_SOFTWARE=1
export IGN_RENDERING_ENGINE=ogre2
ign gazebo /home/tzq/pb_rm_simulation/src/rmu_gazebo_simulator/rmu_gazebo_simulator/resource/worlds/rmul_2025_world.sdf
```

### 2. 启动导航系统

```bash
cd ~/pb_rm_simulation
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 launch pb2025_nav_bringup rm_navigation_simulation_launch.py slam:=True use_rviz:=True
```

### 3. 控制方式

#### 键盘控制
```bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard --ros-args -r /cmd_vel:=/red_standard_robot1/cmd_vel
```

按键：
- `i` 前进，`,` 后退
- `j` 左移，`l` 右移
- `u` 左转，`o` 右转

#### 自动导航
- 在 RViz 中使用 **2D Nav Goal** 工具点击地图设定目标点

## 注意事项

1. 如果 Gazebo 闪退，加 `export LIBGL_ALWAYS_SOFTWARE=1`
2. SLAM 模式下地图实时构建
3. 机器人命名空间：`red_standard_robot1`

## 常用命令

```bash
# 查看话题
ros2 topic list | grep red_standard_robot1

# 查看节点图
rqt_graph

# 查看机器人位置
ros2 topic echo /red_standard_robot1/chassis_odometry_gt
```