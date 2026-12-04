# Changelog
This document provides an overview of changes between releases of this document.

## Unreleased

- Add an optional strict manifest validation profile that permits `x-` extensions.
- Align the examples and schema: place `host_capabilities` under `requirements`,
  use `cpu` and `memory` in the mixed example, rename audio `channel_count` to
  `channels`, and use feed/output names for ancillary data.
- Use explicit per-second units in throughput examples and add schema support
  for data formats, value ranges, and cache.
- Check numeric range ordering in the bundled validator.
- Align the sink demo's DRA throughput claim with its resource manifest.
- Pin a separate MXL main revision for the sink demo's multiview support.
- Allow the sink deployment to burst up to two CPUs on the reference setup.

These changes affect the draft `v1alpha1` format; existing manifests and
consumers may need updates.
