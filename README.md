# 🚀 PRIME - TOEIC Tester Platform

**PRIME** là một nền tảng học tập trực tuyến hiện đại được thiết kế để tối ưu hóa việc ôn luyện và thi thử TOEIC. Dự án kết hợp sức mạnh của công nghệ Web hiện đại và Trí tuệ nhân tạo để mang lại trải nghiệm học tập cá nhân hóa.

---

## 📋 Tính năng chính

* **Mock Test:** Giả lập môi trường thi thực tế với đầy đủ 7 Part (Listening & Reading).
* **AI Explainer:** Sử dụng LLM để giải thích chi tiết các lỗi sai về ngữ pháp và từ vựng ngay sau khi nộp bài.
* **RAG System:** Hệ thống lưu trữ và truy xuất câu hỏi thông minh giúp cá nhân hóa đề thi.
* **Analytics Dashboard:** Thống kê tiến độ, điểm số trung bình và biểu đồ phát triển kỹ năng.
* **Dark/Light Mode:** Giao diện tối ưu cho việc học tập trong thời gian dài.

## 💻 Công nghệ sử dụng

### Frontend
- **Framework:** React / Next.js
- **Language:** TypeScript
- **Styling:** Tailwind CSS

### Backend
- **Framework:** FastAPI (Python)
- **Database:** PostgreSQL / MongoDB
- **AI/ML:** OpenAI API, RAG, LangChain

## 🛠 Cài đặt dự án

### 1. Khởi tạo Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`
pip install -r requirements.txt
uvicorn main:app --reload