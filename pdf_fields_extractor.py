import json
import pathlib
import textwrap
import os
import argparse

#import gdown
import google.generativeai as genai

from PyPDF2 import PdfReader
from pdf2image import convert_from_path, convert_from_bytes

from IPython.display import display, Image
from IPython.display import Markdown

def to_markdown(text):
  text = text.replace('•', '  *')
  return Markdown(textwrap.indent(text, '> ', predicate=lambda _: True))

# Create the argument parser
parser = argparse.ArgumentParser(description='')

# Add the optional argument "--source" to change the detection origin
parser.add_argument('--source', help='Change the detection origin.')

# Obtain the arguments
args = parser.parse_args()

# Obtain the source (if any)
source = args.source

template = open('data_structure.txt', "r+", encoding='utf-8-sig')
template = template.read()

'''    
# Get the current directory

current_dir  = os.path.dirname(os.path.abspath(__file__))

# Get the parent directory of the script file
parent_dir = os.path.abspath(os.path.join(current_dir, os.pardir))
'''

# Select the correct source
if source:
    print(f'Source: {source}')
    # Open video from local 
    #cap = os.path.join(parent_dir, source)

#else:
#    print('Source: Insert source file')
#    break

# Config Google Gemini API
key = os.environ.get('GOOGLE_API_KEY')
genai.configure(api_key=key)
model = genai.GenerativeModel('gemini-pro-vision')

print("Processing")
pdfFileObj = open(source, 'rb')
reader = PdfReader(pdfFileObj)

# getting a specific page from the pdf file
page = reader.pages[0]

# extracting text from page
text = page.extract_text()

# Convert pdf file to png
img = convert_from_path(source)

response = model.generate_content(["Extrae todos los datos e items de esta factura, donde en el encabezado aparecen los datos de la empresa emisora de la misma, en un archivo Json respetando el siguiente los siguientes campos" + template + "y consolidalo con" + text + ". Agregar un booleano que sea verdadero si la suma de los items es igual al importe total de la factura", img[0]], stream=True)
response.resolve()

if not os.path.exists('json_outputs'):
  os.makedirs('json_outputs')

with open("json_outputs/output.json", "w") as outfile:
    outfile.write(response.text)

print("Completed, saved as: output.json")