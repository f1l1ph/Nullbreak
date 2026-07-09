# SCUFF-EM Docker image
# Builds scuff-cas3d with Casimir module support
#
# TODO: implement full build. SCUFF-EM builds are finicky —
# this is the long pole of Sprint 0 (R1).

FROM ubuntu:24.04

RUN apt-get update && apt-get install -y \
    build-essential \
    cmake \
    git \
    libgsl-dev \
    liblapack-dev \
    libopenblas-dev \
    python3-dev \
    && rm -rf /var/lib/apt/lists/*

# Clone and build SCUFF-EM
# TODO: pin SCUFF-EM version/commit
# RUN git clone https://github.com/HomerReid/scuff-em.git /opt/scuff-em
# WORKDIR /opt/scuff-em
# RUN autoreconf -i && ./configure && make -j$(nproc) && make install

WORKDIR /workspace
CMD ["scuff-cas3d"]
