import streamlit as st
import datetime
import random
import hashlib
import base64
import re
import unicodedata
from pathlib import Path

# --- CẤU HÌNH TRANG ---
st.set_page_config(
    page_title="LQM-dle | Đoán Tướng Liên Quân Mobile",
    page_icon="⚔️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- CSS PHONG CÁCH LOLDLE ---
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@700;900&family=Plus+Jakarta+Sans:wght@500;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', sans-serif;
    background-color: #070B14;
    color: #F8FAFC;
}

.stApp {
    background: radial-gradient(circle at 50% 0%, #162238 0%, #070B14 68%);
}

header[data-testid="stHeader"] {
    background: transparent;
}

.lqm-logo {
    font-family: 'Cinzel', serif;
    font-size: 3.1rem;
    font-weight: 900;
    text-align: center;
    background: linear-gradient(180deg, #FEF08A 0%, #F59E0B 50%, #B45309 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    letter-spacing: 2px;
    margin-bottom: 2px;
}
.lqm-subtitle {
    text-align: center;
    color: #94A3B8;
    font-size: 15px;
    font-weight: 600;
    margin-bottom: 20px;
}

/* Thẻ chọn chế độ chơi */
.mode-card {
    background: linear-gradient(145deg, #101A2E 0%, #0B1220 100%);
    border: 1.5px solid #14B8A6;
    border-radius: 16px;
    padding: 15px 20px;
    margin-bottom: 8px;
    display: flex;
    align-items: center;
    gap: 16px;
    box-shadow: 0 6px 20px rgba(0, 0, 0, 0.45);
}
.mode-icon {
    width: 48px;
    height: 48px;
    border-radius: 50%;
    background: radial-gradient(circle, #1E293B 0%, #0F172A 100%);
    border: 2px solid #F59E0B;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 22px;
    flex-shrink: 0;
}
.mode-title { font-size: 18px; font-weight: 800; color: #F8FAFC; margin: 0; }
.mode-desc { font-size: 13px; color: #94A3B8; margin: 2px 0 0 0; }

.stButton > button {
    border-radius: 12px !important;
    font-weight: 800 !important;
    border: 1px solid rgba(245, 158, 11, 0.45) !important;
    transition: all 0.18s ease !important;
}
.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 18px rgba(245, 158, 11, 0.3);
}
.stButton > button[kind="primary"] {
    background: linear-gradient(90deg, #F59E0B 0%, #D97706 100%) !important;
    color: #070B14 !important;
    border: none !important;
}

/* Bảng đối chiếu thuộc tính Classic có ảnh tướng */
.guess-grid-header, .guess-grid-row {
    display: grid;
    grid-template-columns: 1.35fr 0.8fr 1.15fr 1.15fr 1.25fr 1fr 1.1fr 0.9fr;
    gap: 8px;
    margin-bottom: 8px;
    text-align: center;
}
.grid-head-cell {
    font-size: 12px;
    font-weight: 800;
    color: #FBBF24;
    padding: 8px 4px;
    border-bottom: 2px solid rgba(245, 158, 11, 0.4);
    text-transform: uppercase;
}
.tile {
    padding: 8px 6px;
    border-radius: 12px;
    font-size: 13px;
    font-weight: 800;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    min-height: 76px;
    line-height: 1.25;
    box-shadow: 0 4px 10px rgba(0,0,0,0.35);
    border: 1px solid rgba(255,255,255,0.12);
}
.tile-champ { background: #131C31; color: #F8FAFC; border-color: #F59E0B; }
.tile-exact { background: linear-gradient(145deg, #059669, #047857); color: #ECFDF5; border-color: #34D399; }
.tile-partial { background: linear-gradient(145deg, #D97706, #B45309); color: #FFFBEB; border-color: #FBBF24; }
.tile-wrong { background: linear-gradient(145deg, #991B1B, #7F1D1D); color: #FEF2F2; border-color: #F87171; }

.hero-thumb {
    width: 46px;
    height: 46px;
    border-radius: 10px;
    object-fit: cover;
    border: 1.5px solid #F59E0B;
    margin-bottom: 4px;
}
.hero-badge-fallback {
    width: 46px;
    height: 46px;
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 18px;
    font-weight: 900;
    color: #FFF;
    border: 1.5px solid #F59E0B;
    margin-bottom: 4px;
}

/* Hộp gợi ý Quote / Ability / Emoji / Splash */
.clue-box {
    background: linear-gradient(145deg, #11192C 0%, #0B1120 100%);
    border: 2px solid #14B8A6;
    border-radius: 20px;
    padding: 24px 22px;
    text-align: center;
    margin: 14px 0 20px 0;
    box-shadow: 0 10px 30px rgba(20, 184, 166, 0.16);
}
.skill-icon-box {
    width: 104px;
    height: 104px;
    margin: 10px auto 14px auto;
    border-radius: 18px;
    border: 3px solid #F59E0B;
    overflow: hidden;
    box-shadow: 0 0 24px rgba(245, 158, 11, 0.35);
    background: #1E293B;
    display: flex;
    align-items: center;
    justify-content: center;
}
.splash-crop-box {
    width: 280px;
    height: 200px;
    margin: 12px auto;
    border-radius: 16px;
    border: 2.5px solid #F59E0B;
    overflow: hidden;
    position: relative;
    background: #0F172A;
    box-shadow: 0 8px 25px rgba(0,0,0,0.5);
}
.emoji-display { font-size: 52px; letter-spacing: 12px; margin: 10px 0; }
.quote-display { font-size: 21px; font-weight: 800; font-style: italic; color: #FDE68A; margin: 10px 0; }

.win-card {
    background: linear-gradient(135deg, #064E3B 0%, #0F172A 100%);
    border: 2px solid #F59E0B;
    border-radius: 20px;
    padding: 22px;
    text-align: center;
    margin: 16px 0;
    box-shadow: 0 0 30px rgba(245, 158, 11, 0.25);
}
.wrong-chip {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: rgba(153, 27, 27, 0.45);
    border: 1px solid #F87171;
    color: #FECACA;
    padding: 6px 14px;
    border-radius: 999px;
    margin: 4px;
    font-size: 13px;
    font-weight: 700;
}
</style>
""", unsafe_allow_html=True)

# --- HÀM SLUG & ĐỌC ẢNH TỪ ASSETS ---
def to_slug(name: str) -> str:
    name = name.replace("Đ", "D").replace("đ", "d")
    nfkd = unicodedata.normalize("NFKD", name)
    ascii_str = "".join(c for c in nfkd if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", "_", ascii_str.lower()).strip("_")

def get_image_data_uri(subfolder: str, filename_stem: str) -> str:
    folder = Path(__file__).parent / "assets" / subfolder
    for ext in [".png", ".PNG", ".jpg", ".jpeg", ".webp"]:
        p = folder / f"{filename_stem}{ext}"
        if p.exists():
            mime = "image/jpeg" if ext.lower() in [".jpg", ".jpeg"] else "image/png"
            b64 = base64.b64encode(p.read_bytes()).decode()
            return f"data:{mime};base64,{b64}"
    return ""

ROLE_COLORS = {
    "Sát Thủ": "#7C3AED",
    "Xạ Thủ": "#D97706",
    "Pháp Sư": "#2563EB",
    "Đấu Sĩ": "#DC2626",
    "Đỡ Đòn": "#059669",
    "Trợ Thủ": "#0D9488",
}

def render_hero_avatar_html(champ: dict, size: int = 46) -> str:
    slug = to_slug(champ["name"])
    uri = get_image_data_uri("heroes", slug)
    if uri:
        return f'<img src="{uri}" style="width:{size}px; height:{size}px; border-radius:10px; object-fit:cover; border:1.5px solid #F59E0B;" alt="{champ["name"]}"/>'
    bg = ROLE_COLORS.get(champ["roles"][0], "#334155")
    initials = "".join([w[0] for w in champ["name"].split()[:2]]).upper()
    return f'<div style="width:{size}px; height:{size}px; border-radius:10px; background:{bg}; display:inline-flex; align-items:center; justify-content:center; font-weight:900; font-size:{int(size*0.38)}px; color:#FFF; border:1.5px solid #F59E0B;">{initials}</div>'

# --- DỮ LIỆU 40 TƯỚNG LIÊN QUÂN MOBILE ---
CHAMPIONS = [
    {"name": "Valhein", "gender": "Nam", "roles": ["Xạ Thủ"], "lanes": ["Đường Rồng"], "region": "Tháp Quang Minh", "resource": "Năng Lượng", "range": ["Đánh Xa"], "year": 2016,
     "quote": "Đã đến lúc săn quỷ rồi! Đừng hòng chạy thoát khỏi mũi tên bạc của ta.",
     "skill_name": "Chuyến Săn Mạo Hiểm & Ám Khí", "skill_desc": "Đòn đánh thường thứ 3 bắn ra phi tiêu ngẫu nhiên đỏ, vàng (choáng) hoặc xanh (hồi năng lượng) kèm tăng tốc chạy.",
     "emojis": ["🔫", "🎩", "🦇", "⚡"]},
    {"name": "Triệu Vân", "gender": "Nam", "roles": ["Đấu Sĩ"], "lanes": ["Đi Rừng", "Đường Tà Thần"], "region": "Lâu Đài Khởi Nguyên", "resource": "Năng Lượng", "range": ["Cận Chiến"], "year": 2016,
     "quote": "Trường Sơn Triệu Tử Long có mặt! Kẻ nào dám cản bước ta?",
     "skill_name": "Long Huyết & Long Kích", "skill_desc": "Xóa bỏ mọi hiệu ứng làm chậm trên bản thân, tăng tốc chạy mạnh và cường hóa đòn đánh kế tiếp; chiêu cuối gây sát thương chuẩn.",
     "emojis": ["🐉", "🔱", "🐎", "🛡️"]},
    {"name": "Violet", "gender": "Nữ", "roles": ["Xạ Thủ"], "lanes": ["Đường Rồng", "Đi Rừng"], "region": "Lâu Đài Khởi Nguyên", "resource": "Năng Lượng", "range": ["Đánh Xa"], "year": 2016,
     "quote": "Khẩu pháo của ta đã sẵn sàng khai hỏa! Bùm!",
     "skill_name": "Đạn Xuyên Thấu", "skill_desc": "Nhào lộn theo hướng chỉ định, cường hóa đòn đánh kế tiếp thành phát bắn tầm xa xuyên thẳng mục tiêu.",
     "emojis": ["🔫", "💥", "🤸‍♀️", "🎀"]},
    {"name": "Nakroth", "gender": "Nam", "roles": ["Sát Thủ"], "lanes": ["Đi Rừng"], "region": "Vực Hỗn Mang", "resource": "Năng Lượng", "range": ["Cận Chiến"], "year": 2016,
     "quote": "Công lý chỉ thuộc về kẻ mạnh! Ta là phán quan của địa ngục.",
     "skill_name": "Bồi Thẩm Đoàn & Nguồn Cơn Rắc Rối", "skill_desc": "Lướt đi 2 lần liên tiếp (lần đầu hất tung kẻ địch) và giật lùi tạo đòn quét cực rộng, độ cơ động bậc nhất Bình Nguyên.",
     "emojis": ["⚔️", "😈", "💨", "⚖️"]},
    {"name": "Butterfly", "gender": "Nữ", "roles": ["Sát Thủ"], "lanes": ["Đi Rừng"], "region": "Liên Bang Tự Do", "resource": "Không Năng Lượng", "range": ["Cận Chiến"], "year": 2016,
     "quote": "Mỗi nhát kiếm đều là một bản án tử hình!",
     "skill_name": "Ám Sát & Đâm Kiếm", "skill_desc": "Hạ gục hoặc phụ hạ giúp làm mới toàn bộ thời gian hồi chiêu; chiêu cuối lao thẳng vào mục tiêu thấp máu nhất.",
     "emojis": ["🦋", "🗡️", "👱‍♀️", "💀"]},
    {"name": "Krixi", "gender": "Nữ", "roles": ["Pháp Sư"], "lanes": ["Đường Giữa"], "region": "Khu Rừng Chạng Vạng", "resource": "Năng Lượng", "range": ["Đánh Xa"], "year": 2016,
     "quote": "Thiên nhiên sẽ trừng phạt những kẻ dám xâm phạm khu rừng này!",
     "skill_name": "Bướm Ảo & Mưa Sao Băng", "skill_desc": "Tung ra một chú bướm bay đi rồi bay ngược lại gây sát thương phép 2 lần, kèm cột gió hất tung diện rộng.",
     "emojis": ["🧚‍♀️", "🦋", "🌸", "🌪️"]},
    {"name": "Arthur", "gender": "Nam", "roles": ["Đấu Sĩ", "Đỡ Đòn"], "lanes": ["Đường Tà Thần"], "region": "Lâu Đài Khởi Nguyên", "resource": "Không Năng Lượng", "range": ["Cận Chiến"], "year": 2016,
     "quote": "Vì vinh quang của Lâu Đài Khởi Nguyên! Thanh gươm này sẽ bảo vệ tất cả.",
     "skill_name": "Gươm Chính Nghĩa & Công Lý Phán Quyết", "skill_desc": "Tăng tốc chạy và nhảy bổ vào kẻ địch gây câm lặng; chiêu cuối triệu hồi thanh gươm khổng lồ giáng xuống hất tung.",
     "emojis": ["👑", "🗡️", "🛡️", "🦁"]},
    {"name": "Veera", "gender": "Nữ", "roles": ["Pháp Sư"], "lanes": ["Đường Giữa"], "region": "Vực Hỗn Mang", "resource": "Năng Lượng", "range": ["Đánh Xa"], "year": 2016,
     "quote": "Nụ hôn của ta sẽ khiến ngươi mê mẩn đến hơi thở cuối cùng...",
     "skill_name": "Hôn Gió & Tiểu Quỷ", "skill_desc": "Thổi nụ hôn tim bay đuổi theo làm choáng đơn mục tiêu cực lâu, sau đó thả đàn dơi lửa dồn sát thương.",
     "emojis": ["💋", "🦇", "😈", "💜"]},
    {"name": "Thane", "gender": "Nam", "roles": ["Đỡ Đòn", "Trợ Thủ"], "lanes": ["Trợ Thủ"], "region": "Lâu Đài Khởi Nguyên", "resource": "Năng Lượng", "range": ["Cận Chiến"], "year": 2016,
     "quote": "Không ai có thể vượt qua tấm khiên của đức vua!",
     "skill_name": "Xung Phong & Excalibur", "skill_desc": "Lao tới đẩy lùi toàn bộ kẻ địch trên đường đi rồi chém gươm xuống đất gây sát thương chuẩn theo phần trăm máu đã mất.",
     "emojis": ["🛡️", "👑", "⚔️", "🏰"]},
    {"name": "Gildur", "gender": "Nam", "roles": ["Đỡ Đòn", "Pháp Sư"], "lanes": ["Trợ Thủ", "Đường Giữa"], "region": "Tháp Quang Minh", "resource": "Năng Lượng", "range": ["Cận Chiến"], "year": 2016,
     "quote": "Vàng bạc châu báu trên thế gian này đều thuộc về ta!",
     "skill_name": "Vụ Nổ Vàng & Vương Quốc Vàng", "skill_desc": "Bắn chưởng vàng tầm xa làm choáng, và tạo kết giới hoàng kim khống chế liên tục mọi kẻ địch đứng bên trong.",
     "emojis": ["💰", "👑", "✨", "🥊"]},
    {"name": "Alice", "gender": "Nữ", "roles": ["Trợ Thủ"], "lanes": ["Trợ Thủ"], "region": "Khu Rừng Chạng Vạng", "resource": "Năng Lượng", "range": ["Đánh Xa"], "year": 2016,
     "quote": "Đừng xem thường cô bé nhỏ nhắn này nhé! Dòng chảy thời gian thuộc về tớ!",
     "skill_name": "Vụ Nổ Thời Không & Dòng Chảy Thời Không", "skill_desc": "Ném mặt trời nhỏ làm choáng diện rộng và tạo vòng xoáy khiến toàn bộ kẻ địch bên trong bị câm lặng.",
     "emojis": ["👧", "⏳", "☀️", "🐰"]},
    {"name": "Ngộ Không", "gender": "Nam", "roles": ["Sát Thủ", "Đấu Sĩ"], "lanes": ["Đi Rừng"], "region": "Khu Rừng Chạng Vạng", "resource": "Năng Lượng", "range": ["Cận Chiến"], "year": 2017,
     "quote": "Ăn một gậy của Lão Tôn đi! Ha ha ha!",
     "skill_name": "Vô Địch Thiên Hạ & Cân Đẩu Vân", "skill_desc": "Mỗi lần tung chiêu sẽ tàng hình và cường hóa đòn đánh kế tiếp với tỷ lệ chí mạng cực cao.",
     "emojis": ["🐒", "🦯", "☁️", "💥"]},
    {"name": "Murad", "gender": "Nam", "roles": ["Sát Thủ"], "lanes": ["Đi Rừng"], "region": "Liên Bang Tự Do", "resource": "Năng Lượng", "range": ["Cận Chiến"], "year": 2017,
     "quote": "Thời gian và không gian đều nằm trong lòng bàn tay ta!",
     "skill_name": "Tàn Ảnh Đao & Ảo Ảnh Trảm", "skill_desc": "Lướt đi 2 lần để lại bóng cát tại vị trí cũ; sau 4 đòn đánh thường sẽ mở khóa chiêu cuối không thể bị chọn làm mục tiêu.",
     "emojis": ["⏳", "🏜️", "🗡️", "👻"]},
    {"name": "Raz", "gender": "Nam", "roles": ["Pháp Sư", "Sát Thủ"], "lanes": ["Đường Giữa"], "region": "Liên Bang Tự Do", "resource": "Nội Năng", "range": ["Cận Chiến"], "year": 2017,
     "quote": "Cú đấm rực lửa của ta sẽ thiêu rụi mọi kẻ thù!",
     "skill_name": "Cú Đấm Chân Không & Tả Xung Hữu Đột", "skill_desc": "Tung cú đấm lửa tầm xa cấu rỉa cực đau, sau đó lướt tới hất tung và đẩy lùi kẻ địch bằng liên hoàn quyền.",
     "emojis": ["🥊", "🔥", "💪", "⚡"]},
    {"name": "Lauriel", "gender": "Nữ", "roles": ["Pháp Sư"], "lanes": ["Đường Giữa"], "region": "Tháp Quang Minh", "resource": "Năng Lượng", "range": ["Đánh Xa"], "year": 2017,
     "quote": "Ánh sáng của Tháp Quang Minh sẽ thanh tẩy bóng tối!",
     "skill_name": "Đôi Cánh Thuần Khiết & Đại Phán Xét", "skill_desc": "Mở vòng tròn phép thuật giúp giảm hồi chiêu cực nhanh để lướt liên tục và phát nổ sát thương chuẩn.",
     "emojis": ["👼", "🪽", "✨", "✝️"]},
    {"name": "Zuka", "gender": "Nam", "roles": ["Đấu Sĩ", "Sát Thủ"], "lanes": ["Đường Tà Thần", "Đi Rừng"], "region": "Khu Rừng Chạng Vạng", "resource": "Không Năng Lượng", "range": ["Cận Chiến"], "year": 2017,
     "quote": "Đừng nhìn dáng vẻ mũm mĩm của ta mà coi thường võ công gấu trúc!",
     "skill_name": "Loạn Đả Bổng & Trầm Trọng Lực", "skill_desc": "Sở hữu 3 chiêu thức đều có khả năng lướt, tạo giáp ảo và nhảy đè từ trên không làm choáng.",
     "emojis": ["🐼", "🎋", "🥋", "💥"]},
    {"name": "Natalya", "gender": "Nữ", "roles": ["Pháp Sư"], "lanes": ["Đường Giữa"], "region": "Vực Hỗn Mang", "resource": "Năng Lượng", "range": ["Đánh Xa"], "year": 2016,
     "quote": "Bóng tối sẽ nuốt chửng tất cả! Quả cầu hắc ám!",
     "skill_name": "Ác Quỷ Tụ Hội & Tia Sáng Tử Vong", "skill_desc": "Thả quả cầu ma thuật hút và làm chậm kẻ địch tại chỗ, sau đó bắn tia laser năng lượng hủy diệt.",
     "emojis": ["🔮", "😈", "🟢", "⚡"]},
    {"name": "Tulen", "gender": "Nam", "roles": ["Pháp Sư"], "lanes": ["Đường Giữa"], "region": "Tháp Quang Minh", "resource": "Năng Lượng", "range": ["Đánh Xa"], "year": 2018,
     "quote": "Sấm sét tuân theo mệnh lệnh của ta! Kẻ phàm trần hãy run sợ đi.",
     "skill_name": "Lôi Điểu & Lôi Động", "skill_desc": "Tích đủ 5 dấu ấn triệu hồi 5 tia sét bay quanh người; chiêu cuối bắn luồng sét khóa mục tiêu kết liễu.",
     "emojis": ["⚡", "🌩️", "🦅", "👑"]},
    {"name": "Liliana", "gender": "Nữ", "roles": ["Pháp Sư", "Sát Thủ"], "lanes": ["Đường Giữa"], "region": "Khu Rừng Chạng Vạng", "resource": "Năng Lượng", "range": ["Đánh Xa", "Cận Chiến"], "year": 2018,
     "quote": "Ngươi muốn chiêm ngưỡng hình dạng thật sự của cửu vĩ hồ sao?",
     "skill_name": "Biến Ảnh Hoán Hình", "skill_desc": "Chuyển đổi qua lại giữa dạng Người (cấu rỉa tầm xa) và dạng Cáo Chín Đuôi (cận chiến dồn sát thương).",
     "emojis": ["🦊", "🌸", "🔮", "9️⃣"]},
    {"name": "Elsu", "gender": "Nam", "roles": ["Xạ Thủ"], "lanes": ["Đường Rồng"], "region": "Khu Rừng Chạng Vạng", "resource": "Năng Lượng", "range": ["Đánh Xa"], "year": 2018,
     "quote": "Một phát bắn, một mạng người. Ngươi không thể trốn khỏi tầm ngắm của ta.",
     "skill_name": "Ưng Trạm & Viễn Trình Kích", "skill_desc": "Ngụy trang khi đi sát tường, đặt mắt kiểm soát bản đồ và ngắm bắn viên đạn xuyên thấu tầm siêu xa.",
     "emojis": ["🎯", "🔭", "🦅", "🥷"]},
    {"name": "Quillen", "gender": "Nam", "roles": ["Sát Thủ"], "lanes": ["Đi Rừng"], "region": "Liên Bang Tự Do", "resource": "Nội Năng", "range": ["Cận Chiến"], "year": 2018,
     "quote": "Đừng bao giờ quay lưng lại với một sát thủ trong bóng tối!",
     "skill_name": "Đánh Lén & Ẩn Sát", "skill_desc": "Mọi đòn đánh từ phía sau lưng mục tiêu đều chắc chắn 100% chí mạng; tàng hình làm mới hồi chiêu khi hạ gục.",
     "emojis": ["🗡️", "👤", "🩸", "💥"]},
    {"name": "Richter", "gender": "Nam", "roles": ["Đấu Sĩ", "Sát Thủ"], "lanes": ["Đường Tà Thần", "Trợ Thủ"], "region": "Lâu Đài Khởi Nguyên", "resource": "Không Năng Lượng", "range": ["Cận Chiến"], "year": 2018,
     "quote": "Thanh kiếm của thợ săn quỷ sẽ thích nghi với mọi địa hình!",
     "skill_name": "Chặt & Chém / Công Thủ Toàn Diện", "skill_desc": "Thay đổi hiệu ứng kỹ năng theo địa hình đứng (bụi cỏ hất tung, dưới sông tăng tốc chạy, trên đường giảm sát thương).",
     "emojis": ["⚔️", "🌿", "🌊", "🧔"]},
    {"name": "Florentino", "gender": "Nam", "roles": ["Đấu Sĩ"], "lanes": ["Đường Tà Thần"], "region": "Lâu Đài Khởi Nguyên", "resource": "Nội Năng", "range": ["Cận Chiến"], "year": 2019,
     "quote": "Hãy chiêm ngưỡng vũ điệu kiếm hoa tuyệt mỹ nhất thế gian!",
     "skill_name": "Xuất Hoa & Tài Hoa", "skill_desc": "Ném hoa tạo 3 đóa hoa quanh mục tiêu; nhặt hoa để lướt đâm kiếm liên hoàn không ngừng nghỉ.",
     "emojis": ["🌹", "🤺", "💃", "✨"]},
    {"name": "Hayate", "gender": "Nam", "roles": ["Xạ Thủ"], "lanes": ["Đường Rồng"], "region": "Đảo Sương Mù", "resource": "Nội Năng", "range": ["Đánh Xa"], "year": 2019,
     "quote": "Bóng tối của nhẫn giả sẽ bao trùm lấy kẻ phản bội!",
     "skill_name": "Chuỗi Phi Tiêu & Bão Phi Tiêu", "skill_desc": "Tích đủ 6 dấu ấn kích hoạt sát thương chuẩn chí mạng; chiêu cuối dịch chuyển xả mưa phi tiêu diện rộng.",
     "emojis": ["🥷", "🌀", "🗡️", "🌪️"]},
    {"name": "Capheny", "gender": "Nữ", "roles": ["Xạ Thủ"], "lanes": ["Đường Rồng"], "region": "Liên Bang Tự Do", "resource": "Nội Năng", "range": ["Đánh Xa"], "year": 2019,
     "quote": "Khẩu pháo này tuy hơi nặng nhưng hỏa lực thì khỏi phải bàn!",
     "skill_name": "Đại Bác & Đại Liên", "skill_desc": "Vừa di chuyển vừa xả đạn liên thanh không cần đứng yên, hoặc chuyển sang chế độ đại bác bắn xuyên phá.",
     "emojis": ["🔫", "👧", "🚀", "⚙️"]},
    {"name": "Volkath", "gender": "Nam", "roles": ["Đấu Sĩ", "Sát Thủ"], "lanes": ["Đường Tà Thần", "Đi Rừng"], "region": "Vực Hỗn Mang", "resource": "Không Năng Lượng", "range": ["Cận Chiến"], "year": 2019,
     "quote": "Quỳ xuống trước chúa tể của Vực Hỗn Mang! Chiến mã xuất kích!",
     "skill_name": "Bá Vương Trảo & Bất Tử Ma Thân", "skill_desc": "Triệu hồi chiến mã hắc ám lao vào giao tranh, sau khi xuống ngựa sẽ rơi vào trạng thái bất tử trong vài giây.",
     "emojis": ["🐎", "😈", "⚔️", "🔥"]},
    {"name": "Keera", "gender": "Nữ", "roles": ["Sát Thủ", "Pháp Sư"], "lanes": ["Đi Rừng"], "region": "Liên Bang Tự Do", "resource": "Năng Lượng", "range": ["Cận Chiến"], "year": 2020,
     "quote": "Bóng tối trong chiếc gương này sẽ bắt giữ linh hồn ngươi!",
     "skill_name": "Tam Giác Quỷ & Truy Ảnh", "skill_desc": "Đi xuyên qua mọi địa hình tường đá trên bản đồ và làm mới chiêu thức khi kết thúc trạng thái ẩn thân.",
     "emojis": ["🪞", "👻", "🧱", "🔪"]},
    {"name": "Paine", "gender": "Nam", "roles": ["Sát Thủ", "Pháp Sư"], "lanes": ["Đi Rừng", "Đường Giữa"], "region": "Liên Bang Tự Do", "resource": "Nội Năng", "range": ["Cận Chiến"], "year": 2020,
     "quote": "Bản giao hưởng tử thần này dành riêng cho ngươi!",
     "skill_name": "Hồn Gọi Xác & Diệt Hồn Trảm", "skill_desc": "Hóa linh hồn bay cực xa xuyên bản đồ lao thẳng vào chủ lực đối phương, vung lưỡi hái câm lặng và sốc sát thương.",
     "emojis": ["🎻", "👻", "⚔️", "🎶"]},
    {"name": "Laville", "gender": "Nam", "roles": ["Xạ Thủ"], "lanes": ["Đường Rồng"], "region": "Tháp Quang Minh", "resource": "Năng Lượng", "range": ["Đánh Xa"], "year": 2020,
     "quote": "Đạn ánh sáng tới đây! Đừng chớp mắt kẻo lỡ mất màn trình diễn nhé!",
     "skill_name": "Đạn Liên Thanh & Đạn Thần Quang", "skill_desc": "Tạo khiên chặn 1 kỹ năng khống chế và bắn viên đạn ánh sáng bay xuyên toàn bản đồ làm choáng tướng địch.",
     "emojis": ["🔫", "☀️", "🛡️", "😁"]},
    {"name": "Allain", "gender": "Nam", "roles": ["Đấu Sĩ"], "lanes": ["Đường Tà Thần"], "region": "Liên Bang Tự Do", "resource": "Không Năng Lượng", "range": ["Cận Chiến"], "year": 2020,
     "quote": "Hai thanh kiếm này sẽ bảo vệ những ký ức quan trọng nhất của ta!",
     "skill_name": "Lưu Tinh Kiếm & Kiếm Hồn", "skill_desc": "Vung song kiếm liên hoàn kết hợp sát thương vật lý, phép và chuẩn; chiêu cuối khóa mục tiêu rơi từ trên trời xuống.",
     "emojis": ["⚔️", "☄️", "👦", "❄️"]},
    {"name": "Thorne", "gender": "Nam", "roles": ["Xạ Thủ"], "lanes": ["Đường Rồng"], "region": "Liên Bang Tự Do", "resource": "Năng Lượng", "range": ["Đánh Xa"], "year": 2020,
     "quote": "Nạp đạn ma thuật xong rồi! Để xem viên nào sẽ kết liễu ngươi đây.",
     "skill_name": "Đạn Ma Năng", "skill_desc": "Tự do phối hợp 3 loại đạn tím (sát thương chuẩn), vàng (làm choáng) và xanh (bắn lan) vào băng đạn.",
     "emojis": ["🔫", "🟣", "🟡", "🔵"]},
    {"name": "Lorion", "gender": "Nam", "roles": ["Pháp Sư"], "lanes": ["Đường Giữa"], "region": "Vực Hỗn Mang", "resource": "Năng Lượng", "range": ["Đánh Xa"], "year": 2020,
     "quote": "Cầu hắc ám sẽ nghiền nát tất cả! Quyền năng bóng tối là vô hạn.",
     "skill_name": "Lưới Điện Từ & Bão Từ Trường", "skill_desc": "Điều khiển quả cầu hắc ám bay tới vị trí chỉ định rồi kích nổ tạo bão từ trường hất tung toàn bộ kẻ địch.",
     "emojis": ["⚫", "⚡", "🧙‍♂️", "🌪️"]},
    {"name": "Bright", "gender": "Nam", "roles": ["Xạ Thủ", "Đấu Sĩ"], "lanes": ["Đi Rừng", "Đường Rồng"], "region": "Tháp Quang Minh", "resource": "Năng Lượng", "range": ["Đánh Xa", "Cận Chiến"], "year": 2020,
     "quote": "Ánh sáng sẽ dẫn lối cho công lý! Ta sẽ không bao giờ gục ngã.",
     "skill_name": "Thánh Kiếm & Thánh Thần", "skill_desc": "Chuyển đổi linh hoạt giữa bắn kiếm ánh sáng tầm xa và lao vào chém cận chiến; chiêu cuối trì hoãn sát thương nhận vào.",
     "emojis": ["☀️", "🗡️", "👱‍♂️", "✨"]},
    {"name": "Aoi", "gender": "Nữ", "roles": ["Sát Thủ"], "lanes": ["Đi Rừng"], "region": "Đảo Sương Mù", "resource": "Nội Năng", "range": ["Cận Chiến"], "year": 2021,
     "quote": "Long trảo của ta sẽ đưa ta bay qua mọi ngọn núi!",
     "skill_name": "Long Trảo & Long Diệt", "skill_desc": "Bắn móc vuốt rồng bám vào tường địa hình để đu dây bay vòng quanh bản đồ với tốc độ chóng mặt.",
     "emojis": ["🐉", "🪝", "🧗‍♀️", "⚔️"]},
    {"name": "Aya", "gender": "Nữ", "roles": ["Trợ Thủ"], "lanes": ["Trợ Thủ"], "region": "Khu Rừng Chạng Vạng", "resource": "Năng Lượng", "range": ["Đánh Xa"], "year": 2021,
     "quote": "Để tớ nhảy lên đầu cậu cổ vũ nhé! Cố lên nào!",
     "skill_name": "Rừng Sâu Bảo Hộ & Khúc Nhạc Rừng Sâu", "skill_desc": "Nhảy lên đầu đồng minh tạo lớp giáp ảo dày đặc và biến kẻ địch xung quanh thành những chú sóc nhỏ vô hại.",
     "emojis": ["🐿️", "🎸", "🛡️", "🎶"]},
    {"name": "Yue", "gender": "Nữ", "roles": ["Pháp Sư"], "lanes": ["Đường Giữa"], "region": "Đảo Sương Mù", "resource": "Năng Lượng", "range": ["Đánh Xa"], "year": 2022,
     "quote": "Đường cắt của quạt ngọc sẽ phân định thắng thua!",
     "skill_name": "Cắt Gió & Đạo Quân Vương", "skill_desc": "Phóng hai luồng khí sắc bén hội tụ tại một điểm giao nhau gây sát thương khổng lồ và làm mới chiêu ngay lập tức.",
     "emojis": ["🪭", "👸", "✂️", "💎"]},
    {"name": "Yan", "gender": "Nam", "roles": ["Đấu Sĩ", "Sát Thủ"], "lanes": ["Đi Rừng", "Đường Tà Thần"], "region": "Đảo Sương Mù", "resource": "Không Năng Lượng", "range": ["Cận Chiến"], "year": 2022,
     "quote": "Nét bút của ta sẽ vẽ nên chiến thắng trên chiến trường này!",
     "skill_name": "Thánh Quang Bút & Nhất Niệm Thành Thánh", "skill_desc": "Dùng bút lông khổng lồ tung đòn đánh cường hóa vẽ nên tinh vân và mở khóa trạng thái Thánh Nhân biến ảo.",
     "emojis": ["🖌️", "🎨", "🐉", "⚔️"]},
    {"name": "Bijan", "gender": "Nam", "roles": ["Đấu Sĩ"], "lanes": ["Đường Tà Thần"], "region": "Tháp Quang Minh", "resource": "Năng Lượng", "range": ["Cận Chiến"], "year": 2023,
     "quote": "Lên xe đi nào đồng đội! Sa mạc này là sân chơi của chúng ta!",
     "skill_name": "Thần Lực Sa Mạc", "skill_desc": "Triệu hồi chiến xa sa mạc chở theo 1 đồng minh phóng băng qua bản đồ và đâm thẳng vào đội hình địch hất tung.",
     "emojis": ["🏜️", "🏎️", "🪓", "💪"]},
    {"name": "Erin", "gender": "Nữ", "roles": ["Xạ Thủ"], "lanes": ["Đường Rồng"], "region": "Khu Rừng Chạng Vạng", "resource": "Năng Lượng", "range": ["Đánh Xa"], "year": 2024,
     "quote": "Vũ điệu tinh linh của khu rừng sẽ dẫn lối cho từng chiếc lá!",
     "skill_name": "Vũ Điệu Tinh Linh", "skill_desc": "Tích điểm tinh linh từ mỗi lần dùng chiêu để lướt đi thanh thoát và mở khóa trạng thái xả mưa lá phép thuật.",
     "emojis": ["🍃", "🧚‍♀️", "💃", "✨"]},
    {"name": "Biron", "gender": "Nam", "roles": ["Đấu Sĩ"], "lanes": ["Đường Tà Thần"], "region": "Liên Bang Tự Do", "resource": "Nội Năng", "range": ["Cận Chiến"], "year": 2024,
     "quote": "Không gì có thể cản nổi nắm đấm sấm sét này!",
     "skill_name": "Chiến Ý Sục Sôi", "skill_desc": "Tích tụ chiến ý qua đòn đánh để cường hóa kỹ năng, nhận lớp giáp ảo siêu dày và làm chậm diện rộng.",
     "emojis": ["⚡", "🥊", "🔥", "🛡️"]},
]

CHAMP_MAP = {c["name"]: c for c in CHAMPIONS}
CHAMP_NAMES = sorted(list(CHAMP_MAP.keys()))

def get_target_champion(mode_key, play_style, round_seed):
    if play_style == "daily":
        today_str = datetime.date.today().isoformat()
        raw = f"{today_str}_{mode_key}".encode("utf-8")
        idx = int(hashlib.sha256(raw).hexdigest(), 16) % len(CHAMPIONS)
        return CHAMPIONS[idx]
    rng = random.Random(f"{mode_key}_{round_seed}")
    return rng.choice(CHAMPIONS)

# --- KHỞI TẠO SESSION STATE ---
if "current_mode" not in st.session_state:
    st.session_state.current_mode = "menu"
if "play_style" not in st.session_state:
    st.session_state.play_style = "endless"
if "streak" not in st.session_state:
    st.session_state.streak = 0
if "round_seeds" not in st.session_state:
    st.session_state.round_seeds = {"classic": 1, "quote": 1, "ability": 1, "emoji": 1, "splash": 1}
if "guesses" not in st.session_state:
    st.session_state.guesses = {"classic": [], "quote": [], "ability": [], "emoji": [], "splash": []}
if "solved" not in st.session_state:
    st.session_state.solved = {"classic": False, "quote": False, "ability": False, "emoji": False, "splash": False}

def reset_mode_round(mode_key):
    st.session_state.round_seeds[mode_key] += 1
    st.session_state.guesses[mode_key] = []
    st.session_state.solved[mode_key] = False

def compare_list_attr(guess_list, target_list):
    if set(guess_list) == set(target_list):
        return "tile-exact", " / ".join(guess_list)
    elif len(set(guess_list) & set(target_list)) > 0:
        return "tile-partial", " / ".join(guess_list)
    return "tile-wrong", " / ".join(guess_list)

def compare_single_attr(guess_val, target_val):
    return ("tile-exact" if guess_val == target_val else "tile-wrong"), str(guess_val)

def compare_year_attr(guess_year, target_year):
    if guess_year == target_year:
        return "tile-exact", f"{guess_year} ✅"
    elif guess_year < target_year:
        return "tile-wrong", f"{guess_year} ⬆️"
    return "tile-wrong", f"{guess_year} ⬇️"

# --- HEADER ---
st.markdown('<div class="lqm-logo">LQM-DLE</div>', unsafe_allow_html=True)
st.markdown('<div class="lqm-subtitle">Đoán Tướng Liên Quân Mobile • Bình Nguyên Vô Tận</div>', unsafe_allow_html=True)

top_c1, top_c2, top_c3 = st.columns([1.2, 2, 1.2])
with top_c1:
    st.markdown(f"<div style='text-align:center; padding:8px; background:#101827; border:1px solid #F59E0B; border-radius:12px; font-weight:800;'>🔥 Chuỗi thắng: <span style='color:#FBBF24;'>{st.session_state.streak}</span></div>", unsafe_allow_html=True)
with top_c2:
    style_choice = st.radio(
        "Chế độ chơi:",
        ["♾️ Chơi Vô Tận (Đổi tướng liên tục)", "📅 Thử Thách Hằng Ngày (1 tướng/ngày)"],
        horizontal=True,
        label_visibility="collapsed"
    )
    new_style = "daily" if "Hằng Ngày" in style_choice else "endless"
    if new_style != st.session_state.play_style:
        st.session_state.play_style = new_style
        st.session_state.guesses = {k: [] for k in st.session_state.guesses}
        st.session_state.solved = {k: False for k in st.session_state.solved}
        st.rerun()
with top_c3:
    if st.session_state.current_mode != "menu":
        if st.button("🏠 Về Menu Chính", use_container_width=True):
            st.session_state.current_mode = "menu"
            st.rerun()

st.write("")

# ==============================================================================
# MÀN HÌNH MENU CHÍNH (5 CHẾ ĐỘ GIỐNG HỆT LOLDLE)
# ==============================================================================
if st.session_state.current_mode == "menu":
    _, mid_col, _ = st.columns([1, 2.2, 1])
    with mid_col:
        modes_info = [
            ("classic", "❓", "Cổ Điển (Classic)", "Hiển thị ảnh tướng & đối chiếu 7 thuộc tính sau mỗi lần đoán"),
            ("quote", "💬", "Câu Thoại (Quote)", "Đoán tên vị tướng qua câu thoại bất hủ trong trận"),
            ("ability", "🔥", "Chiêu Thức (Ability)", "Nhìn biểu tượng chiêu thức xoay ngược & mô tả kỹ năng để tìm tướng"),
            ("emoji", "😎", "Biểu Tượng (Emoji)", "Suy luận vị tướng từ bộ 4 Emoji gợi ý đặc trưng"),
            ("splash", "🖼️", "Trang Phục (Splash)", "Đoán tên tướng qua một góc ảnh phóng to bị thu nhỏ dần sau mỗi lượt"),
        ]
        for m_key, icon, title, desc in modes_info:
            done_badge = " ✅" if st.session_state.solved[m_key] else ""
            st.markdown(
                f"""
                <div class="mode-card">
                    <div class="mode-icon">{icon}</div>
                    <div>
                        <div class="mode-title">{title}{done_badge}</div>
                        <div class="mode-desc">{desc}</div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )
            if st.button(f"Chơi chế độ {title}", key=f"go_{m_key}", use_container_width=True, type="primary" if m_key == "classic" else "secondary"):
                st.session_state.current_mode = m_key
                st.rerun()
            st.write("")

# ==============================================================================
# CÁC CHẾ ĐỘ CHƠI CHI TIẾT
# ==============================================================================
else:
    mode = st.session_state.current_mode
    target = get_target_champion(mode, st.session_state.play_style, st.session_state.round_seeds[mode])
    target_slug = to_slug(target["name"])
    guesses_list = st.session_state.guesses[mode]
    is_solved = st.session_state.solved[mode]

    nav_cols = st.columns(5)
    nav_items = [
        ("classic", "❓ Cổ Điển"),
        ("quote", "💬 Câu Thoại"),
        ("ability", "🔥 Chiêu Thức"),
        ("emoji", "😎 Biểu Tượng"),
        ("splash", "🖼️ Trang Phục")
    ]
    for idx, (m_k, m_label) in enumerate(nav_items):
        if nav_cols[idx].button(m_label, key=f"nav_{m_k}", use_container_width=True, type="primary" if mode == m_k else "secondary"):
            st.session_state.current_mode = m_k
            st.rerun()

    st.divider()

    # 1. Chế độ Câu thoại
    if mode == "quote":
        hint_html = ""
        if len(guesses_list) >= 3 and not is_solved:
            hint_html = f"<div style='margin-top:12px; color:#38BDF8; font-size:14px;'>💡 Gợi ý mở khóa: Thế lực <b>{target['region']}</b> • Vai trò <b>{' / '.join(target['roles'])}</b></div>"
        st.markdown(
            f'<div class="clue-box"><div style="color:#94A3B8; font-size:13px; font-weight:700;">VỊ TƯỚNG NÀO NÓI CÂU NÀY?</div>'
            f'<div class="quote-display">“{target["quote"]}”</div>{hint_html}</div>',
            unsafe_allow_html=True
        )

    # 2. Chế độ Chiêu thức (Có Icon chiêu thức xoay ngược + đen trắng giống LoLdle!)
    elif mode == "ability":
        skill_uri = get_image_data_uri("skills", f"{target_slug}_skill")
        rng_rot = random.Random(f"rot_{target_slug}_{st.session_state.round_seeds[mode]}")
        deg = 0 if is_solved else rng_rot.choice([90, 180, 270])
        gray_filter = "none" if is_solved else "grayscale(100%) contrast(115%)"

        if skill_uri:
            icon_visual = f'<div class="skill-icon-box"><img src="{skill_uri}" style="width:100%; height:100%; object-fit:cover; transform:rotate({deg}deg); filter:{gray_filter}; transition:all 0.4s ease;"/></div>'
        else:
            icon_visual = f'<div class="skill-icon-box" style="font-size:46px; transform:rotate({deg}deg);">🔥</div>'

        show_skill_name = len(guesses_list) >= 2 or is_solved
        title_line = f"<div style='color:#FBBF24; font-size:18px; font-weight:800; margin-bottom:6px;'>Tên chiêu thức: {target['skill_name']}</div>" if show_skill_name else "<div style='color:#64748B; font-size:13px; margin-bottom:6px;'>🔒 Tên chiêu thức sẽ mở khóa sau 2 lần đoán sai</div>"
        st.markdown(
            f'<div class="clue-box"><div style="color:#94A3B8; font-size:13px; font-weight:700;">ĐOÁN TƯỚNG QUA BIỂU TƯỢNG & MÔ TẢ CHIÊU THỨC</div>'
            f'{icon_visual}{title_line}<div style="font-size:16px; color:#F8FAFC; max-width:760px; margin:0 auto; line-height:1.5;">{target["skill_desc"]}</div></div>',
            unsafe_allow_html=True
        )

    # 3. Chế độ Biểu tượng
    elif mode == "emoji":
        visible_count = min(4, 2 + len(guesses_list)) if not is_solved else 4
        shown_emojis = target["emojis"][:visible_count] + ["❓"] * (4 - visible_count)
        st.markdown(
            f'<div class="clue-box"><div style="color:#94A3B8; font-size:13px; font-weight:700;">ĐOÁN TƯỚNG QUA BỘ BIỂU TƯỢNG (Mỗi lần đoán mở thêm 1 Emoji)</div>'
            f'<div class="emoji-display">{" ".join(shown_emojis)}</div></div>',
            unsafe_allow_html=True
        )

    # 4. Chế độ Trang phục (Splash - Zoom phóng to & thu nhỏ dần mỗi lần đoán sai)
    elif mode == "splash":
        splash_uri = get_image_data_uri("splashes", f"{target_slug}_splash") or get_image_data_uri("heroes", target_slug)
        zoom_scale = 1.0 if is_solved else max(1.15, 3.4 - len(guesses_list) * 0.45)
        if splash_uri:
            splash_html = f'<div class="splash-crop-box"><img src="{splash_uri}" style="width:100%; height:100%; object-fit:cover; transform:scale({zoom_scale}); transform-origin:35% 30%; transition:transform 0.35s ease;"/></div>'
        else:
            splash_html = f'<div class="splash-crop-box" style="display:flex; align-items:center; justify-content:center; flex-direction:column; padding:12px;"><div style="font-size:38px;">🖼️</div><div style="font-size:12px; color:#94A3B8; margin-top:6px;">Chưa có ảnh trang phục cho {target["name"]}<br>Gợi ý thế lực: <b>{target["region"]}</b></div></div>'

        st.markdown(
            f'<div class="clue-box"><div style="color:#94A3B8; font-size:13px; font-weight:700;">ĐOÁN TƯỚNG QUA GÓC ẢNH TRANG PHỤC (Ảnh sẽ thu nhỏ dần sau mỗi lần đoán)</div>'
            f'{splash_html}</div>',
            unsafe_allow_html=True
        )

    # Ô chọn tướng để đoán
    if not is_solved:
        available_champs = [name for name in CHAMP_NAMES if name not in guesses_list]
        in_col1, in_col2, in_col3 = st.columns([2.2, 1, 0.8])
        selected_champ = in_col1.selectbox(
            "Chọn tên vị tướng:",
            options=available_champs,
            index=None,
            placeholder="Nhập tên tướng (ví dụ: Nakroth, Violet, Florentino...)",
            key=f"select_{mode}_{st.session_state.round_seeds[mode]}",
            label_visibility="collapsed"
        )
        if in_col2.button("⚔️ ĐOÁN NGAY", type="primary", use_container_width=True, disabled=(selected_champ is None)):
            st.session_state.guesses[mode].insert(0, selected_champ)
            if selected_champ == target["name"]:
                st.session_state.solved[mode] = True
                st.session_state.streak += 1
            st.rerun()
        if in_col3.button("🏳️ Bỏ cuộc", use_container_width=True):
            st.session_state.solved[mode] = True
            st.session_state.streak = 0
            st.rerun()

    # Màn hình kết quả khi hoàn thành
    if is_solved:
        won = len(guesses_list) > 0 and guesses_list[0] == target["name"]
        if won:
            st.balloons()
            header_msg = f"🎉 CHÍNH XÁC! ĐÓ LÀ {target['name'].upper()}!"
            sub_msg = f"Bạn đã đoán trúng sau <b>{len(guesses_list)}</b> lượt thử."
        else:
            header_msg = f"🏳️ ĐÁP ÁN CHÍNH XÁC LÀ: {target['name'].upper()}"
            sub_msg = "Đừng nản chí, hãy thử phục thù ở ván tiếp theo nhé!"

        big_avatar = render_hero_avatar_html(target, size=76)
        st.markdown(
            f"""
            <div class="win-card">
                <div style="margin-bottom:10px;">{big_avatar}</div>
                <div style="font-size:25px; font-weight:900; color:#FBBF24;">{header_msg}</div>
                <div style="font-size:15px; color:#E2E8F0; margin:6px 0;">{sub_msg}</div>
                <div style="font-size:13px; color:#94A3B8;">
                    {target['gender']} • {' / '.join(target['roles'])} • {' / '.join(target['lanes'])} • {target['region']} • Ra mắt {target['year']}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        if st.session_state.play_style == "endless":
            if st.button("🔄 CHƠI VÁN MỚI (TƯỚNG NGẪU NHIÊN KHÁC)", type="primary", use_container_width=True):
                reset_mode_round(mode)
                st.rerun()
        else:
            st.info("📅 Bạn đang ở **Thử Thách Hằng Ngày** — hãy thử sức tiếp ở các chế độ còn lại hoặc chuyển sang **Chơi Vô Tận**!")

    # Lịch sử các lượt đoán
    if len(guesses_list) > 0:
        if mode == "classic":
            st.markdown(
                """
                <div style="display:flex; justify-content:center; gap:16px; margin:12px 0; font-size:12px; font-weight:700;">
                    <span>🟩 Trùng khớp</span>
                    <span>🟨 Trùng một phần</span>
                    <span>🟥 Khác biệt</span>
                    <span>⬆️ / ⬇️ Năm ra mắt muộn hơn / sớm hơn</span>
                </div>
                <div class="guess-grid-header">
                    <div class="grid-head-cell">Tướng</div>
                    <div class="grid-head-cell">Giới tính</div>
                    <div class="grid-head-cell">Vai trò</div>
                    <div class="grid-head-cell">Đường đi</div>
                    <div class="grid-head-cell">Thế lực</div>
                    <div class="grid-head-cell">Năng lượng</div>
                    <div class="grid-head-cell">Tầm đánh</div>
                    <div class="grid-head-cell">Năm ra mắt</div>
                </div>
                """,
                unsafe_allow_html=True
            )

            for g_name in guesses_list:
                g = CHAMP_MAP[g_name]
                avatar_html = render_hero_avatar_html(g, size=44)
                c_gender, t_gender = compare_single_attr(g["gender"], target["gender"])
                c_role, t_role = compare_list_attr(g["roles"], target["roles"])
                c_lane, t_lane = compare_list_attr(g["lanes"], target["lanes"])
                c_reg, t_reg = compare_single_attr(g["region"], target["region"])
                c_res, t_res = compare_single_attr(g["resource"], target["resource"])
                c_rng, t_rng = compare_list_attr(g["range"], target["range"])
                c_yr, t_yr = compare_year_attr(g["year"], target["year"])

                row_html = (
                    f'<div class="guess-grid-row">'
                    f'<div class="tile tile-champ">{avatar_html}<span style="font-size:11px; margin-top:3px;">{g_name}</span></div>'
                    f'<div class="tile {c_gender}">{t_gender}</div>'
                    f'<div class="tile {c_role}">{t_role}</div>'
                    f'<div class="tile {c_lane}">{t_lane}</div>'
                    f'<div class="tile {c_reg}">{t_reg}</div>'
                    f'<div class="tile {c_res}">{t_res}</div>'
                    f'<div class="tile {c_rng}">{t_rng}</div>'
                    f'<div class="tile {c_yr}">{t_yr}</div>'
                    f'</div>'
                )
                st.markdown(row_html, unsafe_allow_html=True)
        else:
            st.markdown("<div style='text-align:center; margin-top:10px; color:#94A3B8; font-size:13px; font-weight:700;'>CÁC TƯỚNG ĐÃ ĐOÁN:</div>", unsafe_allow_html=True)
            chips = []
            for g_name in guesses_list:
                g = CHAMP_MAP[g_name]
                mini_av = render_hero_avatar_html(g, size=24)
                if g_name == target["name"]:
                    chips.append(f'<span class="wrong-chip" style="background:rgba(5,150,105,0.45); border-color:#34D399; color:#A7F3D0;">{mini_av} ✅ {g_name}</span>')
                else:
                    chips.append(f'<span class="wrong-chip">{mini_av} ❌ {g_name}</span>')
            st.markdown(f"<div style='text-align:center;'>{''.join(chips)}</div>", unsafe_allow_html=True)
