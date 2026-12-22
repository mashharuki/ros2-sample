# ROS 2 Jazzy (Ubuntu 24.04, サポートは 2029-05 まで) の学習用開発環境
# osrf/ros:*-desktop-full は amd64 のみなので、arm64 (Apple Silicon) 対応の ros:jazzy-ros-base に apt で足す
FROM ros:jazzy-ros-base

ENV DEBIAN_FRONTEND=noninteractive \
    ROS_DISTRO=jazzy \
    DISPLAY=:1 \
    LIBGL_ALWAYS_SOFTWARE=1 \
    QT_X11_NO_MITSHM=1

RUN apt-get update && apt-get install -y --no-install-recommends \
      # ROS 2 本体 + RViz / rqt
      ros-jazzy-desktop \
      # Gazebo (gz-sim) と ROS 連携
      ros-jazzy-ros-gz \
      # 月 4 の主役: URDF / TF / 制御 / SLAM / ナビ
      ros-jazzy-xacro \
      ros-jazzy-tf2-tools \
      ros-jazzy-ros2-control \
      ros-jazzy-ros2-controllers \
      ros-jazzy-gz-ros2-control \
      ros-jazzy-slam-toolbox \
      ros-jazzy-navigation2 \
      ros-jazzy-nav2-bringup \
      ros-jazzy-teleop-twist-keyboard \
      # ビルド・開発ツール
      python3-colcon-common-extensions \
      python3-rosdep \
      python3-pip \
      git nano less \
      # ブラウザで GUI を見るための仮想ディスプレイ + noVNC
      xvfb x11vnc openbox novnc websockify \
    && rm -rf /var/lib/apt/lists/*

# どのシェルでも ROS 2 とワークスペースを読み込む
RUN echo 'source /opt/ros/jazzy/setup.bash' >> /etc/bash.bashrc \
 && echo '[ -f /ws/install/setup.bash ] && source /ws/install/setup.bash' >> /etc/bash.bashrc

COPY docker/entrypoint.sh /usr/local/bin/entrypoint.sh
RUN chmod +x /usr/local/bin/entrypoint.sh

WORKDIR /ws
ENTRYPOINT ["/usr/local/bin/entrypoint.sh"]
CMD ["sleep", "infinity"]
