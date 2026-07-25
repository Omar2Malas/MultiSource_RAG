from langchain_text_splitters import RecursiveCharacterTextSplitter

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size = 500,
    chunk_overlap = 150 ,
    length_function = len 
) # this will split the text of each document into chunks of 500 characters with an overlap of 150 characters between chunks

