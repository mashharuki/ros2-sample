# ros2-sample

Ros2検証用のプロジェクト

## セットアップ

このマシン（Raspberry Pi OS / Debian 13 trixie）には ROS2 の apt パッケージが提供されていないため、
Docker（`ros:jazzy` イメージ）上で ROS2 Jazzy を動かす構成にしています。
（Foxy は Ubuntu 20.04 専用かつ既に EOL のため、現行の LTS である Jazzy を採用）

### 前提
- Docker / Docker Compose が利用可能なこと

### コンテナに入る

```bash
docker compose run --rm ros2
```

初回は `ros:jazzy` イメージが自動で pull されます。コンテナ内では `/opt/ros/jazzy/setup.bash` が
自動で source されるので、そのまま `ros2` コマンドが使えます。

```bash
ros2 pkg list
ros2 topic list
```

### ワークスペース

`ws/` ディレクトリをコンテナの `/ws` にマウントしています。ROS2 パッケージは `ws/src/` 以下に配置し、
コンテナ内で colcon ビルドしてください。

```bash
cd /ws
colcon build
source install/setup.bash
```

### 動作確認例（2ターミナル）

```bash
# ターミナル1
docker compose run --rm ros2
ros2 run demo_nodes_cpp talker

# ターミナル2
docker compose run --rm ros2
ros2 run demo_nodes_cpp listener
```

## Claude Code Agent Skill

[ros2-engineering-skills](https://github.com/dbwls99706/ros2-engineering-skills) をプラグインとして導入しています。
ワークスペース/ノード/QoS/ros2_control/Nav2/MoveIt 2 などのROS2エンジニアリング領域で、Claude Codeが参照します。

`.claude/settings.json` にマーケットプレイス登録と有効化設定をコミット済みのため、このリポジトリを開けば
自動的に有効になります（未導入の場合は Claude Code が案内します）。手動で入れる場合は以下の通りです。

```bash
claude plugin marketplace add dbwls99706/ros2-engineering-skills
claude plugin install ros2-engineering@ros2-engineering-skills --scope project
```

## 参考文献
- [ROS2 開発者ドキュメント](https://docs.ros.org/en/jazzy/index.html)
- [はじめてのROS2：環境構築](https://zenn.dev/dalab/articles/87f4a2acf7b1c3)
- [ros:jazzy Docker Hub](https://hub.docker.com/_/ros)
- [ros2-engineering-skills (Agent Skill)](https://github.com/dbwls99706/ros2-engineering-skills)
