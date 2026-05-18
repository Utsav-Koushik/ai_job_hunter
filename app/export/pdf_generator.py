"""PDF generation for itineraries."""
from io import BytesIO
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib import colors
from app.trips.models import Trip


class PDFGenerator:
    """PDF generator for trip itineraries."""
    
    @staticmethod
    def generate_trip_pdf(trip: Trip) -> BytesIO:
        """Generate PDF for trip itinerary."""
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=letter)
        elements = []
        styles = getSampleStyleSheet()
        
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#1f4788'),
            spaceAfter=30
        )
        
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=14,
            textColor=colors.HexColor('#2f5aa0'),
            spaceBefore=12,
            spaceAfter=6
        )
        
        title = Paragraph(f"Trip to {trip.destination}", title_style)
        elements.append(title)
        elements.append(Spacer(1, 0.3*inch))
        
        if trip.itinerary:
            itinerary = trip.itinerary
            
            summary = Paragraph(f"<b>Summary:</b> {itinerary.get('summary', '')}", styles['Normal'])
            elements.append(summary)
            elements.append(Spacer(1, 0.2*inch))
            
            cost_info = f"<b>Total Estimated Cost:</b> ${itinerary.get('total_estimated_cost', 0):.2f}"
            elements.append(Paragraph(cost_info, styles['Normal']))
            elements.append(Spacer(1, 0.2*inch))
            
            for day in itinerary.get('days', []):
                day_heading = Paragraph(f"Day {day['day']}", heading_style)
                elements.append(day_heading)
                
                morning = Paragraph(f"<b>Morning:</b> {day.get('morning', '')}", styles['Normal'])
                elements.append(morning)
                
                afternoon = Paragraph(f"<b>Afternoon:</b> {day.get('afternoon', '')}", styles['Normal'])
                elements.append(afternoon)
                
                evening = Paragraph(f"<b>Evening:</b> {day.get('evening', '')}", styles['Normal'])
                elements.append(evening)
                
                cost = f"<b>Estimated Cost:</b> ${day.get('estimated_cost', 0):.2f}"
                elements.append(Paragraph(cost, styles['Normal']))
                elements.append(Spacer(1, 0.15*inch))
        
        doc.build(elements)
        buffer.seek(0)
        return buffer
