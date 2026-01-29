# app.py - Medical Report Analyzer with PDF Export
import streamlit as st
import re
import pandas as pd
from datetime import datetime

# Page setup
st.set_page_config(page_title="Medical Analyzer", page_icon="🏥")

st.title("Medical Report Analyzer")
st.write("Paste a medical report below to analyze it")

# Initialize session state
if 'reports' not in st.session_state:
    st.session_state.reports = []
if 'medical_text' not in st.session_state:
    st.session_state.medical_text = ""
if 'analysis_done' not in st.session_state:
    st.session_state.analysis_done = False

# Input area - using session state to preserve text
medical_text = st.text_area(
    "Enter Medical Report:",
    height=200,
    placeholder="Example: Patient has headache and fever for 3 days. Blood pressure 120/80. Prescribed ibuprofen...",
    value=st.session_state.medical_text
)

# Sidebar for additional features
with st.sidebar:
    st.header("Features")
    save_report = st.checkbox("Save this analysis")
    show_details = st.checkbox("Show detailed analysis", value=True)
    
    if st.session_state.reports:
        st.header("Saved Reports")
        for i, report in enumerate(st.session_state.reports[:5]):
            st.write(f"{i+1}. {report['date']} - {report['symptoms_count']} symptoms")

# Enhanced symptom detection
symptom_keywords = {
    "Headache": ["headache", "migraine", "cephalalgia"],
    "Fever": ["fever", "pyrexia", "temperature"],
    "Cough": ["cough", "coughing", "tussis"],
    "Pain": ["pain", "ache", "sore", "tenderness"],
    "Nausea": ["nausea", "queasy", "sick to stomach"],
    "Fatigue": ["fatigue", "tired", "exhaustion", "lethargy"],
    "Dizziness": ["dizziness", "vertigo", "lightheaded"],
    "Shortness of breath": ["shortness of breath", "dyspnea", "breathless"],
    "Chest pain": ["chest pain", "angina", "thoracic pain"],
    "Abdominal pain": ["abdominal pain", "stomach pain", "belly ache"],
    "Joint pain": ["joint pain", "arthralgia", "arthritis"],
    "Back pain": ["back pain", "lumbar pain", "spinal pain"],
    "Rash": ["rash", "eruption", "skin lesion"],
    "Swelling": ["swelling", "edema", "inflammation"],
    "Bleeding": ["bleeding", "hemorrhage", "blood loss"]
}

# Medication patterns
medication_patterns = [
    r'\b\d+\s*mg\b',
    r'\b\d+\s*g\b',
    r'\b\d+\s*ml\b',
    r'\b\d+\s*tablet\b',
    r'\b\d+\s*capsule\b',
    r'\b\d+\s*injection\b',
    r'\b\d+\s*times\s*(a|per)\s*day\b',
    r'\b\d+\s*daily\b',
    r'\b\d+\s*weekly\b'
]

common_medications = [
    "ibuprofen", "aspirin", "paracetamol", "acetaminophen", "penicillin",
    "amoxicillin", "insulin", "metformin", "atorvastatin", "lisinopril",
    "amlodipine", "omeprazole", "levothyroxine", "albuterol", "prednisone"
]

