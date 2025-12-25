import streamlit as st
import yt_dlp
import os

st.title("YouTube → MP3 변환기")
st.write("유튜브 링크를 입력하면 mp3로 변환 후 다운로드할 수 있어요.")

# 출력 폴더 설정
OUTPUT_DIR = "mp3_downloads"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# YouTube → MP3 함수
def youtube_to_mp3(urls):
    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": f"{OUTPUT_DIR}/%(title)s.%(ext)s",
        "restrictfilenames": True,
        "noplaylist": True,
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }
        ],
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download(urls)

# 입력
urls_input = st.text_area("유튜브 링크 입력 (여러개면 줄바꿈으로 구분):")
urls = [url.strip() for url in urls_input.split("\n") if url.strip()]

if st.button("MP3 변환 시작"):
    if urls:
        st.write("변환 중… 잠시만 기다려주세요!")
        youtube_to_mp3(urls)
        st.success("변환 완료!")

        # mp3 파일 다운로드 버튼 생성
        for file in os.listdir(OUTPUT_DIR):
            if file.endswith(".mp3"):
                file_path = os.path.join(OUTPUT_DIR, file)
                with open(file_path, "rb") as f:
                    st.download_button(
                        label=f"{file} 다운로드",
                        data=f,
                        file_name=file,
                        mime="audio/mpeg"
                    )
    else:
        st.warning("유튜브 링크를 입력해주세요.")
