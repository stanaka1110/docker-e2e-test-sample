#!/bin/bash

# Docker Compose を使用したE2Eテスト実行スクリプト

set -e

echo "🐳 Docker Compose でE2Eテストを実行"
echo "======================================"

# 現在のディレクトリを取得
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# コマンドライン引数の処理
COMMAND="$1"
shift || true
PYTEST_ARGS="$@"

# レポートディレクトリを作成
mkdir -p reports

case "$COMMAND" in
    "build")
        echo "🔨 Docker イメージをビルド中..."
        docker-compose build
        ;;
    "test")
        echo "🧪 E2Eテストを実行中..."
        if [ -n "$PYTEST_ARGS" ]; then
            docker-compose run --rm test-runner ./run_tests_docker.sh $PYTEST_ARGS
        else
            docker-compose run --rm test-runner
        fi
        ;;
    "up")
        echo "🚀 サービスを起動中..."
        docker-compose up -d counter-app
        echo "✅ カウンターアプリが起動しました: http://localhost:3000"
        ;;
    "down")
        echo "🛑 サービスを停止中..."
        docker-compose down
        ;;
    "logs")
        SERVICE="${1:-counter-app}"
        echo "📋 $SERVICE のログを表示..."
        docker-compose logs -f "$SERVICE"
        ;;
    "clean")
        echo "🧹 Docker リソースをクリーンアップ中..."
        docker-compose down -v
        docker-compose rm -f
        docker system prune -f
        ;;
    "interactive")
        echo "🔧 テストコンテナに対話的にアクセス..."
        docker-compose run --rm test-runner bash
        ;;
    "full")
        echo "🎯 フルテスト実行（ビルド → テスト実行）..."
        docker-compose build
        docker-compose run --rm test-runner
        ;;
    *)
        echo "📖 使用方法:"
        echo "  $0 build              - Dockerイメージをビルド"
        echo "  $0 test [args]        - テストを実行（pytestの引数を渡せます）"
        echo "  $0 up                 - カウンターアプリを起動"
        echo "  $0 down               - サービスを停止"
        echo "  $0 logs [service]     - ログを表示"
        echo "  $0 clean              - Dockerリソースをクリーンアップ"
        echo "  $0 interactive        - テストコンテナに対話的にアクセス"
        echo "  $0 full               - フルテスト実行"
        echo ""
        echo "📝 テスト実行例:"
        echo "  $0 test                           # 全テスト実行"
        echo "  $0 test tests/test_counter_basic.py  # 特定テスト実行"
        echo "  $0 test -k \"basic\"                # パターンマッチ"
        echo "  $0 test -v --tb=short            # 詳細出力"
        echo ""
        echo "🔗 レポート: reports/report.html"
        exit 1
        ;;
esac

echo "✅ 完了!"