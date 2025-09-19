from langchain.text_splitter import CharacterTextSplitter

from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader('Somay_lal_cv.pdf')

text = """The Indian Premier League (IPL) is one of the most popular and entertaining cricket tournaments in the world. It started in 2008 and is played in the T20 format, which makes the matches short, exciting, and fast-paced. The IPL features teams that represent different cities and states of India, such as Mumbai Indians, Chennai Super Kings, Kolkata Knight Riders, and Royal Challengers Bengaluru. Players from all over the world take part, making it a mix of international and Indian cricket talent. The tournament is known for its thrilling matches, star players, cheerleaders, and massive fan following. Apart from cricket, it has also become a festival of entertainment with music, glamour, and celebrity involvement. Every season, fans eagerly wait to watch their favorite players and teams compete for the trophy, making IPL not just a sporting event but a celebration of cricket."""

docs = loader.load()

splitter = CharacterTextSplitter(
    chunk_size = 100,
    chunk_overlap = 0,
    separator=''
)

result = splitter.split_text(text);

result1 = splitter.split_documents(docs)

print(result1);