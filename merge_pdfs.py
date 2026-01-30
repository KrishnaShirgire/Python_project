# this is a code to merge two pdfs
import PyPDF2
merger = PyPDF2.PdfMerger()
a=r"C:\Users\Asus\Documents\test2.pdf"
b=r"C:\Users\Asus\Documents\test1.pdf"
pdfs=[b,a]
for pdf in pdfs:
    merger.append(pdf)

merger.write("merger_output.pdf")
merger.close()