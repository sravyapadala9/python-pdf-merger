from PyPDF2 import PdfMerger

merger = PdfMerger()

n = int(input("Enter number of PDF files: "))

for i in range(n):
    pdf = input(f"Enter PDF file {i+1}: ")
    merger.append(pdf)

output = input("Enter output PDF name: ")

merger.write(output + ".pdf")
merger.close()

print("PDFs merged successfully!")