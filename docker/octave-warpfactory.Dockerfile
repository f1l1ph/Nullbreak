# Octave + Warp Factory Docker image
# Warp Factory (Helmerich et al. 2024, CQG) on GNU Octave
#
# Task 0: test Octave compatibility with Warp Factory.
# If incompatible, flag MATLAB license cost to Filip — do NOT buy anything.

FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y \
    octave \
    octave-dev \
    git \
    python3 \
    wget \
    && rm -rf /var/lib/apt/lists/*

# Verify octave works
RUN octave --version | head -1

# Clone Warp Factory (MIT, Helmerich et al. 2024) at a pinned commit.
ARG WARPFACTORY_COMMIT=03b10cb02e73998af28db87201a43f2fa0e30319
RUN git clone https://github.com/NerdsWithAttitudes/WarpFactory.git /opt/warp-factory \
    && git -C /opt/warp-factory checkout ${WARPFACTORY_COMMIT}

# Apply the GNU Octave compatibility patch (see docker/warpfactory-octave/).
COPY docker/warpfactory-octave/octave-compat.patch /tmp/octave-compat.patch
RUN git -C /opt/warp-factory apply /tmp/octave-compat.patch

# Octave shims for MATLAB-only functions (string, gpuArray, pagemtimes, ...).
# Scripts must put this dir on the Octave path before Warp Factory.
COPY docker/warpfactory-octave/shims/ /opt/warpfactory-octave-shims/

# Verify the Alcubierre -> energy tensor -> energy conditions pipeline runs and
# that the Null Energy Condition is violated (negative energy, as expected).
RUN octave --no-gui --eval "\
    addpath('/opt/warpfactory-octave-shims'); \
    addpath(genpath('/opt/warp-factory')); \
    m = metricGet_Alcubierre([1,16,16,16],[1,8,8,8],2,4,1); \
    e = getEnergyTensor(m, 0, 'fourth'); \
    map = getEnergyConditions(e, m, 'Null', 12, 3, 0, 0); \
    assert(min(map(:)) < 0, 'expected NEC violation'); \
    printf('WarpFactory/Octave OK: min(NEC)=%g\n', min(map(:)));"

WORKDIR /workspace
CMD ["octave", "--no-gui"]
