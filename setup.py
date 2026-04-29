"""
Setup script to initialize the database with sample complaint types.
Run this after migrations: python setup.py
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'complaint_system.settings')
django.setup()

from complaints.models import ComplaintType

# Sample complaint types
COMPLAINT_TYPES = [
    {
        'name': 'Cybercrime',
        'description': 'Online fraud, hacking, phishing, identity theft, cyber harassment',
        'department': 'Cyber Crime Cell / Cybercrime Police Station',
        'icon': 'shield-alt'
    },
    {
        'name': 'Consumer Complaint',
        'description': 'Defective products, unfair trade practices, billing issues, warranty violations',
        'department': 'Consumer Protection Authority / Consumer Court',
        'icon': 'shopping-cart'
    },
    {
        'name': 'Public Grievance',
        'description': 'Municipal issues, infrastructure problems, public services complaints',
        'department': 'Municipal Corporation / Local Administration',
        'icon': 'home'
    },
    {
        'name': 'Labor Issue',
        'description': 'Workplace harassment, wage disputes, working conditions, labor rights',
        'department': 'Labour Department / Factory Inspector',
        'icon': 'briefcase'
    },
    {
        'name': 'Environmental',
        'description': 'Pollution, environmental violations, waste management, conservation issues',
        'department': 'Environmental Protection Authority / Pollution Control Board',
        'icon': 'leaf'
    },
    {
        'name': 'Harassment',
        'description': 'Personal harassment, threats, stalking, abusive behavior',
        'department': 'Local Police Station',
        'icon': 'exclamation-circle'
    },
    {
        'name': 'Fraud',
        'description': 'Financial fraud, scams, cheating, embezzlement',
        'department': 'Fraud Investigation Department / Central Bureau of Investigation',
        'icon': 'exclamation-triangle'
    },
]

def setup_complaint_types():
    """Create initial complaint types."""
    print("Creating complaint types...")
    for ct_data in COMPLAINT_TYPES:
        ct, created = ComplaintType.objects.get_or_create(**ct_data)
        if created:
            print(f"✓ Created: {ct.name}")
        else:
            print(f"- Already exists: {ct.name}")
    print(f"\n✓ Setup complete! {ComplaintType.objects.count()} complaint types available.")

if __name__ == '__main__':
    setup_complaint_types()
