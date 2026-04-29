"""
File handling utilities for downloading complaints.
Supports PDF and text file generation.
"""
from io import BytesIO
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from datetime import datetime


class FileGenerator:
    """Generate download files for complaints."""
    
    @staticmethod
    def generate_txt_file(complaint_data):
        """
        Generate a text file from complaint data.
        
        Args:
            complaint_data (dict): Complaint information
            
        Returns:
            BytesIO: Text file content
        """
        content = complaint_data['complaint_letter']
        
        # Create BytesIO object
        file_obj = BytesIO()
        file_obj.write(content.encode('utf-8'))
        file_obj.seek(0)
        
        return file_obj
    
    @staticmethod
    def generate_pdf_file(complaint_data):
        """
        Generate a PDF file from complaint data using ReportLab.
        
        Args:
            complaint_data (dict): Complaint information
            
        Returns:
            BytesIO: PDF file content
        """
        buffer = BytesIO()
        
        # Create PDF document
        doc = SimpleDocTemplate(
            buffer,
            pagesize=A4,
            rightMargin=0.75*inch,
            leftMargin=0.75*inch,
            topMargin=0.75*inch,
            bottomMargin=0.75*inch,
        )
        
        # Container for PDF elements
        elements = []
        
        # Define styles
        styles = getSampleStyleSheet()
        
        # Title style
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=14,
            textColor='#000000',
            spaceAfter=12,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold',
        )
        
        # Body style
        body_style = ParagraphStyle(
            'CustomBody',
            parent=styles['BodyText'],
            fontSize=11,
            textColor='#000000',
            spaceAfter=6,
            alignment=TA_JUSTIFY,
            fontName='Helvetica',
        )
        
        # Parse complaint letter and add to PDF
        letter_text = complaint_data['complaint_letter']
        lines = letter_text.split('\n')
        
        # Add title
        elements.append(Paragraph("FORMAL LETTER OF COMPLAINT", title_style))
        elements.append(Spacer(1, 0.2*inch))
        
        # Add content
        for line in lines:
            if line.strip():
                if line.strip().isupper() and len(line.strip()) < 100:
                    elements.append(Paragraph(line.strip(), title_style))
                else:
                    elements.append(Paragraph(line.strip(), body_style))
            else:
                elements.append(Spacer(1, 0.1*inch))
        
        # Add metadata
        elements.append(Spacer(1, 0.3*inch))
        metadata = f"<b>Generated on:</b> {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}<br/>"
        if 'suggested_department' in complaint_data:
            metadata += f"<b>Suggested Department:</b> {complaint_data['suggested_department']}"
        elements.append(Paragraph(metadata, body_style))
        
        # Build PDF
        doc.build(elements)
        
        buffer.seek(0)
        return buffer


class FilenameGenerator:
    """Generate appropriate filenames for downloaded files."""
    
    @staticmethod
    def get_complaint_filename(complaint_type='complaint', extension='txt'):
        """
        Generate a filename for the complaint file.
        
        Args:
            complaint_type (str): Type of complaint
            extension (str): File extension (txt or pdf)
            
        Returns:
            str: Formatted filename
        """
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        clean_type = complaint_type.replace(' ', '_').lower()
        return f"complaint_{clean_type}_{timestamp}.{extension}"
