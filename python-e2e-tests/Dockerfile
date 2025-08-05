FROM python:3.11-slim

# 作業ディレクトリの設定
WORKDIR /app

# システムパッケージの更新とFirefox依存関係のインストール
RUN apt-get update && apt-get install -y \
    wget \
    curl \
    gnupg \
    software-properties-common \
    firefox-esr \
    xvfb \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# geckodriver のインストール
RUN GECKO_VERSION=$(curl -s https://api.github.com/repos/mozilla/geckodriver/releases/latest | grep -Po '"tag_name": "\K.*?(?=")') && \
    wget -O /tmp/geckodriver.tar.gz https://github.com/mozilla/geckodriver/releases/download/$GECKO_VERSION/geckodriver-$GECKO_VERSION-linux64.tar.gz && \
    tar -xzf /tmp/geckodriver.tar.gz -C /usr/local/bin && \
    chmod +x /usr/local/bin/geckodriver && \
    rm /tmp/geckodriver.tar.gz

# Python依存関係をコピーしてインストール
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# テストコードをコピー
COPY . .

# 環境変数の設定
ENV PYTHONPATH=/app
ENV DISPLAY=:99

# テスト実行用のスクリプトを作成
RUN echo '#!/bin/bash\n\
set -e\n\
# Xvfbを起動（ヘッドレス表示）\n\
Xvfb :99 -screen 0 1920x1080x24 &\n\
XVFB_PID=$!\n\
\n\
# Xvfbが起動するまで少し待機\n\
sleep 2\n\
\n\
# テスト実行\n\
python -m pytest "$@"\n\
\n\
# 終了時にXvfbを停止\n\
kill $XVFB_PID 2>/dev/null || true\n\
' > /app/run_tests_docker.sh && chmod +x /app/run_tests_docker.sh

# デフォルトコマンド
CMD ["./run_tests_docker.sh", "tests/", "-v", "--html=reports/report.html", "--self-contained-html"]