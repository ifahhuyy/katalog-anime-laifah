import streamlit as st

st.set_page_config(
    page_title="Katalog Anime - Latifah Farihah",
    page_icon="🎌",
    layout="wide"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800&family=Zen+Kaku+Gothic+New:wght@400;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Nunito', sans-serif;
}

.main-header {
    background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
    padding: 3rem 2rem;
    border-radius: 20px;
    text-align: center;
    margin-bottom: 2rem;
    position: relative;
    overflow: hidden;
}
.main-header::before {
    content: '⛩ ✨ 🌸 ⚔️ 🎭 🌙';
    position: absolute;
    top: 10px;
    left: 0;
    right: 0;
    font-size: 1.5rem;
    opacity: 0.15;
    letter-spacing: 2rem;
}
.main-header h1 {
    font-family: 'Zen Kaku Gothic New', sans-serif;
    font-size: 3rem;
    color: #e94560;
    margin: 0;
    text-shadow: 0 0 30px rgba(233,69,96,0.5);
}
.main-header p {
    color: #a8b2d8;
    font-size: 1.1rem;
    margin: 0.5rem 0 0 0;
}
.main-header .creator {
    color: #64ffda;
    font-weight: 700;
    font-size: 1rem;
    margin-top: 0.5rem;
}

.section-title {
    font-family: 'Zen Kaku Gothic New', sans-serif;
    font-size: 1.8rem;
    color: #e94560;
    border-left: 5px solid #e94560;
    padding-left: 1rem;
    margin: 2rem 0 1rem 0;
}

