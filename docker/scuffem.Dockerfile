# SCUFF-EM Docker image
# Builds scuff-cas3d with Casimir module support
# Based on: https://github.com/HomerReid/scuff-em

FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

# Install build dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    gfortran \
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
RUN sh autogen.sh --prefix=/usr/local --without-hdf5 && make -j$(nproc) && make install

# Refresh the runtime linker cache so libscuff.so.0 (installed to
# /usr/local/lib) is found; without this the binaries fail at runtime with
# "libscuff.so.0: cannot open shared object file".
RUN ldconfig

# Verify install: the binary is scuff-cas3D (capital D) and exits non-zero on
# --help, so grep its usage banner to confirm it loads its shared libraries.
RUN scuff-cas3D --help 2>&1 | grep -q "compute Casimir energy"

WORKDIR /workspace
CMD ["bash"]
