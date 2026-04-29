"""
Complaint generation utilities using template-based NLP.
Converts user input into formal complaint letters.
"""
from datetime import datetime


class ComplaintGenerator:
    """
    Generates formal complaint letters from user input.
    Uses template-based approach with natural language formatting.
    """
    
    FORMAL_HEADER = """
FORMAL LETTER OF COMPLAINT
{date}

To the Concerned Authority,
{department}
{address}

Subject: {subject}

"""
    
    FORMAL_BODY_TEMPLATE = """
Dear Sir/Madam,

RE: {title}

I am writing to lodge a formal complaint regarding the following matter:

{description}

Details of the Incident:
• Date of Incident: {incident_date}
• Location: {incident_location}
• Complainant Name: {name}
• Contact Email: {email}
• Contact Phone: {phone}

I respectfully request that you:
1. Investigate the matter thoroughly
2. Take appropriate action as per the applicable laws
3. Provide a resolution within a reasonable timeframe
4. Acknowledge receipt of this complaint

I have provided all relevant details and am willing to furnish any additional information if required.

Looking forward to your prompt response and action.

Yours faithfully,

{name}
Email: {email}
Phone: {phone}
Address: {address}

Date: {date}
"""
    
    DEPARTMENT_SUGGESTIONS = {
        'cybercrime': {
            'department': 'Cyber Crime Cell / Cybercrime Police Station',
            'address': 'National Cyber Crime Portal\nMinistry of Home Affairs, New Delhi',
            'contact': 'https://www.cybercrime.gov.in'
        },
        'consumer': {
            'department': 'Consumer Protection Authority / Consumer Court',
            'address': 'District Consumer Disputes Redressal Commission',
            'contact': 'State-specific consumer protection office'
        },
        'public_grievance': {
            'department': 'Municipal Corporation / Local Administration',
            'address': 'Municipal Corporation Office',
            'contact': 'Local grievance redressal cell'
        },
        'labor': {
            'department': 'Labour Department / Factory Inspector',
            'address': 'Department of Labour and Employment',
            'contact': 'State Labour Commissioner'
        },
        'environmental': {
            'department': 'Environmental Protection Authority / Pollution Control Board',
            'address': 'State Pollution Control Board',
            'contact': 'Environmental grievance cell'
        },
        'harassment': {
            'department': 'Local Police Station',
            'address': 'Police Station (Jurisdiction)',
            'contact': 'Emergency: 100'
        },
        'fraud': {
            'department': 'Fraud Investigation Department / Police',
            'address': 'Central Bureau of Investigation',
            'contact': 'Anti-Fraud Cell'
        },
        'other': {
            'department': 'Relevant Authority',
            'address': 'To be determined',
            'contact': 'Local authority'
        }
    }
    
    @classmethod
    def generate_complaint(cls, user_data):
        """
        Generate a formal complaint letter from user input.
        
        Args:
            user_data (dict): Dictionary containing:
                - name: Complainant name
                - email: Email address
                - phone: Phone number
                - address: Postal address
                - complaint_type: Type of complaint
                - title: Title of complaint
                - description: Detailed description
                - incident_date: Date of incident
                - incident_location: Location of incident
        
        Returns:
            dict: Contains 'complaint_letter' and 'suggested_department'
        """
        
        # Enhance description with formal language
        formal_description = cls._enhance_description(user_data['description'])
        
        # Format the complaint letter
        complaint_letter = cls.FORMAL_BODY_TEMPLATE.format(
            title=user_data.get('title', 'Complaint'),
            description=formal_description,
            incident_date=user_data.get('incident_date', ''),
            incident_location=user_data.get('incident_location', ''),
            name=user_data.get('name', 'Complainant'),
            email=user_data.get('email', ''),
            phone=user_data.get('phone', 'N/A'),
            address=user_data.get('address', 'Address not provided'),
            date=datetime.now().strftime('%d-%m-%Y'),
        )
        
        # Get department suggestion
        complaint_type = user_data.get('complaint_type', 'other').lower()
        department_info = cls.DEPARTMENT_SUGGESTIONS.get(complaint_type, cls.DEPARTMENT_SUGGESTIONS['other'])
        
        # Add header with department
        header = cls.FORMAL_HEADER.format(
            date=datetime.now().strftime('%d-%m-%Y'),
            department=department_info['department'],
            address=department_info['address'],
            subject=user_data.get('title', 'Complaint')
        )
        
        full_complaint = header + complaint_letter
        
        return {
            'complaint_letter': full_complaint,
            'suggested_department': department_info['department'],
            'department_address': department_info['address'],
            'department_contact': department_info['contact']
        }
    
    @staticmethod
    def _enhance_description(description):
        """
        Enhance user description with formal language.
        
        Args:
            description (str): Original user description
            
        Returns:
            str: Enhanced, more formal description
        """
        # Replace common casual phrases with formal ones
        replacements = {
            "i was": "I was",
            "i am": "I am",
            "i have": "I have",
            "i got": "I received",
            "they did": "It was",
            "it was bad": "it was unsatisfactory",
            "it was awful": "it was unacceptable",
            "really": "indeed",
            "very": "extremely",
            "a lot": "considerable",
        }
        
        formal_description = description
        for casual, formal in replacements.items():
            formal_description = formal_description.replace(casual, formal)
        
        # Ensure it ends with a period
        if not formal_description.rstrip().endswith(('.', '!', '?')):
            formal_description += '.'
        
        return formal_description
    
    @staticmethod
    def get_suggestion_for_type(complaint_type):
        """
        Get department suggestion for a specific complaint type.
        
        Args:
            complaint_type (str): Type of complaint
            
        Returns:
            dict: Department information
        """
        return ComplaintGenerator.DEPARTMENT_SUGGESTIONS.get(
            complaint_type.lower(),
            ComplaintGenerator.DEPARTMENT_SUGGESTIONS['other']
        )
