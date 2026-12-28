# Robotics AI Path · 2026

**Rahul Chaudhari — robotics software and embodied AI learning portfolio**

A working record of foundational engineering exercises and the progression toward perception, simulation, autonomous navigation and intelligent robot control. This repository contains introductory Python experiments; larger implementations live in dedicated project repositories.

## Learning trajectory

```mermaid
flowchart LR
    A["Python & embedded foundations"] --> B["ROS 2 & simulation"]
    B --> C["Perception & navigation"]
    C --> D["Manipulation & embodied AI"]
```

| Area | Status in portfolio | Evidence or next milestone |
|---|---|---|
| Foundations | Practiced | Python OOP, NumPy, terminal scripting, synthetic range processing; [Arduino Vault](https://github.com/Relvixx/Arduino-Vault) |
| Core robotics | In progress | [ROS2-Learning](https://github.com/Relvixx/ROS2-Learning); deepen URDF, Gazebo and simulation validation |
| Perception | In progress | [Learning OpenCV](https://github.com/Relvixx/Learning_OpenCV), [visual target tracking](https://github.com/Relvixx/Autonomous-Vision-Based-Target-Tracking-Robot), [OTTO gesture control](https://github.com/Relvixx/OTTO-Vision-Gesture-Control) |
| Navigation | Planned | Odometry, localization, mapping, Nav2 and reproducible simulation scenarios |
| Manipulation & embodied AI | Planned | Kinematics, control, MoveIt, learning-based perception and policies |

> [!NOTE]
> A milestone marked practiced or in progress is not a claim of mastery. This repository does not implement a ROS 2 robot, real LiDAR driver, autonomous navigation stack or trained AI model.

## Runnable foundation exercises

| Exercise | Engineering concept |
|---|---|
| [hypotenuse.py](hypotenuse.py) | Euclidean distance and NumPy |
| [robot_class.py](robot_class.py) | Object state, methods and a simplified battery model |
| [inheritance_demo.py](inheritance_demo.py) | Inheritance, method overrides and simulated fleet dispatch |
| [lidar_processing.py](lidar_processing.py) | Synthetic 360-sample range generation, invalid-reading rejection and range statistics |
| [setup_project.sh](setup_project.sh) | Bash-based project scaffolding without overwriting an existing project |
| [My_First_Robot](My_First_Robot/README.md) | Original scaffold exercise; no robot implementation |

### Example: synthetic range processing

```mermaid
flowchart LR
    A["Synthetic scan"] --> B["Reject nonfinite / nonpositive ranges"]
    B --> C["Valid ranges"]
    C --> D["Closest / farthest / mean"]
    C --> E["Empty-scan handling"]
```

The example retains the original numerical-learning objective while using deterministic synthetic input so that results can be reproduced. It is not deployed on a physical sensor.

## Run locally

Tested with Python 3.12 and NumPy 2.3.5. On a Linux machine with Python 3 and Bash:

```bash
git clone https://github.com/Relvixx/Robotics-AI-Path-2026.git
cd Robotics-AI-Path-2026
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt

python hypotenuse.py
python robot_class.py
python inheritance_demo.py
python lidar_processing.py
```

To create a new demonstration project directory:

```bash
bash setup_project.sh RobotLab
```

The script refuses to replace an existing directory. It also supports an interactive prompt when no name is supplied.

## Verification

```bash
python -m unittest discover -s tests -v
bash -n setup_project.sh
```

Automated tests cover distance calculation, range filtering and summaries, boundary cases in the toy battery model, subclass behavior and non-destructive scaffold creation. These are host-side learning-exercise tests, not hardware validation or simulation benchmarks.

## Next engineering milestones

- Build and document a repeatable ROS 2 simulation scenario.
- Add sensor interfaces and validate coordinate frames / transforms.
- Progress from perception to localization and navigation.
- Record test commands, expected behavior, known limitations and implementation links for each completed project.

The longer-term goal is to develop the skills needed for robotics software and embodied AI research. Timelines, job titles and awards are not guaranteed milestones.

---

[GitHub profile — Relvixx](https://github.com/Relvixx)
