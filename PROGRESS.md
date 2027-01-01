# Catalog implementation progress

| Measure | Current progress |
| --- | --- |
| VIP repositories with source implementation in the catalog | 15 of 15 (100%) |
| VIPs represented in the milestone inventory below | 4 of 15 (26.7%) |
| Implemented milestones in this inventory | 15 of 16 (93.8%) |
| Full protocol feature completion | Pending a complete feature inventory across all 15 VIPs |

Each milestone counts once. Implemented rows link to source documentation at a catalog-pinned commit. Open rows link to the applicable specification. The milestone list is being expanded, so its denominator can grow while implementation advances. Gate review and runtime verification are deferred.

## Current milestone inventory

| VIP | Milestone | Implementation | Evidence |
| --- | --- | --- | --- |
| AXI4-Stream | Per-byte TUSER padding, trimming and absent fields | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_AXI4S_VIP/blob/10c07fb979ac43beba30ad29e6f98cf74bf17697/spec/user_width_matching.md) |
| AXI4-Stream | Optional source signals and generated TLAST | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_AXI4S_VIP/blob/10c07fb979ac43beba30ad29e6f98cf74bf17697/spec/optional_sidebands.md) |
| AXI4-Stream | Independent TUSER widths on multicast switch ports | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_AXI4S_VIP/blob/10c07fb979ac43beba30ad29e6f98cf74bf17697/spec/switch_user_widths.md) |
| AXI4-Stream | Metadata-only repacking with and without source TKEEP | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_AXI4S_VIP/blob/10c07fb979ac43beba30ad29e6f98cf74bf17697/spec/metadata_only.md) |
| AXI4-Stream | Continuous_Packets profile with packet-only arbitration | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_AXI4S_VIP/blob/10c07fb979ac43beba30ad29e6f98cf74bf17697/spec/continuous_packets.md) |
| AXI4-Stream | Adapt streams for sinks without position-byte support | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_AXI4S_VIP/blob/10c07fb979ac43beba30ad29e6f98cf74bf17697/spec/position_byte_conversion.md) |
| HyperBus | Page and row boundary pauses on RWDS | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_HYPERBUS_VIP/blob/3048d44d9f058e5cac44f7c71df9878e130c5fce/spec/read_pauses.md) |
| HyperBus | Distributed refresh and CR1 timing selection | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_HYPERBUS_VIP/blob/3048d44d9f058e5cac44f7c71df9878e130c5fce/spec/refresh_windows.md) |
| HyperBus | Active Clock Stop for reads and writes | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_HYPERBUS_VIP/blob/3048d44d9f058e5cac44f7c71df9878e130c5fce/spec/active_clock_stop.md) |
| HyperBus | 128 Mb stacked-device addressing and die-boundary segmentation | Open | [Specification](https://www.infineon.com/assets/row/public/documents/10/49/infineon-s27kl0641-s27ks0641-s70kl1281-s70ks1281-3.0-v-1.8-v-64-mb-8-mb-128-mb-16-mb-hyperram-self-refresh-dram-datasheet-en.pdf#page=18) |
| USB 2.0 | Self-powered hub with unswitched VBUS | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_USB20_VIP/blob/b9b0f55b08948f4a7bb3f44870cf2e2d8f8ee1c4/spec/hub_unswitched_power.md) |
| USB 2.0 | Set Hub Descriptor through EP0 | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_USB20_VIP/blob/b9b0f55b08948f4a7bb3f44870cf2e2d8f8ee1c4/spec/hub_descriptor_update.md) |
| I3C | Exchange timing CCCs in SDR and HDR-BT | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_I3C_VIP/blob/743bd71918efd465d0aea012c5039739e238fec4/spec/exchange_timing_cccs.md) |
| I3C | Async Mode 0 IBI timestamping | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_I3C_VIP/blob/743bd71918efd465d0aea012c5039739e238fec4/spec/mode0_ibi.md) |
| I3C | Multi-Lane preparation before controller handoff | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_I3C_VIP/blob/743bd71918efd465d0aea012c5039739e238fec4/spec/handoff_lanes.md) |
| I3C | SDR MLANE GET connectivity signaling on additional SDA lanes | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_I3C_VIP/blob/743bd71918efd465d0aea012c5039739e238fec4/spec/mlane_sdr_connectivity.md) |

## Published cycle

Added SDR MLANE GET signaling and sampling on additional SDA lanes, including optional connectivity checks ahead of individual and group configuration.