# Analyze button
if st.button("Analyze Report"):
    if medical_text.strip():
        # Save text to session state
        st.session_state.medical_text = medical_text
        st.session_state.analysis_done = True
        
        # Store analysis results
        text_lower = medical_text.lower()
        
        # 1. Enhanced symptom detection
        detected_symptoms = []
        for symptom, keywords in symptom_keywords.items():
            for keyword in keywords:
                if keyword in text_lower:
                    detected_symptoms.append(symptom)
                    break
        
        detected_symptoms = list(dict.fromkeys(detected_symptoms))
        st.session_state.detected_symptoms = detected_symptoms
        
        # 2. Enhanced medication detection
        all_medications = []
        for pattern in medication_patterns:
            matches = re.findall(pattern, text_lower, re.IGNORECASE)
            all_medications.extend(matches)
        
        for med in common_medications:
            if med in text_lower:
                all_medications.append(med.title())
        
        st.session_state.all_medications = list(set(all_medications))
        
        # 3. Find vital signs
        bp_matches = re.findall(r'\b\d{2,3}/\d{2,3}\b', medical_text)
        temp_matches = re.findall(r'\b\d+\.?\d*\s*°[CFcf]\b', medical_text)
        hr_matches = re.findall(r'\b\d+\s*bpm\b', medical_text, re.IGNORECASE)
        
        st.session_state.bp_matches = bp_matches
        st.session_state.temp_matches = temp_matches
        st.session_state.hr_matches = hr_matches
        
        # 4. Generate summary
        summary_parts = []
        if detected_symptoms:
            if len(detected_symptoms) > 5:
                summary_parts.append(f"{len(detected_symptoms)} symptoms including {', '.join(detected_symptoms[:3])}")
            else:
                summary_parts.append(f"symptoms: {', '.join(detected_symptoms)}")
        
        if all_medications:
            summary_parts.append(f"medications: {', '.join(list(set(all_medications))[:3])}")
        
        if bp_matches:
            summary_parts.append(f"blood pressure: {bp_matches[0]}")
        
        summary_text = "The report indicates " + ", ".join(summary_parts) + "."
        st.session_state.summary_text = summary_text
        
        # Force rerun to show results
        st.rerun()

