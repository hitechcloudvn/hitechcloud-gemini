<p align="center"><img src="images/banner-vi.png" alt="HiTechCloud cho Gemini và Antigravity"></p>

# Showcase: HiTechCloud cho Gemini và Antigravity

[English](SHOWCASE.md) · **Tiếng Việt** · [Về README](../../README.vi.md)

Một tiện ích cho các agent dòng lệnh của Google, nối với tài khoản HiTechCloud.

Tải về: [PowerPoint](hitechcloud-gemini-vi.pptx) · [PDF](hitechcloud-gemini-vi.pdf)

## Hai công cụ, một nguồn cài

| Trước đây | Với dự án này |
| --- | --- |
| Giữ hai bộ cấu hình cho Gemini CLI và Antigravity | Một repo cài được cho cả hai |
| Gõ câu dài để tra tên miền hay hoá đơn | Năm lệnh gạch chéo cho các việc tra cứu thường gặp |
| Máy chủ được trust sẽ chạy công cụ mà không hỏi | Quy tắc luôn đòi bạn duyệt trước mỗi thay đổi |

## Có gì trong terminal

<img src="images/features-vi.png" alt="Máy chủ MCP; Lệnh gạch chéo; Tệp ngữ cảnh; 52 skill">

## Từ cài đặt đến câu trả lời

<img src="images/flow-vi.png" alt="Cài đặt → Xác thực → Chọn quyền → Chạy lệnh">

## Trong repo có gì

| Thành phần | Nhiệm vụ |
| --- | --- |
| gemini-extension.json, GEMINI.md | Extension Gemini CLI và ngữ cảnh |
| .antigravity-plugin/, mcp_config.json | Plugin Antigravity và máy chủ đi kèm |
| commands/ | Lệnh gạch chéo, Antigravity đổi thành skill |
| rules/, skills/ | Quy tắc an toàn và 52 skill dùng chung cho hai định dạng |

## Cài vào công cụ bạn dùng

1. Chạy lệnh cài của agy hoặc gemini
2. Đăng nhập từ /mcp và chọn quyền đọc
3. Thử /hitechcloud:services
4. Cần cố định phiên bản thì thêm --ref v0.4.2

```bash
# Antigravity CLI
agy plugin install \
  https://github.com/hitechcloudvn/hitechcloud-gemini
agy plugin list

# Gemini CLI
gemini extensions install \
  https://github.com/hitechcloudvn/hitechcloud-gemini

#   then inside gemini:  /mcp auth hitechcloud
```

## Điều cần biết

- **Đừng bật trust.** Để tắt trust thì Gemini CLI hỏi trước mỗi lần gọi công cụ
- **Antigravity lưu header nguyên văn.** Dùng token cá nhân thì giữ mcp_config.json riêng tư (chmod 600)
- **OAuth cần trình duyệt.** Trên máy chủ và CI, hãy dùng token cá nhân

## Xem trước bài giới thiệu

[<img src="images/deck-vi.png" alt="Xem trước bài giới thiệu">](hitechcloud-gemini-vi.pdf)
