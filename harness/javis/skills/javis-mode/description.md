Danh sách 22 file trong ảnh là toàn bộ thư mục `playbooks/` của `poteto-mode`. Mỗi file đóng vai trò là một quy trình thực thi chuẩn hóa (SOP) cho một loại tình huống kỹ thuật cụ thể, được chia thành 5 nhóm chức năng rõ ràng:

### 1. Nhóm Xây dựng & Tái cấu trúc Code

* **`feature.md`:** Quy trình xây dựng tính năng mới từ đầu (định hình kiểu dữ liệu, chia nhỏ bước kiểm chứng, viết test và code).
* **`refactoring.md`:** Quy trình tái cấu trúc code hiện có mà không làm đổi hành vi bên ngoài (xóa phần thừa trước, giữ test xanh liên tục).
* **`prototype.md`:** Quy trình dựng nhanh bản thử nghiệm (proof-of-concept) để kiểm chứng một hướng đi kỹ thuật thay vì ngồi tranh luận hay hỏi lại người dùng.
* **`visual-parity.md`:** Quy trình đối chiếu giao diện UI thực tế (qua ảnh chụp màn hình/trình duyệt) với bản thiết kế hoặc phiên bản cũ (đặc thù frontend).

### 2. Nhóm Điều tra, Sửa lỗi & Hiệu năng

* **`investigation.md`:** Quy trình đọc hiểu codebase, truy tìm nguyên nhân hoặc kiểm tra cấu trúc hệ thống ở chế độ chỉ đọc (không sửa code).
* **`bug-fix.md`:** Quy trình sửa lỗi tận gốc: tái hiện lỗi bằng test đỏ trước, truy ngược về điểm phát sinh lỗi đầu tiên rồi mới vá.
* **`perf-issue.md`:** Quy trình xử lý bài toán hiệu năng: đo đạc baseline trước, tìm đúng nút thắt cổ chai (*Explain the Number*), tối ưu và đo lại để chứng minh.
* **`hillclimb.md`:** Quy trình tối ưu lặp đi lặp lại dựa trên một chỉ số định lượng (ví dụ: giảm độ trễ, tăng độ chính xác eval/rerank qua từng vòng thử nghiệm có kiểm soát).
* **`runtime-forensics.md`:** Quy trình điều tra sự cố xảy ra lúc chạy thực tế (crash, memory leak, deadlock, timeout) dựa trên log, metrics và trạng thái tiến trình.
* **`trace-forensics.md`:** Quy trình phân tích dấu vết thực thi sâu (distributed traces, profiling flamegraphs, stack traces) để tìm điểm nghẽn hoặc sai lệch luồng dữ liệu.

### 3. Nhóm Chạy tự hành & Quản lý Phiên dài hạn

* **`autonomous-run.md`:** Quy trình vận hành tự động trong một phiên làm việc khép kín không cần người dùng can thiệp liên tục.
* **`autopilot-full.md`:** Chế độ lái tự động toàn phần từ lúc nhận yêu cầu, lập kế hoạch, chia việc cho sub-agent, chạy test đến lúc hoàn thiện PR.
* **`autopilot-stack.md`:** Chế độ lái tự động chuyên biệt cho **Stacked PRs** (chia một tính năng lớn thành chuỗi nhiều PR nhỏ xếp chồng lên nhau và tự động rebase/kiểm chứng từng tầng).
* **`multi-phase-plan.md`:** Quy trình chia các dự án hoặc đợt migration lớn thành nhiều pha độc lập, có ranh giới và cổng kiểm chứng rõ ràng sau mỗi pha.
* **`pause-safely.md`:** Quy trình tạm dừng công việc giữa chừng an toàn (lưu trạng thái tiến độ ra file/disk, dọn tiến trình treo) để không mất ngữ cảnh khi hết giờ hoặc đổi việc.
* **`session-pickup.md`:** Quy trình tiếp quản lại công việc từ một phiên trước đó đã tạm dừng (đọc lại trạng thái trên đĩa, kiểm tra `git status`/branch và chạy tiếp từ điểm dừng).

### 4. Nhóm Vòng đời Git, PR & Dọn dẹp

* **`opening-a-pr.md`:** Quy trình mở Pull Request chuẩn hóa (tiêu đề `type(scope): subject`, mô tả tối đa 40 dòng theo 6 mục cố định, trạng thái Ready for review).
* **`babysit.md`:** Quy trình theo dõi PR sau khi mở: canh các job CI chạy và phân loại/xử lý các comment từ bot review tự động (như Bugbot).
* **`shipping.md`:** Quy trình chốt hạ cuối cùng để đưa một nhánh code đã xanh toàn bộ cổng kiểm tra lên trạng thái sẵn sàng merge/ship.
* **`worktree-cleanup.md`:** Quy trình dọn dẹp các thư mục `git worktree` tạm và nhánh phụ sau khi các sub-agent hoàn tất công việc.

### 5. Nhóm Meta & Đánh giá hệ thống

* **`authoring-a-skill.md`:** Quy trình tự viết mới hoặc nâng cấp một `SKILL.md` / playbook khác theo đúng cấu trúc chuẩn của harness.
* **`eval.md`:** Quy trình thiết kế và chạy bài kiểm thử đánh giá chất lượng của chính các skill, prompt hoặc pipeline AI.

---

### Gợi ý chọn lọc cho `harness/javis/skills/javis-mode/playbooks/`

Với workflow dùng `agy`, TDD nghiêm ngặt và phát triển backend Go/Python của bạn, bạn **không cần** bê hết 22 file này (đặc biệt bỏ `visual-parity.md`). Ngoài 6 file cốt lõi đã lên khung (`tdd-feature.md`, `bug-fix.md`, `refactoring.md`, `investigation.md`, `babysit.md`, `shipping.md`), bạn chỉ nên lấy thêm đúng **4 file rất hợp với bài toán của bạn**:

1. **`hillclimb.md`:** Cực kỳ hữu ích khi tinh chỉnh độ trễ và ngưỡng lọc của pipeline RAG/rerank local.
2. **`multi-phase-plan.md`:** Dùng khi làm các đợt migration schema PostgreSQL hoặc tách worker S3/Lark theo từng giai đoạn.
3. **`pause-safely.md` & `session-pickup.md`:** Dùng để lưu/khôi phục trạng thái công việc trên đĩa khi chạy các tác vụ dài qua nhiều phiên terminal.
4. **`worktree-cleanup.md`:** Dùng để dọn dẹp gọn gàng các `git worktree` sau khi chạy `janitor` hoặc sub-agent song song.

Bạn muốn tôi viết tiếp nội dung chuẩn ASD-STE100 cho nhóm playbook nào trong số trên?