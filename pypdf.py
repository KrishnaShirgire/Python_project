# # *******PyPDF2 MODULE*********
# # pypdf is package process operation on pdfs
# # first you have install PyPDF2 package

# from PyPDF2 import * # import all functions from the PyPdf2 pacjage

# r=r"C:\Users\Asus\Documents\test1.pdf" # path of a pdf

# # 1. PdfReader(path) -> used read and extract content from the pdf
# reader = PdfReader(r) # data store in the reader
# print(reader)

# # 2. len(reader.pages) -> used to know the number pages in the pdf
# num_pages=len(reader.pages)
# print(num_pages)

# # 3.reader.metadata -> return the producer/title/author/subject/keywords of the pdf
# info=reader.metadata
# print(info)

# # 4. reader.pages[index] -> give access of the pages by index
# page=reader.pages[0]
# # print(page)


# # ** .PdfWriter() -> This is used to create a writer object to write PDF content to a new PDF.
# writer=PdfWriter(r)

# # 1. writer.add_page(page_object) -> This method is used to add a page to the writer. It accepts a page object or a page index.
# # writer.add_page()

# # 2. writer.add_blank_page(dimensions) -> add a blank page in the pdf
# writer.add_blank_page(300, 400)
