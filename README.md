[![Image](https://img.shields.io/badge/ROS-Noetic-purple.svg)](https://github.com/arthurgomes4)
[![Image](https://img.shields.io/badge/Gazebo-11.9.0-orange.svg)](https://github.com/arthurgomes4)

# Omni Wheels Simulation

This repository contains ROS packages for simulating omni-wheel mobile bases in Gazebo with realistic wheel-ground interaction.

## Introduction
Omni wheels or poly wheels are wheels with freely rotating rollers around the circumference which are perpendicular to the turning direction. The effect is that the wheel can be driven with full force, but will also slide laterally with great ease. These wheels are often employed in holonomic drive systems.

<p align="center">
  <img src="./README_images/omni.jpeg" width="200" title="bot">
</p>
<p align="center">
    Fig: 100mm omni wheel
</p>

## List of packages
- [omni_wheel_description](./omni_wheel_description): Contains description Xacro files for various omni-wheels. 
- [omni_wheel_control](./omni_wheel_control): Contains odometry and velocity control node scripts. These nodes when run provide topics for robot control and odometry position feedback .
- [test_base](./test_base): an example 4-wheel base using 150mm omni-wheels.

## Download and usage guide
Clone the entire repository into your local workspace with:
```
git clone https://github.com/arthurgomes4/omni_wheels_simulation.git
```
Proceed to build and source the workspace packages.

Launch gazebo with the [test_base](./test_base) model spawned along with odometry and command velocity nodes.
```
roslaunch test_base gazebo.launch
```
**NOTE**: You may have to install ros velocity controllers if they are not already present. Use command:
```
sudo apt update && sudo apt install ros-melodic-velocity-controllers
```
To control movement use:
```
rosrun teleop_twist_keyboard teleop_twist_keyboard.py
```

Additional packages:
 * gazebo-ros
 * velocity-controllers
 * controller-manager
 * joint-state-controller

[![Image](https://img.shields.io/badge/developed%20using-VSCode-green.svg)](https://code.visualstudio.com/)
[![Image](https://img.shields.io/badge/Developer-arthurgomes4-blue.svg)](https://github.com/arthurgomes4)
NEW ADDITIONS: 
Omni-Directional Mobile Robot (ROS + Gazebo Simulation)

This repository contains a complete ROS Melodic simulation of an omni-directional mobile robot, including:

URDF/Xacro robot model

Wheel actuators using gazebo_ros_control

Kinematic mapping node (cmdvel_to_wheels.py)

Fully functional /cmd_vel teleoperation

Validation of omni-wheel kinematic equations from research paper

📂 Repository Structure
omni_wheels_simulation/
│
├── omni_wheel_description/      # Wheel mesh + xacro macro
├── test_base/                   # Main robot package
│   ├── urdf/                    # test_base.xacro (robot model)
│   ├── config/                  # Controller YAMLs
│   ├── launch/                  # gazebo.launch, display.launch
│   ├── scripts/                 # cmdvel_to_wheels.py
│   ├── params/                  # Robot geometry/physical parameters
│   └── CMakeLists.txt
│
└── sample_bots/                 # Example packages (unused)

🚀 Running the Simulation
Launch Gazebo + robot + controllers + cmd_vel node:
roslaunch test_base gazebo.launch

Send velocity commands:

Forward:

rostopic pub -1 /cmd_vel geometry_msgs/Twist \
"{linear: {x: 0.2, y: 0, z: 0}, angular: {x: 0, y: 0, z: 0}}"


Sideways:

rostopic pub -1 /cmd_vel geometry_msgs/Twist \
"{linear: {x: 0, y: 0.2, z: 0}, angular: {x: 0, y: 0, z: 0}}"


Rotation:

rostopic pub -1 /cmd_vel geometry_msgs/Twist \
"{linear: {x: 0, y: 0, z: 0}, angular: {x: 0, y: 0, z: 0.5}}"

📐 Kinematic Model Implemented
𝜔
=
1
𝑅
[
1
	
−
1
	
−
(
𝐿
+
𝐻
)


1
	
1
	
(
𝐿
+
𝐻
)


1
	
−
1
	
(
𝐿
+
𝐻
)


1
	
1
	
−
(
𝐿
+
𝐻
)
]
[
𝑣
𝑥


𝑣
𝑦


𝜔
]
ω=
R
1
	​

	​

1
1
1
1
	​

−1
1
−1
1
	​

−(L+H)
(L+H)
(L+H)
−(L+H)
	​

	​

	​

v
x
	​

v
y
	​

ω
	​

	​


𝑅
=
0.076
R=0.076 m

𝐿
=
0.15
L=0.15, 
𝐻
=
0.10
H=0.10

Implemented in:
test_base/scripts/cmdvel_to_wheels.py

Includes corrections for wheel direction and ROS body-frame sign convention.

🧪 Validation

✔ Forward
✔ Sideways
✔ Rotation
✔ Diagonal
✔ Motion matches research paper equations
