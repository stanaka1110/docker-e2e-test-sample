FROM node:18-slim

WORKDIR /app

# システムパッケージの更新とcurlのインストール（ヘルスチェック用）
RUN apt-get update && apt-get install -y curl && apt-get clean && rm -rf /var/lib/apt/lists/*

# ファイルをコピー（相対パスで）
COPY package.json .
COPY server.js .
COPY index.html .
COPY styles.css .
COPY script.js .

# 依存関係を削除（http-serverは不要）
RUN sed -i '/"http-server"/d' package.json

EXPOSE 3000

CMD ["node", "server.js"]