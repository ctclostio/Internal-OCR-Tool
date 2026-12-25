# Internal-OCR-Tool
The Internal OCR Tool is an open-source developed application aimed at transforming physical documents and images into editable and searchable digital formats. Designed with a focus on enhancing data security, reducing operational costs, and ensuring compliance with global data protection regulations, this tool addresses the limitations and privacy concerns associated with external OCR services.

Key Features:

    Data Security: Built with top-tier security measures to keep all processed data within the corporate network, mitigating risks related to data privacy and compliance.
    Cost Efficiency: Eliminates the need for expensive subscriptions to third-party OCR services by leveraging in-house technology, significantly reducing document digitization expenses.
    Customization: Tailored to meet specific corporate needs, the tool supports a range of document types and integrates seamlessly with existing document management and ERP systems.
    Compliance Ready: Ensures all data handling and processing comply with GDPR and other relevant data protection laws, maintaining full control over corporate data.

## Setup

The tool needs Python 3 with Tkinter, and two programs that `pip` does not install:

- [Tesseract](https://github.com/tesseract-ocr/tesseract), which reads the text
- [Poppler](https://poppler.freedesktop.org/), which turns PDF pages into images

Both must be on your `PATH`. Then install the Python packages:

```
pip install -r requirements.txt
```

## Usage

```
python Internal-OCR-Tool/main.py
```

Select a PDF, then press **Process PDF**. The window does not respond until every page is done. Each run saves one text file per page in a new folder named after the PDF, inside `extracted_text` in the folder you started the tool from.

Only PDF files can be opened, and Tesseract reads them as English.
