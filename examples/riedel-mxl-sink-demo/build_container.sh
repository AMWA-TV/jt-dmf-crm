#!/bin/bash

set -eu

demo_dir="$(cd "$(dirname "$0")" && pwd)"
mxl_dir="${demo_dir}/../../../mxl-multiview"
revision="ce5ac2bffa5d4cc14e1202d5a1ccca3b68f67ca3"

if [ "$(git -C "$mxl_dir" rev-parse HEAD)" != "$revision" ]; then
    echo "MXL checkout must be at $revision: $mxl_dir" >&2
    exit 1
fi

docker build --network=host -t mxldemo:v1 -f "$mxl_dir/examples/Dockerfile" "$mxl_dir"