# PB2025 导航参数配置总结

## 配置文件位置

- **主配置文件**: `pb2025_nav_bringup/config/simulation/nav2_params.yaml`
- **VSCode 跳转**: 按 `Ctrl+G` 输入行号即可跳转

---

## 常用参数速查

### 1. 控制器参数 (行 350-378)

| 参数 | 行号 | 说明 | 默认值 |
|------|------|------|--------|
| `translation_kp` | 351 | 翻译 PID P | 3.0 |
| `translation_ki` | 352 | 翻译 PID I | 0.1 |
| `translation_kd` | 353 | 翻译 PID D | 0.3 |
| `rotation_kp` | 355 | 旋转 PID P | 3.0 |
| `lookahead_dist` | 360 | 前视距离 | 2.0 |
| `v_linear_max` | 371 | 最大线速度 | 2.5 |
| `v_angular_max` | 373 | 最大角速度 | 3.0 |
| `enable_rotation` | 354 | 启用旋转 | false |

---

### 2. 局部代价地图 (行 383-431)

| 参数 | 行号 | 说明 | 默认值 |
|------|------|------|--------|
| `width` | 391 | 宽度(米) | 5 |
| `height` | 392 | 高度(米) | 5 |
| `resolution` | 393 | 分辨率 | 0.05 |
| `inflation_radius` | 429 | 膨胀半径 | 0.7 |
| `cost_scaling_factor` | 428 | 膨胀衰减因子 | 4.0 |

---

### 3. 全局代价地图 (行 433-477)

| 参数 | 行号 | 说明 | 默认值 |
|------|------|------|--------|
| `resolution` | 441 | 分辨率 | 0.05 |
| `inflation_radius` | 476 | 膨胀半径 | 0.7 |

---

### 4. Point_LIO 激光里程计 (行 10-83)

| 参数 | 行号 | 说明 | 默认值 |
|------|------|------|--------|
| `point_filter_num` | 15 | 点云降采样 | 8 |
| `filter_size_surf` | 17 | 地面采样大小 | 0.2 |
| `filter_size_map` | 18 | 地图采样大小 | 0.2 |
| `imu_en` | 44 | 启用 IMU | true |
| `lidar_type` | 38 | 雷达类型(1=Livox,2=Velodyne) | 2 |

---

### 5. 地形分析 (行 100-128)

| 参数 | 行号 | 说明 | 默认值 |
|------|------|------|--------|
| `scanVoxelSize` | 102 | 点云体素 | 0.05 |
| `decayTime` | 103 | 保留时间 | 0.5 |
| `useSorting` | 106 | 开启上坡 | true |
| `vehicleHeight` | 122 | 车辆高度 | 0.5 |
| `minRelZ` | 125 | 最小相对高度 | -1.5 |
| `maxRelZ` | 126 | 最大相对高度 | 0.5 |

---

### 6. SLAM Toolbox (行 194-266)

| 参数 | 行号 | 说明 | 默认值 |
|------|------|------|--------|
| `resolution` | 222 | 地图分辨率 | 0.05 |
| `min_laser_range` | 223 | 最小激光范围 | 0.3 |
| `max_laser_range` | 224 | 最大激光范围 | 10.0 |
| `map_update_interval` | 221 | 地图更新间隔 | 0.5 |
| `do_loop_closing` | 241 | 闭环检测 | false |

---

### 7. 速度变换 fake_vel_transform (行 150-158)

| 参数 | 行号 | 说明 | 默认值 |
|------|------|------|--------|
| `robot_base_frame` | 153 | 机器人基座 | gimbal_yaw |
| `fake_robot_base_frame` | 154 | 虚拟基座 | gimbal_yaw_fake |
| `init_spin_speed` | 158 | 云台初始转速 | 3.14 |

---

### 8. 手柄控制 (行 575-608)

| 参数 | 行号 | 说明 | 默认值 |
|------|------|------|--------|
| `control_mode` | 578 | 控制模式 | auto_control |
| `scale_chassis/x` | 589 | 底盘X轴缩放 | 2.5 |
| `scale_chassis/y` | 590 | 底盘Y轴缩放 | 2.5 |
| `scale_chassis/yaw` | 591 | 底盘转向缩放 | 3.0 |
| `scale_chassis_turbo/x` | 593 | 加速X | 4.0 |
| `scale_chassis_turbo/y` | 594 | 加速Y | 4.0 |

---

## 快速跳转 (Ctrl+G)

```
控制器参数: Ctrl+G → 350
局部代价地图: Ctrl+G → 383
全局代价地图: Ctrl+G → 433
Point_LIO: Ctrl+G → 10
地形分析: Ctrl+G → 100
SLAM: Ctrl+G → 194
手柄控制: Ctrl+G → 575
```

---

## 调参优先级

1. **首先**: 控制器 (350行) - `lookahead_dist`, `v_linear_max`
2. **其次**: 代价地图 (383/433行) - `width`, `height`
3. **最后**: SLAM (222行) - `resolution`