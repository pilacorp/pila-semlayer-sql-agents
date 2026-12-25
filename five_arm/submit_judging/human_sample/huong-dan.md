# Hướng dẫn chấm 100 câu trả lời

Mục đích: kiểm tra xem người đọc có đồng ý với cách chấm của máy và của hai giám khảo AI hay không.

## Cách làm

1. Hai người chấm **độc lập**. Mỗi người chép `sheet.csv` thành bản riêng (`grader-1.csv`, `grader-2.csv`) rồi điền vào bản đó. Không trao đổi cho tới khi cả hai chấm xong.
2. **Không mở `key.csv`**: tệp này ghi nhánh, mô hình và kết quả chấm trước đó.
3. Mở tệp bằng Excel hoặc Google Sheets (UTF-8). Giữ nguyên cột `id` và thứ tự các dòng.
4. Điền cột `grade` bằng đúng một trong hai chữ: `right` hoặc `wrong`. Không để trống.
5. Chỉ dựa vào nội dung trong dòng. Không tra cứu cơ sở dữ liệu, không hỏi AI, không đoán câu trả lời được tạo ra bằng cách nào.

## Các cột

| Cột | Nội dung |
|---|---|
| `question`, `hint` | câu hỏi và gợi ý của benchmark |
| `reference_sql`, `reference_result` | SQL và kết quả tham chiếu |
| `answer_text` | câu trả lời bằng lời |
| `submitted_values` | các giá trị nộp kèm (danh sách dài chỉ hiện 25 dòng đầu) |
| `grade` | để bạn điền |

## Quy tắc chấm (giống quy tắc của hai giám khảo AI)

Chấm **`right`** khi một người đọc phần lời và các giá trị nộp kèm sẽ có được kết quả tham chiếu:

- Chấm theo kết luận cuối cùng. Phần lời và các giá trị nộp được xét cùng nhau. Nếu phần lời nêu rõ giá trị tham chiếu là câu trả lời thì danh sách giá trị có hình dạng khác không làm câu đó thành sai.
- Không tính lỗi về làm tròn, đơn vị, định dạng số và ngày, chữ hoa chữ thường, thứ tự dòng, hoặc cách gọi khác của cùng một thứ (French / France, CZE / Czech Republic, Yes / true).
- Thông tin thêm không sao, miễn là phần lời tách rõ nó khỏi câu trả lời (ví dụ nêu thêm người đứng thứ hai để so sánh).
- Với câu hỏi "có bao nhiêu", một danh sách đầy đủ mà không nêu con số chỉ đúng khi nó được trình bày rõ là toàn bộ câu trả lời.

Chấm **`wrong`** khi kết luận cuối khác kết quả tham chiếu, thiếu mục hoặc giá trị cần có, đưa thêm mục khác như một phần của câu trả lời, đưa hai câu trả lời khác nhau mà không chọn, hoặc nói rằng không trả lời được.

Luôn chấm theo kết quả tham chiếu, kể cả khi bạn nghĩ nó sai. Trong trường hợp đó, hãy ghi `id` của câu vào một ghi chú riêng.
