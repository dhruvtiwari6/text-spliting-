from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader("mypdf.pdf")
docs = loader.load()

text = """
Artificial intelligence has fundamentally transformed how we approach complex problem-solving across numerous industries. Machine learning algorithms now analyze vast datasets to identify patterns that would be impossible for humans to detect manually, enabling breakthroughs in fields ranging from medical diagnosis to climate modeling. Natural language processing systems can understand context, sentiment, and nuance in human communication, facilitating more sophisticated human-computer interactions. Computer vision technologies allow machines to interpret visual information with remarkable accuracy, supporting applications in autonomous vehicles, quality control systems, and accessibility tools. However, the rapid advancement of AI technologies also raises important questions about data privacy, algorithmic bias, and the need for transparent, explainable AI systems that can be trusted in critical decision-making processes. As these technologies continue to evolve, the focus shifts toward developing AI that is not only powerful and efficient but also ethical, fair, and aligned with human values and societal needs.
Is this the type of paragraph you were looking for? If you need something with a different focus, length, or style, let me know and I can adjust it accordingly.
"""

splitter = RecursiveCharacterTextSplitter(
    chunk_size = 2,
    chunk_overlap = 0,
)

chunks = splitter.split_text(text) 
print(chunks)