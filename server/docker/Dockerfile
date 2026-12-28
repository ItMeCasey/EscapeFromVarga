FROM eclipse-temurin:25-jre

ARG NEOFORGE_VERSION=26.3.0.119
ENV NEOFORGE_VERSION=${NEOFORGE_VERSION} \
    SERVER_DIR=/data \
    MEMORY_MIN=4G \
    MEMORY_MAX=8G \
    EULA=false

RUN apt-get update && apt-get install -y --no-install-recommends \
      curl unzip ca-certificates \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /opt/neoforge

# Pre-install NeoForge server libraries into the image so container startup is fast.
RUN curl -fsSL -o neoforge-installer.jar \
      "https://maven.neoforged.net/releases/net/neoforged/neoforge/${NEOFORGE_VERSION}/neoforge-${NEOFORGE_VERSION}-installer.jar" \
    && java -jar neoforge-installer.jar --installServer /opt/neoforge \
    && rm -f neoforge-installer.jar neoforge-installer.jar.log

COPY entrypoint.sh /usr/local/bin/entrypoint.sh
RUN chmod +x /usr/local/bin/entrypoint.sh

VOLUME ["/data"]
WORKDIR /data

EXPOSE 25565/tcp 24454/udp

ENTRYPOINT ["/usr/local/bin/entrypoint.sh"]
