# LABEL maintainer="Nicolas RUSSO <nicolasrusso291@gmail.com>"
# LABEL description="Development Environment for Quarev PDF Extractor Project (AMD64)"
# LABEL platform="linux/amd64"
import json
import pathlib
import textwrap
import os
import argparse
import traceback

#import gdown
import google.generativeai as genai

from PyPDF2 import PdfReader
from pdf2image import convert_from_path, convert_from_bytes

from IPython.display import display, Image
from IPython.display import Markdown

def to_markdown(text):
  text = text.replace('•', '  *')
  return Markdown(textwrap.indent(text, '> ', predicate=lambda _: True))

def process_document(file):
    template = open('data_structure.txt', "r+", encoding='utf-8-sig')
    template = template.read()
    # Config Google Gemini API
    key = os.environ.get('GOOGLE_API_KEY')
    genai.configure(api_key=key)
    model = genai.GenerativeModel('gemini-pro-vision')
    # Process
    pdfFileObj = open(file, 'rb')
    reader = PdfReader(pdfFileObj)
    page = reader.pages[0]
    text = page.extract_text()
    img = convert_from_path(file)
    try:
        response = model.generate_content(["Extrae todos los datos e items de esta factura, donde en el encabezado aparecen los datos de la empresa emisora de la misma, en un archivo Json respetando el siguiente los siguientes campos" + template + "y consolidalo con" + text + ". Agregar un booleano que sea verdadero si la suma de los items es igual al importe total de la factura", img[0]], stream=True)
        response.resolve()
        # Extract the JSON part from the string
        json_part = response.text.split('```json\n', 1)[1].rsplit('\n```', 1)[0]
        # Convert the JSON string into a Python dictionary
        data = json.loads(json_part)
    except Exception as e:
        return {'ok': False, 'response': traceback.format_exc()}
    else:
        return {'ok': True, 'response': data}

if __name__ == "__main__":
    main()
