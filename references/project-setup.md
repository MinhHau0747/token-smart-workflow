# Áp dụng lâu dài cho một dự án

Chỉ tạo tệp khi cần và được phép. Dùng tài liệu tương đương nếu đã có. Đọc quy ước hiện tại trước khi thêm hướng dẫn.

## Đoạn gợi ý cho AGENTS.md

> Dùng $token-smart-workflow cho công việc lập trình. Mặc định Balanced, tự chọn Eco cho việc nhỏ và Full cho phần rủi ro cao. Ưu tiên Context Mode khi có, lọc đầu ra tại nguồn và chỉ đọc module liên quan. Xác minh theo ảnh hưởng thực tế. Không bỏ kiểm thử bắt buộc. Chỉ cập nhật tài liệu khi thông tin thay đổi.

## Tài liệu tối thiểu

- PROJECT_CONTEXT.md gồm mục tiêu, điểm vào, lệnh build, cách chạy, giới hạn, đường dẫn tài liệu module. Không ghi lại toàn bộ hội thoại.
- docs/context/ chỉ tách theo module khi tài liệu chung trở nên dài. Giữ nguyên phần đang dùng và đường dẫn cũ khi tổ chức thêm src/, assets/, tests/, dist/ hoặc archive/.
- TASK_STATE.md tối đa 8 dòng khi chuyển phiên. Ghi mục tiêu, tệp đang sửa, quyết định, kết quả đã kiểm tra, phần chưa làm và bước tiếp. Không chép thông tin đăng nhập.
- .rgignore chỉ thêm mẫu đã đối chiếu như node_modules/, .venv/, dist/ hoặc *.log. Kiểm tra lại bằng rg --files. Không coi bộ lọc tìm kiếm là biện pháp bảo mật.
- CODE_MAP.json ánh xạ module tới đường dẫn, hàm và bài kiểm thử. Ví dụ dưới đây chỉ minh họa. Thay bằng tên thật trong dự án.

~~~json
{
  "cart": {
    "paths": ["src/cart/*", "tests/test_cart.py"],
    "symbols": ["add_item", "checkout"],
    "tests": ["python -m unittest tests.test_cart"]
  },
  "api": {
    "paths": ["src/api/*", "src/cart/contracts.py"],
    "symbols": ["create_order"],
    "tests": ["npm run test:api"]
  }
}
~~~

## Tiện ích tùy chọn

Dùng Python 3.9+ tại thư mục gốc dự án. Thay SKILL bằng đường dẫn đến thư mục skill đã giải nén. Không cần cài thư viện ngoài.

~~~text
python SKILL/scripts/focus.py plan src/cart/contracts.py
python SKILL/scripts/focus.py plan
python SKILL/scripts/focus.py check -- python -m unittest tests.test_cart
~~~

Plan không có đối số lấy các tệp Git đã stage, chưa stage và chưa theo dõi. Không có Git thì truyền đường dẫn tương đối, kể cả tệp bị xóa. Mẫu dùng fnmatch, dấu * khớp cả dấu /. Plan chỉ đề xuất, không chạy lệnh từ bản đồ. Mã thoát 2 khi thiếu ánh xạ hoặc không đủ dữ liệu. Kiểm tra thủ công các phần chưa rõ, đặc biệt khi sửa cấu hình chung.

Check chạy một lệnh đã được xem xét, trả mã thoát và vài dòng cuối khi lỗi. Tránh dùng cho đầu ra chứa bí mật. Khi cần số đo hoặc chi tiết, chạy trực tiếp. Không có Python thì tìm module bằng công cụ sẵn có và chạy bài kiểm thử theo quy ước dự án.

## Ví dụ lựa chọn

- Eco — sửa lỗi chính tả trong tài liệu, kiểm tra đoạn sửa và liên kết.
- Balanced — thêm bộ lọc sản phẩm, kiểm tra truy vấn hợp lệ, danh sách trống và xóa bộ lọc.
- Full — thay quyền quản trị, kiểm tra từ chối truy cập, tài khoản hợp lệ, phiên hết hạn và tích hợp máy chủ.

Không tự động ghi đè tài liệu, đổi model hoặc chỉnh cấu hình dự án chỉ vì skill đã được cài.

## Chia sẻ và cài đặt

Giải nén vào ~/.agents/skills/ để dùng cá nhân hoặc .agents/skills/ ở gốc một dự án. Kiểm tra đường dẫn kết thúc bằng token-smart-workflow/SKILL.md. Mở phiên Codex mới và thử gõ `$token-smart-workflow kiểm tra thay đổi hiện tại và đề xuất các bài test cần chạy`. Context Mode và tiện ích Python đều tùy chọn.
