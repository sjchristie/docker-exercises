FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive

# Install curl/ca-certificates and set up Node.js 16.x from NodeSource
RUN apt-get update && apt-get install -y --no-install-recommends \
    ca-certificates \
    curl \
    gnupg \
    && curl -fsSL https://deb.nodesource.com/setup_16.x | bash - \
    && apt-get install -y --no-install-recommends nodejs \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copy dependency manifests first for better layer caching
COPY package*.json ./

RUN npm install && npm install --no-save serve

# Copy the rest of the application source
COPY . .
RUN npm run build

EXPOSE 5001

CMD ["npx", "serve", "-s", "-l", "5001", "build"]

