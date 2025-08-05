FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive

ARG UID=1000 # ホストのユーザーIDと一致させる
ARG FIREFOX_VERSION=latest # Firefoxのバージョン指定（デフォルト: latest）

RUN sed -i.org -e 's|ports.ubuntu.com|jp.archive.ubuntu.com|g' /etc/apt/sources.list \
        && apt update \
        && apt install -y software-properties-common wget \
        && add-apt-repository ppa:mozillateam/ppa \
        && apt update \
        && if [ "$FIREFOX_VERSION" = "latest" ]; then \
            apt install -y firefox-esr firefox-esr-locale-ja; \
        else \
            apt install -y firefox-esr=${FIREFOX_VERSION}* firefox-esr-locale-ja=${FIREFOX_VERSION}*; \
        fi \
        && apt install -y \
        tzdata \
        dbus-x11 \
        fcitx-mozc \
        pulseaudio \
        fonts-noto-cjk \
        locales \
        libpci-dev \
        && ln -s -f /usr/share/zoneinfo/Asia/Tokyo /etc/localtime \
        && dpkg-reconfigure tzdata \
        && locale-gen ja_JP.UTF-8 \
        && touch /root/.Xauthority \
        && apt clean \
        && rm -rf /var/lib/apt/lists/* \
        && usermod -l user $(getent passwd ${UID} | cut -d: -f1) || useradd -m -u ${UID} user

ENV LANG=ja_JP.UTF-8
ENV LANGUAGE=ja_JP:ja
ENV LC_ALL=ja_JP.UTF-8
ENV XMODIFIERS=@im=fcitx
ENV GTK_IM_MODULE=fcitx
ENV QT_IM_MODULE=fcitx

RUN echo '#!/bin/bash\nfcitx &\nexec firefox-esr' > /usr/local/bin/start.sh \
        && chmod +x /usr/local/bin/start.sh

CMD ["/usr/local/bin/start.sh"]