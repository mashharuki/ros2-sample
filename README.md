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

## サンプルパッケージ: 壁キーパー（`ws/src/`）

壁から 20 cm を保つロボットの 1 次元シミュレーション。ノード間の通信、カスタムメッセージ、サービス、launch、`ros2 bag` を一通り使う。

| パッケージ | 内容 |
|---|---|
| `robot_interfaces` | `msg/Distance.msg`（距離 + ノイズ）、`srv/SetTarget.srv`（目標距離の変更） |
| `wall_keeper` | `simulator`（`/cmd_vel` を受けて距離を `/distance` に出す）、`controller`（P 制御）、launch、`config/params.yaml` |

```
simulator ──/distance──▶ controller
    ▲                        │
    └──────/cmd_vel──────────┘        サービス: /set_target
```

```bash
# コンテナ内（docker compose exec ros bash）
cd /ws && colcon build --symlink-install && source install/setup.bash

# 起動（Ctrl+C で止める。& でバックグラウンドにしたら kill で止めること）
ros2 launch wall_keeper wall_keeper.launch.py

# 別ターミナルで
ros2 topic echo /distance                       # 距離が 1.0 → 0.20 に収束する
ros2 service call /set_target robot_interfaces/srv/SetTarget "{target_m: 0.5}"
ros2 param set /controller kp 3.0               # ゲインを変えて応答を見る
ros2 bag record -o demo /distance /cmd_vel      # 記録（Ctrl+C で終了）
ros2 bag play demo                              # 再生
```

動作確認（2026-12-23）: ビルド成功、50 Hz で配信、目標 0.20 m に収束（0.195 m）、`/set_target` で 0.50 m に変更して追従、負の値は拒否、bag の記録と再生。

試す課題: `kp` を 0.5 / 1.5 / 5.0 に変えて応答をプロットする（月 5 の PID 調整の予習）。`noise_std_m` を増やしたときの挙動も見る。
