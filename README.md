# Invoice fields extractor

Run docker
```
 docker run -p 5556:5555 -it -v /mnt/c/Users/nicol/Desktop/Eynes/IA/Facturas/invoice-fields-extractor/:/usr/app  nicorusso291/pdf-extractor-builder-amd64  
```

Run into docker
```
docker run -p 5556:5555 -it -v /mnt/c/Users/nicol/Desktop/Eynes/IA/Facturas/invoice-fields-extractor/:/usr/app  nicorusso291/pdf-extractor-builder /bin/bash -c "python pdf_fields_extractor.py --source /usr/app/muestras/2000004029374696.pdf"
 python pdf_fields_extractor.py --source /usr/app/muestras/2000004029374696.pdf
```
Run docker and execute
```
docker run -p 5556:5555 -it -v /mnt/c/Users/nicol/Desktop/Eynes/IA/Facturas/invoice-fields-extractor/:/usr/app  nicorusso291/pdf-extractor-builder /bin/bash -c "python pdf_fields_extractor.py --source /usr/app/muestras/2000004029374696.pdf"
```

