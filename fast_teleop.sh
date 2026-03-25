#!/bin/bash
# 快速键盘控制脚本

ros2 run teleop_twist_keyboard teleop_twist_keyboard \
  --ros-args \
  -r /cmd_vel:=/red_standard_robot1/cmd_vel \
  --remap __node:=teleop_fast \
  -p speed:=2.0 \
  -p turn:=2.0
