FROM python:3.9
LABEL maintainer="Nicolas RUSSO <nicolasrusso291@gmail.com>"
LABEL description="Development Environment for Quarev PDF Extractor Project (AMD64)"
LABEL platform="linux/amd64"


ADD pdf_fields_extractor.py /app

RUN apt-get update && apt-get install -y mc poppler-utils
RUN pip install --upgrade pip
RUN pip install -q -U google-generativeai
RUN pip install pytesseract
RUN pip install PyPDF2
RUN pip install pdf2image
RUN pip install ipython

WORKDIR /usr/app

CMD ["/bin/bash"]
#CMD python pdf_fields_extractor.py --source /usr/app/muestras/2000004029374696.pdf