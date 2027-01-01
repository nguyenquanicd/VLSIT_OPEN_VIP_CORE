# Catalog implementation progress

| Measure | Current progress |
| --- | --- |
| VIP repositories with source implementation in the catalog | 15 of 15 (100%) |
| VIPs represented in the milestone inventory below | 15 of 15 (100%) |
| Implemented milestones in this inventory | 58 of 59 (98.3%) |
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
| HyperBus | Page and row boundary pauses on RWDS | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_HYPERBUS_VIP/blob/7efe56b38830cf8bf6a90984487cd5efcece7df0/spec/read_pauses.md) |
| HyperBus | Distributed refresh and CR1 timing selection | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_HYPERBUS_VIP/blob/7efe56b38830cf8bf6a90984487cd5efcece7df0/spec/refresh_windows.md) |
| HyperBus | Active Clock Stop for reads and writes | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_HYPERBUS_VIP/blob/7efe56b38830cf8bf6a90984487cd5efcece7df0/spec/active_clock_stop.md) |
| HyperBus | 128 Mb stacked-device addressing and die-boundary segmentation | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_HYPERBUS_VIP/blob/7efe56b38830cf8bf6a90984487cd5efcece7df0/spec/hyperram128.md) |
| USB 2.0 | Self-powered hub with unswitched VBUS | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_USB20_VIP/blob/88502c0d62d3cfa92ae11b5aa83140b2e09035c6/spec/hub_unswitched_power.md) |
| USB 2.0 | Set Hub Descriptor through EP0 | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_USB20_VIP/blob/88502c0d62d3cfa92ae11b5aa83140b2e09035c6/spec/hub_descriptor_update.md) |
| I3C | Exchange timing CCCs in SDR and HDR-BT | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_I3C_VIP/blob/743bd71918efd465d0aea012c5039739e238fec4/spec/exchange_timing_cccs.md) |
| I3C | Async Mode 0 IBI timestamping | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_I3C_VIP/blob/743bd71918efd465d0aea012c5039739e238fec4/spec/mode0_ibi.md) |
| I3C | Multi-Lane preparation before controller handoff | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_I3C_VIP/blob/743bd71918efd465d0aea012c5039739e238fec4/spec/handoff_lanes.md) |
| I3C | SDR MLANE GET connectivity signaling on additional SDA lanes | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_I3C_VIP/blob/743bd71918efd465d0aea012c5039739e238fec4/spec/mlane_sdr_connectivity.md) |
| JTAG | BSDL cell layout, distinct SAMPLE/PRELOAD, and shared controls in controller and responder | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_JTAG_VIP/blob/2993c327194cc8d4a6ad279d9709e4a755498441/spec/bsdl_tap_map.md) |
| JTAG | INTEST core input stimulus, output capture and controlled single stepping | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_JTAG_VIP/blob/2993c327194cc8d4a6ad279d9709e4a755498441/spec/internal_test.md) |
| JTAG | RUNBIST instruction, Run-Test/Idle execution and result scan | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_JTAG_VIP/blob/2993c327194cc8d4a6ad279d9709e4a755498441/spec/internal_test.md) |
| CAN | CAN FD transmitter delay compensation with automatic measurement and manual delay | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_CAN_VIP/blob/504312eb4ff055b52534cfbc3017003d99e1bccf/spec/transmitter_delay_compensation.md) |
| CAN | Overload frame generation, reactive overload, and delimiter recovery | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_CAN_VIP/blob/504312eb4ff055b52534cfbc3017003d99e1bccf/spec/overload_restricted.md) |
| CAN | Restricted operation with valid-frame ACK and suppressed frame/error/overload transmission | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_CAN_VIP/blob/504312eb4ff055b52534cfbc3017003d99e1bccf/spec/overload_restricted.md) |
| I2C | General Call software reset, address programming, and hardware controller payloads | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_I2C_VIP/blob/4eb1e7c4680951ae881eb16600c20cb07e9f7444/spec/reserved_address_services.md) |
| I2C | Device ID selection and repeated-START read across controller, responder, and monitor | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_I2C_VIP/blob/4eb1e7c4680951ae881eb16600c20cb07e9f7444/spec/reserved_address_services.md) |
| I2C | Optional START byte preamble with released ninth bit and repeated START | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_I2C_VIP/blob/4eb1e7c4680951ae881eb16600c20cb07e9f7444/spec/start_byte.md) |
| I2C | Ultra Fast-mode push-pull controller, write-only target, and passive decoder | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_I2C_VIP/blob/4eb1e7c4680951ae881eb16600c20cb07e9f7444/spec/ultra_fast_mode.md) |
| SPI | Standard SPI NOR Quad I/O continuous reads and burst wrap | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_SPI_VIP/blob/0a629614296ffdcc631478f47e799f12bc2f3858/spec/quad_io_continuous.md) |
| SPI | QPI instruction transport, entry and exit, read parameters and wrapped reads | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_SPI_VIP/blob/0a629614296ffdcc631478f47e799f12bc2f3858/spec/qpi_dual_io.md) |
| SPI | Dual I/O continuous read with opcode omission and mode exit | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_SPI_VIP/blob/0a629614296ffdcc631478f47e799f12bc2f3858/spec/qpi_dual_io.md) |
| AXI | AXI4-Lite manager, subordinate and passive roles with optional ordered ID reflection | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_AXI_VIP/blob/1a7cb1b3114649ce9f3be4aed9f08dea0975711a/spec/axi4_lite.md) |
| AXI | Full AXI burst-to-Lite conversion with address progression, width conversion and response aggregation | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_AXI_VIP/blob/1a7cb1b3114649ce9f3be4aed9f08dea0975711a/spec/axi_to_lite.md) |
| AHB-Lite | Shared same-clock bus with pin-only round-robin arbitration and routed data phases | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_AHBLITE_VIP/blob/16f7a487833d7d360f6f5774d9c73eb054cd5640/spec/shared_bus.md) |
| APB | APB5 physical address space routing with per-target masks and local rejection | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_APB_VIP/blob/0c3cc8321097f1f616fab98c9c6ba0b71cab8480/spec/pas_routing.md) |
| GPIO | Per-pad electrical calibration with mixed supplies, independent pull resistances and optional input hysteresis | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_GPIO_VIP/blob/411c139e39220a98ecdcb246c17cfb7880ed11a5/spec/pad_calibration.md) |
| I2S | Explicit return windows with arbitrary offsets, responder playback and passive gap diagnostics | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_I2S_VIP/blob/8362cbdf92aa4739ee7d517b1dc3f122eddb887d/spec/return_windows.md) |
| TL-UL | Multi-host socket with source ID namespaces, round-robin arbitration and out-of-order reply routing | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_TLUL_VIP/blob/806fc77d24862f1832460dc49074568618678530/spec/host_socket.md) |
| UART | Bounded multi-edge baud training with parity and stop pattern checks and retry | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_UART_VIP/blob/058c0a3af51721ff4bb1d21fed708ce9bb5565ed/spec/edge_training.md) |
| TL-UL | One-to-many address routing with independent target replies and local decode-error completion | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_TLUL_VIP/blob/806fc77d24862f1832460dc49074568618678530/spec/device_socket.md) |
| I2C | Explicit bounded bus clear with pulse count, STOP and distinct SDA/SCL diagnostics | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_I2C_VIP/blob/4eb1e7c4680951ae881eb16600c20cb07e9f7444/spec/bounded_bus_clear.md) |
| I2C/SMBus | Clock-low timeout detection and automatic SMBus target interface recovery | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_I2C_VIP/blob/4eb1e7c4680951ae881eb16600c20cb07e9f7444/spec/smbus_clock_timeout.md) |
| AHB-Lite | Multi-layer routing with concurrent access to independent targets and per-target arbitration | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_AHBLITE_VIP/blob/16f7a487833d7d360f6f5774d9c73eb054cd5640/spec/multi_layer.md) |
| TL-UL | Independent-clock A and D transport between a requester, socket or target | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_TLUL_VIP/blob/806fc77d24862f1832460dc49074568618678530/spec/async_link.md) |
| JTAG | BSDL KEEPER disable result in mapped TAP and generated resolved pad models | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_JTAG_VIP/blob/2993c327194cc8d4a6ad279d9709e4a755498441/spec/bsdl_keeper.md) |
| JTAG | BSDL COMPLIANCE_PATTERNS decoding and pin-qualified TAP participation | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_JTAG_VIP/blob/2993c327194cc8d4a6ad279d9709e4a755498441/spec/compliance_patterns.md) |
| USB 2.0 | SYNCH_FRAME for isochronous endpoints across FS/HS, with passive observation | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_USB20_VIP/blob/88502c0d62d3cfa92ae11b5aa83140b2e09035c6/spec/synch_frame.md) |
| SPI | Dedicated four-byte address read, program and erase commands with passive decoding | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_SPI_VIP/blob/0a629614296ffdcc631478f47e799f12bc2f3858/spec/dedicated_4byte.md) |
| SPI | SFDP 4BAIT capability discovery and four-byte erase opcode selection by sector map | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_SPI_VIP/blob/0a629614296ffdcc631478f47e799f12bc2f3858/spec/sfdp_4bait.md) |
| SPI | SFDP-driven dedicated four-byte Dual I/O and Quad I/O reads using BFPT mode and dummy timing | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_SPI_VIP/blob/0a629614296ffdcc631478f47e799f12bc2f3858/spec/sfdp_io_reads.md) |
| CAN | Bosch non-ISO CAN FD framing for transmission, reception and passive decode | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_CAN_VIP/blob/504312eb4ff055b52534cfbc3017003d99e1bccf/spec/non_iso_fd.md) |
| CAN | Persistent Bus Monitoring Mode with recessive-only output across active node services | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_CAN_VIP/blob/504312eb4ff055b52534cfbc3017003d99e1bccf/spec/bus_monitoring.md) |
| AXI4 | Configurable aligned exclusive monitor granules and strobed interference | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_AXI_VIP/blob/1a7cb1b3114649ce9f3be4aed9f08dea0975711a/spec/exclusive_granule.md) |
| AXI4 | Per-region exclusive monitor availability and OKAY fallback | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_AXI_VIP/blob/1a7cb1b3114649ce9f3be4aed9f08dea0975711a/spec/mixed_regions.md#exclusive-monitor-support) |
| I2C / SMBus | Cumulative target-driven stretch budget across START, repeated START and STOP | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_I2C_VIP/blob/4eb1e7c4680951ae881eb16600c20cb07e9f7444/spec/smbus_stretch_limit.md) |
| I2C / SMBus | Controller clock extension budget per byte | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_I2C_VIP/blob/4eb1e7c4680951ae881eb16600c20cb07e9f7444/spec/smbus_controller_stretch.md) |
| I2C / SMBus | Controller detection of a continuous SCL low interval and STOP recovery | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_I2C_VIP/blob/4eb1e7c4680951ae881eb16600c20cb07e9f7444/spec/smbus_controller_clock_timeout.md) |
| UART | RS-485 driver-enable lead, guard and responder turnaround | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_UART_VIP/blob/058c0a3af51721ff4bb1d21fed708ce9bb5565ed/spec/rs485_direction.md) |
| UART | RS-485 driver enable across automatic and legacy controller transmit paths | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_UART_VIP/blob/058c0a3af51721ff4bb1d21fed708ce9bb5565ed/spec/rs485_direction.md) |
| USB 2.0 | FS and HS responder profiles with Device Qualifier and Other-Speed Configuration descriptors | Implemented | [Pinned source documentation](https://github.com/nguyenquanicd/VLSIT_USB20_VIP/blob/88502c0d62d3cfa92ae11b5aa83140b2e09035c6/spec/dual_speed_descriptors.md) |
| USB 2.0 | Structured host discovery of Device Qualifier and Other-Speed Configurations | Open | [USB 2.0 Specification, Chapter 9](https://www.usb.org/document-library/usb-20-specification) |

## Published cycle

Added USB responder descriptor banks for full speed and high speed, with derived Device Qualifier and Other-Speed Configuration replies.
