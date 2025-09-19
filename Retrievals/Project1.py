from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv
# from youtube_transcript_api import YouTubeTranscriptApi
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import PromptTemplate

load_dotenv()

from youtube_transcript_api._api import YouTubeTranscriptApi

video_id = "WOyZid8OkkI"

try:
    transcripts = YouTubeTranscriptApi.list_transcripts(video_id)
    en_transcript = transcripts.find_transcript(['en'])
    transcript_list = en_transcript.fetch()
    transcript = " ".join(chunk["text"] for chunk in transcript_list)
    print("Transcript fetched successfully!")
except Exception as e:
    print(f"❌ An error occurred: {e}")