# Display analysis results if available
if st.session_state.analysis_done and st.session_state.medical_text:
    st.subheader("Analysis Results")
    
    if st.session_state.detected_symptoms:
        st.write("**Detected Symptoms:**")
        cols = st.columns(3)
        for i, symptom in enumerate(st.session_state.detected_symptoms):
            cols[i % 3].write(f"• {symptom}")
    
    if st.session_state.all_medications:
        st.write("**Medications/Dosages Found:**")
        for med in st.session_state.all_medications:
            st.write(f"- {med}")
    
    st.write("**Vital Signs:**")
    if st.session_state.bp_matches:
        st.write(f"Blood Pressure: {', '.join(st.session_state.bp_matches)}")
    if st.session_state.temp_matches:
        st.write(f"Temperature: {', '.join(st.session_state.temp_matches)}")
    if st.session_state.hr_matches:
        st.write(f"Heart Rate: {', '.join(st.session_state.hr_matches)}")
    
    st.subheader("Comprehensive Summary")
    st.write(st.session_state.summary_text)
    
    # 5. Save report if requested
    if save_report:
        report_data = {
            'date': datetime.now().strftime("%Y-%m-%d %H:%M"),
            'text': st.session_state.medical_text[:100] + "...",
            'symptoms': st.session_state.detected_symptoms,
            'symptoms_count': len(st.session_state.detected_symptoms),
            'medications': st.session_state.all_medications,
            'summary': st.session_state.summary_text
        }
        st.session_state.reports.append(report_data)
        st.success(f"Report saved! Total saved: {len(st.session_state.reports)}")
    
    # 6. Download options
    st.subheader("Download Options")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Text Download
        if st.button("Download as Text File"):
            download_content = f"""
MEDICAL REPORT ANALYSIS
Date: {datetime.now().strftime("%Y-%m-%d %H:%M")}

SYMPTOMS:
{chr(10).join(['• ' + s for s in st.session_state.detected_symptoms]) if st.session_state.detected_symptoms else 'No symptoms detected'}

MEDICATIONS:
{chr(10).join(['• ' + m for m in st.session_state.all_medications]) if st.session_state.all_medications else 'No medications found'}

VITAL SIGNS:
Blood Pressure: {st.session_state.bp_matches[0] if st.session_state.bp_matches else 'Not found'}
Temperature: {st.session_state.temp_matches[0] if st.session_state.temp_matches else 'Not found'}
Heart Rate: {st.session_state.hr_matches[0] if st.session_state.hr_matches else 'Not found'}

SUMMARY:
{st.session_state.summary_text}

---
Generated by Medical Report Analyzer
For educational purposes only.
            """
            
            st.download_button(
                label="Click to Download Text File",
                data=download_content,
                file_name=f"medical_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                mime="text/plain"
            )
    
    with col2:
        # PDF Download - SIMPLE WORKING VERSION
        if st.button("Generate PDF Report"):
            try:
                from fpdf import FPDF
                
                pdf = FPDF()
                pdf.add_page()
                pdf.set_font("Arial", size=12)
                
                # Title
                pdf.cell(200, 10, txt="MEDICAL REPORT ANALYSIS", ln=1, align='C')
                
                # Date
                pdf.cell(200, 10, txt=f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}", ln=1)
                pdf.ln(10)
                
                # Symptoms
                pdf.cell(200, 10, txt="SYMPTOMS:", ln=1)
                if st.session_state.detected_symptoms:
                    for symptom in st.session_state.detected_symptoms:
                        pdf.cell(200, 10, txt=f"- {symptom}", ln=1)
                else:
                    pdf.cell(200, 10, txt="No symptoms detected", ln=1)
                pdf.ln(5)
                
                # Medications
                pdf.cell(200, 10, txt="MEDICATIONS:", ln=1)
                if st.session_state.all_medications:
                    for med in st.session_state.all_medications:
                        pdf.cell(200, 10, txt=f"- {med}", ln=1)
                else:
                    pdf.cell(200, 10, txt="No medications found", ln=1)
                pdf.ln(5)
                
                # Vital Signs
                pdf.cell(200, 10, txt="VITAL SIGNS:", ln=1)
                if st.session_state.bp_matches:
                    pdf.cell(200, 10, txt=f"Blood Pressure: {st.session_state.bp_matches[0]}", ln=1)
                if st.session_state.temp_matches:
                    pdf.cell(200, 10, txt=f"Temperature: {st.session_state.temp_matches[0]}", ln=1)
                if st.session_state.hr_matches:
                    pdf.cell(200, 10, txt=f"Heart Rate: {st.session_state.hr_matches[0]}", ln=1)
                pdf.ln(5)
                
                # Summary
                pdf.cell(200, 10, txt="SUMMARY:", ln=1)
                pdf.multi_cell(0, 10, txt=st.session_state.summary_text)
                pdf.ln(10)
                
                # Footer
                pdf.cell(200, 10, txt="Generated by Medical Report Analyzer", ln=1)
                pdf.cell(200, 10, txt="For educational purposes only", ln=1)
                
                # Create PDF bytes (use latin-1 with error ignore)
                pdf_output = pdf.output(dest='S')
                pdf_bytes = pdf_output.encode('latin-1', errors='ignore')
                
                # Download button
                st.download_button(
                    label="Click to Download PDF",
                    data=pdf_bytes,
                    file_name=f"medical_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf",
                    mime="application/pdf"
                )
                
                st.success("PDF generated successfully!")
                
            except Exception as e:
                st.error(f"Error: {str(e)}")
                st.info("Make sure fpdf is installed: pip install fpdf")
    
    # 7. Show statistics
    if show_details:
        with st.expander("Detailed Statistics"):
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Symptoms Found", len(st.session_state.detected_symptoms))
            with col2:
                st.metric("Medications Found", len(st.session_state.all_medications))
            with col3:
                st.metric("Report Length", f"{len(st.session_state.medical_text)} chars")
            
            # Word frequency
            words = re.findall(r'\b\w+\b', st.session_state.medical_text.lower())
            common_words = pd.Series(words).value_counts().head(10)
            st.write("Most Common Words:")
            st.write(common_words)

elif not medical_text.strip():
    st.info("Enter a medical report above and click 'Analyze Report'")

# Disclaimer
st.markdown("---")
st.warning("Disclaimer: This tool is for educational and informational purposes only. It does not provide medical advice, diagnosis, or treatment. Always consult with healthcare professionals for medical concerns.")