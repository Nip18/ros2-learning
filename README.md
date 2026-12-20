# ros2-learning

ROS 2 learning projects by Nipun Pandkar, built with ROS 2 Lyrical on Ubuntu 26.04 (WSL2).

## fake_sensor

A Python package with two nodes that talk over a topic:

- `temp_publisher` publishes a simulated temperature (about 38-42 C) on `/temperature` once per second.
- `temp_subscriber` listens on `/temperature` and prints OK or WARNING (threshold 41.5 C).

The threshold check is the same idea as the rule-based health classification in my MODTwin project (ESP32 digital twin).

## Build and run

Requires ROS 2 Lyrical installed and sourced.

    mkdir -p ~/ros2_ws/src && cd ~/ros2_ws/src
    git clone https://github.com/Nip18/ros2-learning.git
    cd ~/ros2_ws
    colcon build --symlink-install
    source install/setup.bash

Then in two terminals:

    ros2 run fake_sensor temp_publisher
    ros2 run fake_sensor temp_subscriber

    Or start both nodes with one command:

        ros2 launch fake_sensor 
    fake_sensor.launch.py

Inspect the running system:

    ros2 topic list -t
    ros2 topic echo /temperature
    ros2 topic hz /temperature

## Record and replay (rosbag)

Record the temperature topic and replay it with the publisher stopped:

    ros2 bag record -o temp_run --topics /temperature
    ros2 bag play temp_run

The subscriber receives the recorded data exactly as it did live.

## TF frames

Static transforms for a small frame tree (base_link -> sensor -> marker, and base_link -> gripper):

    ros2 run tf2_ros static_transform_publisher --x 1 --y 0 --z 0.5 --frame-id base_link --child-frame-id sensor
    ros2 run tf2_ros static_transform_publisher --x 0.5 --y 0 --z 1.0 --frame-id base_link --child-frame-id gripper
    ros2 run tf2_ros static_transform_publisher --x 0 --y 0 --z 0.2 --frame-id sensor --child-frame-id marker
    ros2 run tf2_ros tf2_echo base_link marker
    ros2 run tf2_tools view_frames

![TF tree in RViz](docs/tf_rviz.png)
![TF tree from view_frames](docs/tf_tree.png)

## What this covers

Nodes, topics, std_msgs/Float32, timers and callbacks, colcon builds, entry points in setup.py.

## Roadmap

- [x] Parameters and a launch file
- [x] rosbag recording and replay
- [x] TF frames
- [ ] Serial bridge to bring real ESP32 and MPU6050 sensor data into ROS 2
- [ ] Short GIF of the nodes running
