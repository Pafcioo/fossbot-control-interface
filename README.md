# Interface for controlling the fossbot robot
- [Introduction](#introduction)
- [Workspace configuration](#workspace-configuration)
  - [Prerequisites](#prerequisites)
  - [Clone the GitHub repository](#clone-the-github-repository)
  - [Prepare X11 access and allow for GUI-enabled Docker containers](#prepare-x11-access-and-allow-for-gui-enabled-docker-containers)
  - [Docker setup](#docker-setup)
    - [CPU-only version](#cpu-only-version)
    - [GPU version](#gpu-version)
- [Launching the control interface](#launching-the-control-interface)
- [Launch arguments](#launch-arguments)
  - [Examples](#examples)
- [How to use the interface](#how-to-use-the-interface)
  - [Window movement control](#window-movement-control)
  - [Plot of the position and velocity of the fossbot](#plot-of-the-position-and-velocity-of-the-fossbot)
  - [Plot of the lidar scan data](#plot-of-the-lidar-scan-data)
  - [Gesture steering of the fossbot](#gesture-steering-of-the-fossbot)
  - [Closing the interface](#closing-the-interface)
- [Contributing to the repository](#contributing-to-the-repository)
  - [ROS2 packages developed for the interface](#ros2-packages-developed-for-the-interface)
  - [Building packages](#building-packages)
- [Possible issues](#possible-issues)

## Introduction

This repository contains a control interface for the FOSSBot robot. It allows the user to:

- view the lidar data and the odometry data of the robot,
- view the image from the robot's camera,
- control the robot in two ways: manually, by clicking in a dedicated window, or with hand gestures (requires a camera connected to the computer).

The interface and its packages are developed for the ROS 2 Jazzy distribution.

The repository includes the [FOSSBotEduSim](https://github.com/<user>/FOSSBotEduSim) submodule, which provides the FOSSBot robot together with its ROS 2 topics, services, actions and launch files for the simulators (RViz and Gazebo).

## Workspace configuration

### Prerequisites

- Docker Engine with the Docker Compose plugin
- Internet connection for the first build of the images
- For the GPU version: NVIDIA drivers and `nvidia-container-toolkit`
- Built-in or USB camera, required only for gesture steering (without it, use the default `manual` steering mode)

> [!NOTE]
> The interface was tested on Ubuntu 26.04 with Wayland. Other environments were not tested.

### Clone the GitHub repository 

```bash
git clone --recurse-submodules https://github.com/Pafcioo/fossbot-control-interface.git
```
> [!WARNING]
> `--recurse-submodules` in this instance is essential to run the simulator with the FOSSBot

### Prepare X11 access and allow for GUI-enabled Docker containers
```bash
source ./configure_interface.sh
```
> [!WARNING]
> Make sure to use this command every time you open a new terminal, if you will compose up containers

### Docker setup
#### CPU-only version 
To **run** all containers, paste this command to CLI:
```
docker compose -f .devcontainer/docker-compose.yml up -d
```
To **stop** all containers, paste this command to CLI:
```
docker compose -f .devcontainer/docker-compose.yml down
```
#### GPU version 
To **run** all containers, paste this command to CLI:
```
docker compose -f .devcontainer/docker-compose.yml -f .devcontainer/docker-compose.nvidia.yml up -d
```
To **stop** all containers, paste this command to CLI:
```
docker compose -f .devcontainer/docker-compose.yml -f .devcontainer/docker-compose.nvidia.yml down
```

> [!WARNING]
> If you are using the interface for the first time, but previously used FOSSBotEduSim repository, add `--build` flag to `docker compose` command

## Launching the control interface

After you composed docker containers, to launch the interface you have to attach to a running container `ros2_fossbot_control_interface` by typing into CLI:
```
docker exec -it ros2_fossbot_control_interface bash
```
and then paste this command:
```
ros2 launch launch_control_interface launch.py
```

## Launch arguments

Every argument is optional and is passed in the form `name:=value`:

```bash
ros2 launch launch_control_interface launch.py steering_mode:=gesture window_width:=800
```

To list all arguments with their defaults and descriptions:

```bash
ros2 launch launch_control_interface launch.py --show-args
```

| Argument | Default | Allowed values | Description |
|---|---|---|---|
| `steering_mode` | `manual` | `manual`, `gesture` | Steering method of the FOSSBot. `manual` starts the window control (the robot drives forward or backwards depending of the cursor position in the window), `gesture` starts hand gesture steering using the camera image. |
| `camera_source` | `/camera/image_raw` | any `sensor_msgs/Image` topic | ROS topic the camera image is read from. |
| `window_width` | `512` | integer (pixels) | Width of the control window. |
| `window_height` | `512` | integer (pixels) | Height of the control window. |
| `line_thickness` | `5` | integer (pixels) | Thickness of the line drawn in the control window. |

### Examples

Default launch (manual steering with the cursor):

```bash
ros2 launch launch_control_interface launch.py
```

Steering with hand gestures:

```bash
ros2 launch launch_control_interface launch.py steering_mode:=gesture
```

Larger control window with a thinner line:

```bash
ros2 launch launch_control_interface launch.py window_width:=800 window_height:=600 line_thickness:=2
```

Using a different camera topic:

```bash
ros2 launch launch_control_interface launch.py camera_source:=/my_camera/image_raw
```

>[!NOTE]
>- If you don't have a camera, don't change the `steering_mode` at all, because you won't have an interface for controlling the robot(default is `manual`)
>- Only one steering mode runs at a time, so `manual` and `gesture` do not compete for `/cmd_vel`.
>- `window_width`, `window_height` and `line_thickness` only affect manual steering.
>- An invalid value for `steering_mode` is rejected at launch with an error listing the allowed choices.

## How to use the interface

### Window movement control

<img src="docs/images/window_control.png" alt="Control window with a black background and a horizontal blue line in the middle" width="400">

- Click above the horizontal line and the FOSSBot drives forward.
- Click below the line and the FOSSBot drives backwards.

### Plot of the position and velocity of the FOSSBot

<img src="docs/images/pos_vel_plot.png" alt="Live plot of the x-component of the FOSSBot position and velocity" width="400">

The plot displays the x-component of the position and velocity of the fossbot.

### Plot of the lidar scan data

<img src="docs/images/lidar_plot.png" alt="Plot of the lidar scan data from the FOSSBot" width="400">

The plot displays the lidar data from the FOSSBot.

### Gesture steering of the FOSSBot

Show your hand to the camera. Left and right are given from your point of view, as the camera image is mirrored.

| Gesture | Movement command |
|---|---|
| Fist, thumb pointing left | Turn left |
| Fist, thumb pointing right | Turn right |
| Index finger only | Forward |
| Index finger pointing left | Forward left |
| Index finger pointing right | Forward right |
| Index finger and middle and/or ring finger | Fast forward |
| Pinky only | Fast spin |
| All fingers extended | Back |
| Any other gesture, or no hand in view | Stop |

### Closing the interface
You can either close every window one-by-one by clicking the X on the windows, or Ctrl+C in CLI to close all at once

## Contributing to the repository
### ROS2 packages developed for the interface
| Package | What it does |
|---|---|
| `display_interface` | Displays window of the camera image(`disp_camera_image.py`), plotting lidar data(`lidar_plot_live.py`) and odometry data(`odometry_plot_live.py`) |
| `gesture_control` | Recognises hand gestures and translates them into movement commands that are sent to the ROS2 topic `/cmd_vel` |
| `launch_control_interface` | Includes launch.py file for launching all nodes from packages included in the `fossbot_control_interface` and allows for parameters |
| `window_cmd_vel_pub` | Displays window for controlling movement of the FOSSBot, by sending messages to the ROS2 topic `/cmd_vel` |
### Building packages

The ROS 2 packages are built when the Docker image of the interface is built.

If you modify the Python code of an existing package, you do not have to rebuild it, because the workspace is built with `--symlink-install`. Restart the node (or the whole launch file) to apply the changes.

You have to rebuild the workspace in the following cases:

- you added a new package,
- you added a new node or changed `entry_points` in `setup.py`,
- you added new files that need to be installed (for example launch files or resources listed in `data_files`).

To rebuild, run inside the container:

```bash
cd /fossbot_control_interface_ros2/ws
colcon build --symlink-install
source install/setup.bash
```

You can also rebuild the Docker image by adding the `--build` flag to the `docker compose` command.

## Possible issues
- When using camera for gesture steering, make sure to close other apps that might be using it. Otherwise interface won't launch.
