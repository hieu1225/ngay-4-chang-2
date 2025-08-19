# import những thư viện cần thiết
import google.generativeai as genai
from googlesearch import search

# chức năng 1 là tìm kiếm google
def google_search():
    try:
        query = input("nhập nội dung mà bạn muốn tìm kiếm trên google: ")
        print(f"\n--- đang tìm kiếm '{query}'...")
        search_result = search(query, num_results=10)
        print("--- Top 10 kết quả tìm kiếm: ---")
        for i, result in enumerate(search_result, 1):
            print(f"{i}. {result}")
    except Exception as e:
       print(f"đã có lỗi xảy ra khi tìm kiếm: {e}")

# chức năng 2 là trò chuyện với bé ai cute
def chat_with_ai_cute():
    try:
        api_key = input("hãy trao chìa khóa dẫn tới trái tim em: ")
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemini-1.5-flash-latest")
        print("\n--- hãy trò chuyện với em đem nay nhé hihi ---")
        print("gõ 'exit' để thoát ra khỏi trái tim em")
        while True:
            user_prompt = input("chủ nhân: ")
            if user_prompt.lower() in ['exit']:
                print("hầu gái AI: cảm ơn chủ nhân đã đén với em đêm nay. đêm qua chủ nhân tịt dời lắm. hẹn gặp gặp lại sớm nhất")
                break
            response = model.generate_content(user_prompt)
            print(f"hầu gái AI cute: {response.text}")
            print("--------------------------------********--------------------------------")
    except Exception as e:
       print(f"\nđã có lỗi xảy ra rồi, hmmm. chủ nhân hãy xem lại mạng! hoặc con đường dẫn tới trái tim em bị sai")
       print(f"chi tiết lỗi nằm ở google của chủ nhân á: {e}")  

# chức năng 3 là tìm film hot trên google bằng link
def search_hotfilm():
    try:
        query = "top 10 phim hot nhất hiện nay"
        print(f"\n--- đang tìm kiếm '{query}'...")
        search_film = search(query,num_results= 5, lang="vi")
        print("--- Top 10 phim hot nhất hiện nay: ---")
        for i, result in enumerate(search_film, 1):
            print(f"{i}. {result}")
    except Exception as e:
       print(f"đã có lỗi xảy ra khi tìm kiếm: {e}")   


# chương trình chính
def main():
    while True:
        print("\n============= MENU =============")
        print("1. Tìm kiếm Google")
        print("2. Trò chuyện với bé AI dễ thương")
        print("3. Tìm các phim hot nhất")
        print("4. Thoát chương trình")
        print("==========================")

        choice = input("mời nhập một chức năng từ 1-4: ")
        if choice == "1":
            google_search()
        elif choice == "2":
            chat_with_ai_cute()
        elif choice == "3":
            search_hotfilm()
        elif choice == "4":
            print("hẹn gặp lại khách iu!")
            break
        else:
            print("lựa chọn không hợp lệ! vui lòng chỉ chọn số từ 1-4")

# thực thi lệnh
if __name__ == "__main__":
    main()