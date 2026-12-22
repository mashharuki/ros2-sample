# ros2-sample

ROS 2 検証用のプロジェクト。Docker（Apple Silicon でそのまま動く arm64 イメージ）で ROS 2 Jazzy + Gazebo + Nav2 + SLAM Toolbox を使う。

## 構成

| パス | 内容 |
|---|---|
| `Dockerfile` | `ros:jazzy-ros-base`（Ubuntu 24.04）に desktop / Gazebo / ros2_control / SLAM Toolbox / Nav2 を追加 |
| `compose.yaml` | 起動設定。`./ws` を `/ws` にマウント、noVNC を `127.0.0.1:6080` に公開 |
| `docker/entrypoint.sh` | 仮想ディスプレイ + VNC + noVNC を起動 |
| `ws/src/` | ROS 2 パッケージ置き場（colcon ワークスペース） |

## 使い方

```bash
docker compose build          # 初回のみ。数 GB ダウンロードするので 10〜20 分かかる
docker compose up -d
docker compose exec ros bash  # コンテナに入る（ROS 2 は自動で source される）
```

動作確認（コンテナ内、2 つのターミナルで）:

```bash
ros2 run demo_nodes_cpp talker
ros2 run demo_nodes_py listener
```

GUI（RViz / Gazebo / rqt）はブラウザで **http://localhost:6080/vnc.html** を開き、「Connect」を押す。コンテナ内で `rviz2` や `gz sim` を起動すると、そこに表示される。

ワークスペースのビルド:

```bash
cd /ws
rosdep update && rosdep install --from-paths src --ignore-src -y
colcon build --symlink-install
source install/setup.bash
```

停止: `docker compose down`（`ws/` の中身はホスト側に残る）

## 注意

- ROS のバージョンは Jazzy（2029-05 までサポート）。Docker は Apple Silicon で native 動作させるため、`osrf/ros:*-desktop-full`（amd64 のみ）は使っていない。
- GUI は仮想ディスプレイ上のソフトウェア描画。Gazebo は重いので、最初は軽いワールドから。ホスト GPU は使えない。
- noVNC はパスワードなし。`127.0.0.1` にしか公開していないので、`compose.yaml` のポート指定を `0.0.0.0` に変えないこと。
- ホストと別ネットワークなので、実機ロボットとの DDS 通信は macOS の Docker では難しい。実機連携の段階で Linux マシンや Pi 側に ROS を置く。
