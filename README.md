# Gesture-Guided Robot Learning

**Robot Adaptability through Observational Learning: A Study in Human-Robot Interaction**

## The idea

Teaching a robot a new task usually means programming it, or physically moving a second "leader" arm while the robot copies. Both are awkward for people who aren't robotics experts, and neither makes it easy to study how teaching actually goes.

This project explores a different route: a person guides a low-cost robot arm with their hands, seen by a depth camera, and the robot learns from what it watches. The test case is sorting and handling items, the kind of task you'd find in a warehouse.

The plan has three parts:

1. **Vision-based hand control** of a low-cost robot arm, using a depth camera instead of a leader arm.
2. **A gesture classifier** that turns hand movements into clear robot commands, with a proper evaluation of how well it works.
3. **A web app** that records sessions and measures learning outcomes, with analytics and data export for research, which the existing LeRobot web app doesn't offer.

## Where things stand

- [x] Intel RealSense D435i streaming colour and depth in Python
- [x] Hand tracking using color frame only
- [ ] Gesture dataset and classifier
- [ ] Hand-to-robot mapping (simulation first)
- [ ] Demonstration recording and policy training
- [ ] Introduce depth frame and compare difference
- [ ] Web app with analytics and export

## Built with

- [OpenCV](https://opencv.org/): reading, converting and displaying camera frames
- [Intel RealSense SDK](https://github.com/IntelRealSense/librealsense) (`pyrealsense2`): colour and depth from the camera
- [LeRobot](https://github.com/huggingface/lerobot) by Hugging Face: robot learning framework ([docs](https://huggingface.co/docs/lerobot))

The robot is the open-source [SO-ARM100 / SO-101](https://github.com/TheRobotStudio/SO-ARM100) arm, which works with LeRobot.

## Getting started
