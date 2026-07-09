# Octave + Warp Factory Docker image
# Warp Factory (Helmerich et al. 2024, CQG) on GNU Octave
#
# Task 0: test Octave compatibility with Warp Factory.
# If incompatible, flag MATLAB license cost to Filip — do NOT buy anything.

FROM octave/octave:latest

RUN apt-get update && apt-get install -y \
    git \
    python3 \
    && rm -rf /var/lib/apt/lists/*

# Clone Warp Factory repository
# TODO: find and clone the actual Warp Factory repo
# RUN git clone <warp-factory-repo> /opt/warp-factory

WORKDIR /workspace
# CMD ["octave", "--no-gui", "/opt/warp-factory/main.m"]
