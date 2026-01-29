# Medical Report Analyzer

A web application that analyzes medical reports and extracts important information like symptoms, medications, and vital signs.

## How to Install and Run

1. Clone this repository or download the files
2. Install required libraries:
pip install -r requirements.txt

3. Run the application:
streamlit run app.py


4. Open your web browser and go to: http://localhost:8501

## How to Use

1. Paste a medical report in the text box
2. Click "Analyze Report" button
3. View the extracted information:
   - Symptoms found
   - Medications detected  
   - Vital signs (blood pressure, temperature)
4. Download the analysis as text or PDF
5. Save reports for later reference

## Features

- Extract symptoms from medical text
- Identify medications and dosages
- Detect vital signs (blood pressure, temperature, heart rate)
- Generate patient-friendly summaries
- Download reports in text or PDF format
- Save multiple reports

## Technologies Used

- Python
- Streamlit (for web interface)
- Pandas (for data handling)
- NLTK (for text processing)
- FPDF (for PDF generation)

## Project Files

- `app.py` - Main application code
- `requirements.txt` - Required Python libraries
- `README.md` - This documentation file

## Important Note

This tool is for educational and informational purposes only. It does not provide medical advice, diagnosis, or treatment. Always consult with healthcare professionals for medical concerns.

## Sample Medical Report to Test
Patient presents with headache and fever for 3 days.
Blood pressure is 140/90 mmHg, temperature 101.5F.
Prescribed ibuprofen 400mg tablet twice daily.
Follow up in 1 week if symptoms persist.


## Author

Naveen Praveen