# カウンターアプリ Python E2Eテスト

このプロジェクトは、DockerのFirefoxを使用してカウンターアプリのE2Eテストを実行するPythonテストスイートです。

## 📁 プロジェクト構成

```
python-e2e-tests/
├── tests/                      # テストファイル
│   ├── base_test.py            # ベーステストクラス
│   ├── test_counter_basic.py   # 基本機能テスト
│   ├── test_counter_performance.py # パフォーマンステスト
│   └── test_counter_ui.py      # UIテスト
├── conftest.py                 # pytest設定
├── run_tests.py               # テスト実行スクリプト
├── setup_docker_env.sh        # 環境セットアップスクリプト
├── requirements.txt           # Python依存関係
└── README.md                  # このファイル
```

## 🛠️ セットアップ

### 1. 前提条件

- Python 3.8以上
- Docker & Docker Compose
- カウンターアプリが起動済み (`http://localhost:3000`)

### 2. 環境セットアップ

```bash
# セットアップスクリプトを実行
./setup_docker_env.sh
```

または手動セットアップ:

```bash
# Python仮想環境の作成
python3 -m venv venv
source venv/bin/activate

# 依存関係のインストール
pip install -r requirements.txt

# X11転送の設定（Linux環境の場合）
export DISPLAY=:0
xhost +local:docker
```

## 🧪 テスト実行

### 基本的な実行方法

1. **カウンターアプリを起動**:
```bash
cd ../counter-app
npm run dev
```

2. **Firefoxコンテナを起動**:
```bash
cd ../docker
docker-compose up -d
```

3. **テストを実行**:
```bash
# 自動セットアップ付きでテスト実行
python run_tests.py --install-deps

# 基本的なテスト実行
python run_tests.py

# ヘッドレスモードで実行
python run_tests.py --headless
```

### pytest直接実行

```bash
# すべてのテストを実行
pytest tests/ -v

# 特定のテストファイルを実行
pytest tests/test_counter_basic.py -v

# 特定のテストケースを実行
pytest tests/test_counter_basic.py::TestCounterBasic::test_page_loads_correctly -v

# HTMLレポート付きで実行
pytest tests/ -v --html=reports/report.html --self-contained-html
```

## 📊 テスト内容

### 基本機能テスト (`test_counter_basic.py`)
- ページの正しい読み込み
- カウンター増加機能
- カウンター減少機能  
- 増加・減少の組み合わせ操作
- ボタンスタイルの確認

### パフォーマンステスト (`test_counter_performance.py`)
- 高速クリック時のパフォーマンス (100回クリック)
- 交互クリックのストレステスト
- 大きな数値での動作確認 (500回クリック)
- 同時操作のシミュレーション

### UIテスト (`test_counter_ui.py`)
- レスポンシブデザイン (デスクトップ/タブレット/モバイル)
- ボタンのホバー効果
- カウンター表示のフォーマット
- レイアウト構造の確認

## 🔧 テストオプション

### コマンドラインオプション

```bash
# ヘッドレスモードで実行
python run_tests.py --headless

# アプリケーション起動確認をスキップ
python run_tests.py --skip-app-check

# 依存関係を自動インストール
python run_tests.py --install-deps

# 特定のテストパターンのみ実行
python run_tests.py -k "basic"

# 並列実行（高速化）
python run_tests.py -n auto
```

### pytest追加オプション

```bash
# 失敗時に即座に停止
python run_tests.py -x

# 詳細出力
python run_tests.py -vvv

# 最後に失敗したテストのみ再実行
python run_tests.py --lf
```

## 📈 レポート

テスト実行後、以下のレポートが生成されます：

- `reports/report.html` - HTMLテストレポート
- `reports/screenshots/` - 失敗時のスクリーンショット

## 🐳 Docker環境について

このテストスイートは以下のDocker設定を使用します：

- **Firefoxコンテナ**: `../docker/docker-compose.yml`で定義
- **X11転送**: GUI表示のためのX11転送設定
- **ネットワーク**: `host.docker.internal:3000`でアプリにアクセス

## 🔍 トラブルシューティング

### よくある問題

1. **アプリが起動していない**:
```bash
cd ../counter-app && npm run dev
```

2. **Firefoxコンテナが起動しない**:
```bash
cd ../docker && docker-compose down && docker-compose up -d
```

3. **X11転送の問題（Linux）**:
```bash
export DISPLAY=:0
xhost +local:docker
```

4. **依存関係の問題**:
```bash
pip install -r requirements.txt --force-reinstall
```

### ログの確認

```bash
# Dockerコンテナのログ
docker-compose -f ../docker/docker-compose.yml logs firefox

# テストの詳細ログ
python run_tests.py -vvv --tb=long
```

## 🚀 CI/CD統合

GitHub ActionsやJenkinsでの実行例：

```yaml
- name: Run E2E Tests
  run: |
    cd python-e2e-tests
    python run_tests.py --headless --skip-app-check
  env:
    DISPLAY: ":99"
```

## 📝 テストの追加

新しいテストを追加する場合：

1. `tests/`ディレクトリに新しいファイルを作成
2. `BaseTest`クラスを継承
3. `test_`で始まるメソッドを作成
4. 必要に応じて`conftest.py`にフィクスチャを追加