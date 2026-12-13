FROM ubuntu:22.04
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y git build-essential libssl-dev zlib1g-dev curl && rm -rf /var/lib/apt/lists/*
RUN git clone https://github.com/TelegramMessenger/MTProxy.git /app
WORKDIR /app
RUN make
RUN curl -s https://core.telegram.org/getProxySecret -o proxy-secret && curl -s https://core.telegram.org/getProxyConfig -o proxy-multi.conf
EXPOSE 443 8888
CMD ./objs/bin/mtproto-proxy -p ${PROXY_PORT:-443} -H 8888 -M 1 -S ${SECRET} --aes-pwd proxy-secret proxy-multi.conf
