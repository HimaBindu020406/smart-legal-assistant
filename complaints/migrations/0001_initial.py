"""
Initial migration for complaints app
"""
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('auth', '0012_alter_user_first_name_max_length'),
    ]

    operations = [
        migrations.CreateModel(
            name='ComplaintType',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=100, unique=True)),
                ('description', models.TextField(blank=True)),
                ('department', models.CharField(help_text='Suggested department for this complaint type', max_length=150)),
                ('icon', models.CharField(default='info', help_text='Font Awesome icon name', max_length=50)),
            ],
            options={
                'ordering': ['name'],
            },
        ),
        migrations.CreateModel(
            name='Complaint',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('user_name', models.CharField(help_text='Full name of the complainant', max_length=200)),
                ('user_email', models.EmailField(max_length=254)),
                ('user_phone', models.CharField(blank=True, max_length=20)),
                ('user_address', models.TextField(blank=True)),
                ('title', models.CharField(help_text='Brief title of the complaint', max_length=300)),
                ('description', models.TextField(help_text='Detailed description of the issue')),
                ('incident_date', models.DateField(help_text='Date when the incident occurred')),
                ('incident_location', models.CharField(help_text='Location of the incident', max_length=300)),
                ('generated_complaint', models.TextField(blank=True, help_text='AI-generated formal complaint letter')),
                ('suggested_department', models.CharField(blank=True, max_length=150)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('status', models.CharField(choices=[('draft', 'Draft'), ('generated', 'Generated'), ('submitted', 'Submitted'), ('closed', 'Closed')], default='draft', max_length=20)),
                ('complaint_type', models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, to='complaints.complainttype')),
                ('user', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name='complaints', to='auth.user')),
            ],
            options={
                'verbose_name_plural': 'Complaints',
                'ordering': ['-created_at'],
            },
        ),
        migrations.CreateModel(
            name='ComplaintTemplate',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('template_text', models.TextField(help_text='Template with placeholders like {name}, {issue}, {date}')),
                ('language', models.CharField(choices=[('en', 'English'), ('hi', 'Hindi'), ('es', 'Spanish')], default='en', max_length=10)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('complaint_type', models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name='template', to='complaints.complainttype')),
            ],
            options={
                'unique_together': {('complaint_type', 'language')},
            },
        ),
        migrations.CreateModel(
            name='SubmittedComplaint',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('submitted_date', models.DateTimeField(auto_now_add=True)),
                ('submitted_to_email', models.EmailField(max_length=254)),
                ('recipient_department', models.CharField(max_length=150)),
                ('submission_method', models.CharField(choices=[('email', 'Email'), ('download', 'Download'), ('print', 'Print')], max_length=20)),
                ('reference_id', models.CharField(max_length=100, unique=True)),
                ('acknowledgment_received', models.BooleanField(default=False)),
                ('complaint', models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name='submission', to='complaints.complaint')),
            ],
            options={
                'ordering': ['-submitted_date'],
            },
        ),
    ]