.anime-card {
    background: linear-gradient(145deg, #1a1a2e, #16213e);
    border: 1px solid #0f3460;
    border-radius: 16px;
    padding: 1.2rem;
    height: 100%;
    transition: all 0.3s ease;
    position: relative;
    overflow: hidden;
}
.anime-card:hover {
    border-color: #e94560;
    transform: translateY(-4px);
    box-shadow: 0 12px 35px rgba(233,69,96,0.25);
}
.anime-card::after {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    background: linear-gradient(90deg, #e94560, #64ffda);
    opacity: 0;
    transition: opacity 0.3s;
}
.anime-card:hover::after { opacity: 1; }

.anime-title {
    font-family: 'Zen Kaku Gothic New', sans-serif;
    font-size: 1.2rem;
    font-weight: 700;
    color: #ffffff;
    margin: 0.8rem 0 0.3rem 0;
}
.anime-genre {
    display: inline-block;
    background: rgba(233,69,96,0.2);
    color: #e94560;
    border: 1px solid rgba(233,69,96,0.4);
    border-radius: 20px;
    padding: 2px 10px;
    font-size: 0.75rem;
    font-weight: 700;
    margin: 2px;
}
.anime-desc {
    color: #a8b2d8;
    font-size: 0.88rem;
    line-height: 1.6;
    margin-top: 0.7rem;
}
.anime-rating {
    color: #ffd700;
    font-size: 1rem;
    margin-top: 0.5rem;
    font-weight: 700;
}
.anime-ep {
    color: #64ffda;
    font-size: 0.82rem;
    margin-top: 0.3rem;
}

.about-box {
    background: linear-gradient(145deg, #1a1a2e, #16213e);
    border: 1px solid #0f3460;
    border-radius: 20px;
    padding: 2rem;
    text-align: center;
}
.about-box h3 {
    color: #64ffda;
    font-size: 1.5rem;
    margin-bottom: 0.5rem;
}
.about-box p {
    color: #a8b2d8;
    line-height: 1.8;
}

.stat-box {
    background: linear-gradient(145deg, #0f3460, #16213e);
    border: 1px solid rgba(100,255,218,0.2);
    border-radius: 12px;
    padding: 1rem;
    text-align: center;
}
.stat-num {
    font-size: 2rem;
    font-weight: 800;
    color: #64ffda;
}
.stat-label {
    color: #a8b2d8;
    font-size: 0.85rem;
}

.footer {
    text-align: center;
    padding: 2rem;
    color: #a8b2d8;
    border-top: 1px solid #0f3460;
    margin-top: 3rem;
    font-size: 0.9rem;
}
</style>
""", unsafe_allow_html=True)

anime_list = [
    {
        "judul": "Fullmetal Alchemist: Brotherhood",
        "genre": ["Action", "Adventure", "Fantasy"],
        "episode": 64,
        "rating": 9.1,
        "tahun": 2009,
        "status": "Selesai",
        "sinopsis": "Dua bersaudara, Edward dan Alphonse Elric, mencari Philosopher's Stone setelah melakukan ritual alkimia terlarang yang merenggut tubuh mereka. Petualangan penuh bahaya dan pengorbanan menanti.",
        "gambar": "https://cdn.myanimelist.net/images/anime/1208/94745.jpg"
    },
    {
        "judul": "Attack on Titan",
        "genre": ["Action", "Dark Fantasy", "Drama"],
        "episode": 87,
        "rating": 9.0,
        "tahun": 2013,
        "status": "Selesai",
        "sinopsis": "Manusia hidup di balik tembok raksasa untuk berlindung dari Titan — makhluk pemakan manusia. Eren Yeager bersumpah membasmi semua Titan setelah kampungnya diserang.",
        "gambar": "https://cdn.myanimelist.net/images/anime/10/47347.jpg"
    },
    {
        "judul": "Demon Slayer",
        "genre": ["Action", "Supernatural"],
        "episode": 44,
        "rating": 8.7,
        "tahun": 2019,
        "status": "Ongoing",
        "sinopsis": "Tanjiro Kamado menjadi pemburu iblis setelah keluarganya dibantai dan adiknya, Nezuko, berubah menjadi iblis. Ia berjuang mencari cara mengembalikan adiknya menjadi manusia.",
        "gambar": "https://cdn.myanimelist.net/images/anime/1286/99889.jpg"
    },
    {
        "judul": "Your Lie in April",
        "genre": ["Romance", "Drama", "Music"],
        "episode": 22,
        "rating": 8.7,
        "tahun": 2014,
        "status": "Selesai",
        "sinopsis": "Kousei Arima, pianis berbakat yang kehilangan kemampuan mendengar musiknya sendiri, bertemu Kaori Miyazono — violinis ceria yang mengubah hidupnya kembali berwarna.",
        "gambar": "https://cdn.myanimelist.net/images/anime/3/67177.jpg"
    },
    {
        "judul": "One Piece",
        "genre": ["Adventure", "Comedy", "Fantasy"],
        "episode": 1100,
        "rating": 9.0,
        "tahun": 1999,
        "status": "Ongoing",
        "sinopsis": "Monkey D. Luffy berlayar bersama kru Topi Jerami untuk menemukan harta legendaris One Piece dan menjadi Raja Bajak Laut. Petualangan epik tanpa henti di lautan luas.",
        "gambar": "https://cdn.myanimelist.net/images/anime/6/73245.jpg"
    },
    {
        "judul": "Violet Evergarden",
        "genre": ["Drama", "Fantasy", "Slice of Life"],
        "episode": 13,
        "rating": 8.7,
        "tahun": 2018,
        "status": "Selesai",
        "sinopsis": "Violet Evergarden, mantan prajurit yang kini menjadi Auto Memory Doll, berkeliling menulis surat untuk orang lain sambil mencari makna dari kata-kata terakhir sang mayor: 'Aku mencintaimu.'",
        "gambar": "https://cdn.myanimelist.net/images/anime/1795/95088.jpg"
    },
]

st.markdown("""
<div class="main-header">
    <h1>🎌 Katalog Anime</h1>
    <p>Koleksi anime favorit pilihan tangan</p>
    <div class="creator">✨ Dibuat oleh Latifah Farihah ✨</div>
</div>
""", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown(f"""<div class="stat-box"><div class="stat-num">{len(anime_list)}</div><div class="stat-label">Total Anime</div></div>""", unsafe_allow_html=True)
with col2:
    selesai = sum(1 for a in anime_list if a["status"] == "Selesai")
    st.markdown(f"""<div class="stat-box"><div class="stat-num">{selesai}</div><div class="stat-label">Sudah Selesai</div></div>""", unsafe_allow_html=True)
with col3:
    ongoing = sum(1 for a in anime_list if a["status"] == "Ongoing")
    st.markdown(f"""<div class="stat-box"><div class="stat-num">{ongoing}</div><div class="stat-label">Masih Tayang</div></div>""", unsafe_allow_html=True)
with col4:
    avg_rating = sum(a["rating"] for a in anime_list) / len(anime_list)
    st.markdown(f"""<div class="stat-box"><div class="stat-num">{avg_rating:.1f}⭐</div><div class="stat-label">Rata-rata Rating</div></div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

st.markdown('<div class="section-title">🔍 Filter & Cari</div>', unsafe_allow_html=True)

col_search, col_filter, col_sort = st.columns([2, 1, 1])
with col_search:
    search = st.text_input("", placeholder="🔎 Cari judul anime...", label_visibility="collapsed")
with col_filter:
    all_genres = sorted(set(g for a in anime_list for g in a["genre"]))
    genre_filter = st.selectbox("Genre", ["Semua Genre"] + all_genres)
with col_sort:
    status_filter = st.selectbox("Status", ["Semua", "Selesai", "Ongoing"])

filtered = anime_list
if search:
    filtered = [a for a in filtered if search.lower() in a["judul"].lower()]
if genre_filter != "Semua Genre":
    filtered = [a for a in filtered if genre_filter in a["genre"]]
if status_filter != "Semua":
    filtered = [a for a in filtered if a["status"] == status_filter]

st.markdown(f'<div class="section-title">📚 Daftar Anime <span style="font-size:1rem;color:#a8b2d8;">({len(filtered)} judul ditemukan)</span></div>', unsafe_allow_html=True)

if not filtered:
    st.warning("😢 Tidak ada anime yang cocok dengan pencarianmu.")
else:
    cols = st.columns(3)
    for i, anime in enumerate(filtered):
        with cols[i % 3]:
            genres_html = "".join(f'<span class="anime-genre">{g}</span>' for g in anime["genre"])
            stars = "⭐" * round(anime["rating"] / 2)
            status_color = "#64ffda" if anime["status"] == "Selesai" else "#ffd700"

            st.image(anime["gambar"], use_container_width=True)
            st.markdown(f"""
            <div class="anime-card">
                <div class="anime-title">{anime["judul"]}</div>
                <div>{genres_html}</div>
                <div class="anime-rating">⭐ {anime["rating"]}/10</div>
                <div class="anime-ep">📺 {anime["episode"]} Episode &nbsp;|&nbsp; 📅 {anime["tahun"]} &nbsp;|&nbsp; <span style="color:{status_color}">● {anime["status"]}</span></div>
                <div class="anime-desc">{anime["sinopsis"]}</div>
            </div>
            <br>
            """, unsafe_allow_html=True)

st.markdown('<div class="section-title">👩‍💻 Tentang Pembuat</div>', unsafe_allow_html=True)

col_a, col_b = st.columns([1, 2])
with col_a:
    st.markdown("""
    <div class="about-box">
        <div style="font-size:5rem;">🌸</div>
        <h3>Latifah Farihah</h3>
        <p style="color:#64ffda; font-weight:700;">Anime Enthusiast</p>
        <p>Siswa yang suka nonton anime di waktu senggang. Website ini dibuat sebagai proyek web pribadi.</p>
    </div>
    """, unsafe_allow_html=True)
with col_b:
    st.markdown("""
    <div class="about-box" style="text-align:left;">
        <h3 style="text-align:center;">💬 Kata-kata Favorit</h3>
        <br>
        <p style="font-style:italic; font-size:1.1rem; color:#ffffff; border-left:3px solid #e94560; padding-left:1rem;">
        "Seseorang yang tidak bisa mengorbankan apa pun, tidak bisa mengubah apa pun."
        </p>
        <p style="color:#64ffda; font-size:0.9rem;">— Armin Arlert, Attack on Titan</p>
        <br>
        <p style="font-style:italic; font-size:1.1rem; color:#ffffff; border-left:3px solid #64ffda; padding-left:1rem;">
        "Teruslah maju, karena aku tidak akan menyerah."
        </p>
        <p style="color:#e94560; font-size:0.9rem;">— Edward Elric, Fullmetal Alchemist</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div class="footer">
    🎌 Katalog Anime &copy; 2025 &nbsp;|&nbsp; Dibuat dengan ❤️ oleh <strong style="color:#64ffda;">Latifah Farihah</strong> &nbsp;|&nbsp; Powered by Streamlit
</div>
""", unsafe_allow_html=True)
