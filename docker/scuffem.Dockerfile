# SCUFF-EM Docker image
# Builds scuff-cas3d with Casimir module support
# Based on: https://github.com/HomerReid/scuff-em

FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

# Install build dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    autoconf \
    automake \
    libtool \
    git \
    libgsl-dev \
    liblapack-dev \
    libblas-dev \
    libhdf5-serial-dev \
    python3-dev \
    gmsh \
    wget \
    && rm -rf /var/lib/apt/lists/*

# Clone and build SCUFF-EM
RUN git clone https://github.com/HomerReid/scuff-em.git /opt/scuff-em
WORKDIR /opt/scuff-em
RUN sh autogen.sh --prefix=/usr/local && make -j$(nproc) && make install

# Verify install
RUN scuff-cas3d --version || echo "scuff-cas3d not found in PATH"

WORKDIR /workspace
CMD ["bash"]
