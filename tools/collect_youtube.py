"""유튜브 한국 쇼츠의 인기 댓글을 모은다 (YouTube Data API v3).

사용: python tools/collect_youtube.py [검색어 ...]
결과: data/yt_comments.csv (댓글, 기존 파일에 중복 없이 추가), data/yt_videos.csv (영상 제목·조회수 등)
- 작성자 이름은 저장하지 않는다 (댓글 텍스트, 좋아요 수, 영상 정보만)
- 할당량: 검색 1회 100단위, 댓글 1페이지 1단위. 하루 기본 10,000단위
"""
import csv
import sys
import json
import os
import re
import time
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "yt_comments.csv")
VIDEOS = os.path.join(ROOT, "data", "yt_videos.csv")
API = "https://www.googleapis.com/youtube/v3/"

QUERIES = ["웃긴 동물 쇼츠", "고양이 웃긴 쇼츠", "강아지 웃긴 쇼츠", "동물 짤 쇼츠", "웃긴 영상 쇼츠"]
QUERIES_2 = ["예능 레전드 쇼츠", "밈 쇼츠", "웃긴 짤 모음", "제목학원", "동물 더빙 쇼츠", "웃긴 댓글 모음",
             "대학생 공감 쇼츠", "직장인 공감 쇼츠", "자취 공감 쇼츠", "연말 공감 쇼츠", "겨울 공감 쇼츠",
             "고양이 밈", "강아지 밈", "릴스 밈 모음", "숏박스", "피식대학 쇼츠"]
PUBLISHED_AFTER = "2026-06-01T00:00:00Z"
VIDEOS_PER_QUERY = 10
COMMENTS_PER_VIDEO = 50
HANGUL = re.compile(r"[가-힣]")


def load_key():
    with open(os.path.join(ROOT, ".env"), encoding="utf-8") as f:
        for line in f:
            if line.startswith("YOUTUBE_API_KEY="):
                return line.strip().split("=", 1)[1]
    raise SystemExit("YOUTUBE_API_KEY가 .env에 없음")


def call(endpoint, **params):
    url = API + endpoint + "?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(url, timeout=30) as r:
        return json.load(r)


def main():
    key = load_key()
    queries = sys.argv[1:] or QUERIES_2
    old = []
    if os.path.exists(OUT):
        with open(OUT, encoding="utf-8-sig") as f:
            old = list(csv.DictReader(f))
    seen_videos = {r["video_id"] for r in old}
    seen_comments = {(r["video_id"], r["comment"]) for r in old}
    rows, vids = [], []
    for q in queries:
        res = call("search", key=key, part="snippet", q=q, type="video", videoDuration="short",
                   regionCode="KR", relevanceLanguage="ko", order="viewCount",
                   publishedAfter=PUBLISHED_AFTER, maxResults=VIDEOS_PER_QUERY)
        ids = [it["id"]["videoId"] for it in res.get("items", []) if it["id"]["videoId"] not in seen_videos]
        seen_videos.update(ids)
        if not ids:
            continue
        stats = call("videos", key=key, part="snippet,statistics", id=",".join(ids))
        for v in stats.get("items", []):
            vid = v["id"]
            title = v["snippet"]["title"]
            views = v["statistics"].get("viewCount", "")
            vids.append({"query": q, "video_id": vid, "title": title, "views": views,
                         "likes": v["statistics"].get("likeCount", ""), "comments": v["statistics"].get("commentCount", ""),
                         "published": v["snippet"].get("publishedAt", "")[:10],
                         "tags": "|".join(v["snippet"].get("tags", [])[:15])})
            try:
                ct = call("commentThreads", key=key, part="snippet", videoId=vid, order="relevance",
                          maxResults=COMMENTS_PER_VIDEO, textFormat="plainText")
            except Exception as e:  # 댓글 막힌 영상
                print(f"[skip comments] {vid}: {e}")
                continue
            for c in ct.get("items", []):
                s = c["snippet"]["topLevelComment"]["snippet"]
                text = s["textDisplay"].replace("\n", " ").strip()
                if not HANGUL.search(text) or len(text) > 120 or (vid, text) in seen_comments:
                    continue
                seen_comments.add((vid, text))
                rows.append({
                    "query": q, "video_id": vid, "video_title": title, "views": views,
                    "comment": text, "likes": s.get("likeCount", 0),
                    "replies": c["snippet"].get("totalReplyCount", 0),
                    "published": s.get("publishedAt", "")[:10],
                })
        print(f"{q}: 영상 {len(ids)}개, 누적 댓글 {len(rows)}")
        time.sleep(0.5)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    allrows = old + rows
    with open(OUT, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["query", "video_id", "video_title", "views", "comment", "likes", "replies", "published"])
        w.writeheader()
        w.writerows(allrows)
    new_file = not os.path.exists(VIDEOS)
    with open(VIDEOS, "a", newline="", encoding="utf-8-sig" if new_file else "utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["query", "video_id", "title", "views", "likes", "comments", "published", "tags"])
        if new_file:
            w.writeheader()
        w.writerows(vids)
    print(f"댓글 +{len(rows)} (총 {len(allrows)}), 영상 +{len(vids)}")


if __name__ == "__main__":
    main()
