# VLSIT_OPEN_VIP_CORE

A Git superproject for reusable SystemVerilog/UVM verification IP. Each published protocol has its own repository and pinned commit.

Repo tổng quản lý các VIP theo giao thức. [Catalog](common_env/catalog.json) giữ mã số ổn định. Tên thư mục dùng `<tag>_vip` theo VNAM-01. Mỗi gitlink trong repo tổng xác định chính xác phiên bản VIP được tích hợp.

**15 VIP đang phát triển** — Mỗi repo con có mã nguồn và tài liệu riêng. APB đã duyệt Gate 2. Các VIP còn lại là bản thử nghiệm ban đầu. Chưa VIP nào hoàn thành qualification hoặc được phát hành. Xem phạm vi và giới hạn trong README từng repo trước khi tích hợp.

## Bắt đầu

```powershell
git clone --recurse-submodules https://github.com/nguyenquanicd/VLSIT_OPEN_VIP_CORE.git
cd VLSIT_OPEN_VIP_CORE
```

Dùng Python 3.10 trở lên và Git. Đặt [VLSIT_ASIC_VIP_DESIGN_AI_FLOW](https://github.com/nguyenquanicd/VLSIT_ASIC_VIP_DESIGN_AI_FLOW/blob/d27f1da35e6d1f98e8bb7e8c56198c0ad0cf99b4/README.md) cùng cấp với repo này hoặc đặt biến `VLSIT_VIP_FLOW` trỏ đến checkout tương ứng. [Design Rule v2.1](https://github.com/nguyenquanicd/VLSIT_ASIC_VIP_DESIGN_AI_FLOW/blob/d27f1da35e6d1f98e8bb7e8c56198c0ad0cf99b4/spec_template/VLSIT_VIP_Design_Rule.md) được ghim tại [`d27f1da35e6d`](https://github.com/nguyenquanicd/VLSIT_ASIC_VIP_DESIGN_AI_FLOW/commit/d27f1da35e6d1f98e8bb7e8c56198c0ad0cf99b4). Runner kiểm tra commit và cây làm việc của flow trước khi khởi tạo run.

```powershell
python -B common_env/run.py checkout
python -B common_env/run.py bootstrap
python -B common_env/run.py list
python -B common_env/run.py check
python -B scripts/test_repository.py
```

Các lệnh Make tương đương là `make checkout bootstrap list check test`. Git không lưu thư mục rỗng. Sau mỗi lần clone, chạy `checkout` trước để lấy đúng các submodule đã ghim, rồi `bootstrap` để tạo lại các thư mục dự kiến. Có thể chạy lại `bootstrap`. Lệnh bỏ qua các submodule và từ chối sửa thư mục đã có file.

## Danh mục phiên bản được ghim

[API và giới hạn từng giao thức](PROTOCOL_SCOPE.md). Các thay đổi mới chưa qua Gate hoặc verification. Gate 2 của APB chỉ áp dụng cho baseline trước phần mở rộng.

| ID | Repo GitHub | Thư mục | Commit | Phạm vi hiện tại |
|---|---|---|---|---|
| 001 | [APB4](https://github.com/nguyenquanicd/VLSIT_APB_VIP) | [`apb_vip/`](apb_vip) | [`c64e084a58`](https://github.com/nguyenquanicd/VLSIT_APB_VIP/tree/c64e084a58d967565d706b36893c112b974e8485) | APB5 variable-width host, parity generation and byte packing |
| 002 | [AXI4](https://github.com/nguyenquanicd/VLSIT_AXI_VIP) | [`axi_vip/`](axi_vip) | [`47127c1395`](https://github.com/nguyenquanicd/VLSIT_AXI_VIP/tree/47127c1395412f608fdae37740cc6eb7e6c74fbe) | Outstanding multi-beat INCR, reservation tracking and separate snoop service |
| 003 | [AHB-Lite](https://github.com/nguyenquanicd/VLSIT_AHBLITE_VIP) | [`ahblite_vip/`](ahblite_vip) | [`e0d2ca3de8`](https://github.com/nguyenquanicd/VLSIT_AHBLITE_VIP/tree/e0d2ca3de84c202932538df64315aa95cbeedef2) | Round-robin grant and data-phase owner tracking |
| 004 | [TileLink-UL](https://github.com/nguyenquanicd/VLSIT_TLUL_VIP) | [`tlul_vip/`](tlul_vip) | [`7e6b97f05c`](https://github.com/nguyenquanicd/VLSIT_TLUL_VIP/tree/7e6b97f05c6a0bb5a9c8f35ad9b23aadb0f2fc30) | Concurrent partial writes and configurable integrity generation |
| 005 | [UART](https://github.com/nguyenquanicd/VLSIT_UART_VIP) | [`uart_vip/`](uart_vip) | [`b91b0758a4`](https://github.com/nguyenquanicd/VLSIT_UART_VIP/tree/b91b0758a441a3be7d8b469709f44d43dde4fd5d) | Concurrent receive and transmit with independent flow control |
| 006 | [I2C](https://github.com/nguyenquanicd/VLSIT_I2C_VIP) | [`i2c_vip/`](i2c_vip) | [`f505b4e287`](https://github.com/nguyenquanicd/VLSIT_I2C_VIP/tree/f505b4e287c3cab17a49eb34be5a8f13468ff410) | SMBus command transport, Host Notify, Alert Response, PEC and RC timing |
| 007 | [SPI / QSPI / OSPI](https://github.com/nguyenquanicd/VLSIT_SPI_VIP) | [`spi_vip/`](spi_vip) | [`96d127ac1a`](https://github.com/nguyenquanicd/VLSIT_SPI_VIP/tree/96d127ac1ae97d3baa848cac0182c925946d1dc6) | Opt-in serial NOR policy and sampled DQS training |
| 008 | [CAN](https://github.com/nguyenquanicd/VLSIT_CAN_VIP) | [`can_vip/`](can_vip) | [`544ac3528f`](https://github.com/nguyenquanicd/VLSIT_CAN_VIP/tree/544ac3528f8b3f0e7f1a9f0fd8e51bc4978df578) | CAN FD reception, bit timing, fault states and bus-off recovery |
| 009 | [I2S](https://github.com/nguyenquanicd/VLSIT_I2S_VIP) | [`i2s_vip/`](i2s_vip) | [`d8c23947de`](https://github.com/nguyenquanicd/VLSIT_I2S_VIP/tree/d8c23947debf53f6f50cf31c936daad748000f4b) | Behavioral fractional audio clock tracker and injected jitter |
| 010 | [GPIO](https://github.com/nguyenquanicd/VLSIT_GPIO_VIP) | [`gpio_vip/`](gpio_vip) | [`c7a22a9b9d`](https://github.com/nguyenquanicd/VLSIT_GPIO_VIP/tree/c7a22a9b9d653a9971e1890c6ad03e9416b7afdb) | Dual-driver real-number pad voltage and contention model |
| 011 | [HyperBus](https://github.com/nguyenquanicd/VLSIT_HYPERBUS_VIP) | [`hyperbus_vip/`](hyperbus_vip) | [`2d188a95d1`](https://github.com/nguyenquanicd/VLSIT_HYPERBUS_VIP/tree/2d188a95d1015e0a0a15708430634b76ec9919fd) | Automated read training and differential path delay model |
| 012 | [USB 2.0](https://github.com/nguyenquanicd/VLSIT_USB20_VIP) | [`usb20_vip/`](usb20_vip) | [`71a904897f`](https://github.com/nguyenquanicd/VLSIT_USB20_VIP/tree/71a904897fa806df2e0470a32357a22884bc1a26) | HS packet timing, chirp detection, device enumeration and periodic endpoint scheduler |
| 013 | [I3C](https://github.com/nguyenquanicd/VLSIT_I3C_VIP) | [`i3c_vip/`](i3c_vip) | [`f89795b1c2`](https://github.com/nguyenquanicd/VLSIT_I3C_VIP/tree/f89795b1c2941cd5113863c695c10907ac1d08ed) | HDR-DDR framing, CRC5, multi-lane transport, hot join and IBI payloads |
| 014 | [JTAG](https://github.com/nguyenquanicd/VLSIT_JTAG_VIP) | [`jtag_vip/`](jtag_vip) | [`629790130d`](https://github.com/nguyenquanicd/VLSIT_JTAG_VIP/tree/629790130da421a25227cea365120ca6d0783f26) | VHDL-backed attribute evaluation and boundary cell pad bank |
| 015 | [AXI4-Stream](https://github.com/nguyenquanicd/VLSIT_AXI4S_VIP) | [`axi4s_vip/`](axi4s_vip) | [`31901c07a1`](https://github.com/nguyenquanicd/VLSIT_AXI4S_VIP/tree/31901c07a1a15aa66cd888d89c82bdb320f2a57e) | Parameterized source and sink with packet reassembly |

Tag dài 2–8 ký tự, bắt đầu bằng chữ thường, chỉ gồm chữ thường và chữ số. Mã catalog độc lập với mã thiết kế RTL. Phiên bản giao thức và phạm vi cuối cùng được xác nhận trong đặc tả đã duyệt.

## Cấu trúc một VIP

Theo VFIL-01, mỗi repo con có cấu trúc dưới đây khi bàn giao. `bootstrap` chỉ tạo thư mục. Flow chính thức tạo file và xử lý các ngoại lệ theo vai trò, profile và đặc tả.

```text
apb_vip/
├── README.md
├── CHANGELOG.md
├── spec/                 apb_vip_spec.md, requirements.csv, vip_config.json, decisions.md
├── hdl/                  Interface, defines, check package, SVA không cần UVM
├── uvm/                  Agent, cfg, item, monitor, coverage và driver theo vai trò
│   └── seq/              Sequence theo capability nếu có vai trò active
├── base/                 Bản thư viện dùng chung đã ghim
├── selftest/
│   └── tests/            Test dương, âm, mutation và test theo chủ đề
├── examples/
│   ├── quickstart/
│   └── passive/
└── sim/                  apb_vip.f, apb_vip_lint.f, quickstart.f, passive.f, selftest.f, run.py
```

Chỉ tạo `ral/`, `env/`, `suite/`, `formal/`, `trace/` hoặc `ipxact/` nếu spec chọn profile tương ứng. Không đặt DUT, build, log, waveform, coverage database hoặc thư mục run trong cây nguồn. `check` kiểm tra catalog và cấu trúc chung của submodule. Việc đánh giá chức năng và duyệt gate thuộc flow.

## Khởi tạo một run APB

Ví dụ PowerShell dưới đây dùng thư mục session bên ngoài hai repo. Thay `$session` bằng đường dẫn session đang dùng.

```powershell
$session = 'C:\AIUsage\sessions\YYYY-MM-DD_codex-ten-cong-viec'
$root = Join-Path $session 'data\vip-runs'
python -B common_env/run.py init apb --root $root
$run = (Get-Content -LiteralPath "$root\.vip_current" -Raw).Trim()
python -B common_env/run.py next --run $run
```

`init` tạo run đánh số, hồ sơ R0/R1 trống và trạng thái chờ phê duyệt. Dùng [skill điều phối](https://github.com/nguyenquanicd/VLSIT_ASIC_VIP_DESIGN_AI_FLOW/blob/d27f1da35e6d1f98e8bb7e8c56198c0ad0cf99b4/.agents/skills/vlsit-vip-flow/SKILL.md) để tiếp tục. Tham khảo [hợp đồng bằng chứng](https://github.com/nguyenquanicd/VLSIT_ASIC_VIP_DESIGN_AI_FLOW/blob/d27f1da35e6d1f98e8bb7e8c56198c0ad0cf99b4/shared/references/artifact_contract.md) và [spec template](https://github.com/nguyenquanicd/VLSIT_ASIC_VIP_DESIGN_AI_FLOW/blob/d27f1da35e6d1f98e8bb7e8c56198c0ad0cf99b4/spec_template/VLSIT_ASIC_VIP_Specification_Template.md).

| Mốc | Công việc | Điều kiện chuyển bước |
|---|---|---|
| R0, R1 | So sánh VIP theo chuẩn. Chọn RTL độc lập có sẵn, ghi nguồn, license, commit và regression gốc. | Gate 0 duyệt hai hồ sơ research. |
| S0–S1 | Xác định phạm vi, trích requirement từ chuẩn và errata, review độc lập. | Gate 1 khóa spec, VIP-0. |
| S2–S4 | Lập plan, thiết kế kiến trúc, sau đó mới sinh VIP. | Gate 2 duyệt trước S4. Kiểm tra VIP-1 sau S4. |
| S5 | Thu thập ba nhóm bằng chứng riêng biệt. | Gate 3 duyệt qualification, VIP-2. |
| S6–S7 | Đóng gói, thử hướng dẫn sử dụng, công bố giới hạn và phiên bản. | Gate 4 duyệt release, VIP-3. |

**DUT chỉ dùng để kiểm chứng.** R1 lựa chọn nguồn dành cho S5. S0–S4 chỉ nhận trạng thái duyệt R1. Mọi hành vi, timing, checker và kết quả kỳ vọng của VIP phải có căn cứ từ chuẩn. Giữ harness đấu nối ở môi trường kiểm chứng ngoài VIP.

1. **Theo chuẩn** — chạy vector và kiểm tra biên cho từng variant với kết quả kỳ vọng được review độc lập.
2. **Self-test** — chạy positive, negative, mutation, reset, passive, isolation và coverage. Counterpart tự viết chỉ dùng trong self-test. Loopback dùng cho quickstart.
3. **RTL độc lập** — chạy regression gốc trước khi ghép VIP đã khóa với DUT. Mỗi vai trò cần có bằng chứng trên RTL độc lập. Cấm dùng RTL do AI tự dựng, model, stub hoặc loopback thay thế DUT đối chứng.

Thiếu bằng chứng ghi `NOT_RUN`. Dùng `vip proof-init`, `vip proof-run` và `vip check S5` của flow. Người duyệt kiểm tra tính độc lập, danh sách file thực sự biên dịch, hierarchy, simulator và log gốc.

## Thêm VIP mới vào repo tổng

1. Kiểm tra tag trong catalog. Dùng checkout sạch của repo tổng, chưa chạy `bootstrap` cho đường dẫn sắp thêm. Thư mục gốc repo con phải trực tiếp chứa `hdl/`, `uvm/` và các mục còn lại.
2. Dùng `git submodule add <URL> <tag>_vip`, rồi `git -C <tag>_vip checkout --detach <SHA>`. Dùng SHA đã review và giữ giấy phép của nguồn.
3. Stage `.gitmodules` và gitlink. Chạy `python -B common_env/run.py check`, xem lại `git diff --cached --submodule` và liên kết đến hồ sơ release trước khi commit. Không cập nhật theo đầu nhánh khi chạy regression.
4. Dùng `python -B common_env/run.py sim --out <thu-muc-ngoai-repo> <tag> -- <tham-so>` để gọi `sim/run.py` của submodule tại thư mục chạy riêng. Kiểm tra đường dẫn output cụ thể của simulator.

## Giấy phép

Repo tổng sử dụng [Apache License 2.0](LICENSE), cùng giấy phép với [VLSIT_OPEN_IP_CORE](https://github.com/nguyenquanicd/VLSIT_OPEN_IP_CORE). Từng VIP và công cụ quản lý riêng giữ giấy phép và thông báo bản quyền của repo nguồn.
