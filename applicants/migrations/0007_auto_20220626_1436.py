from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
#        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ('applicants', '0006_secondaryqualification'),
    ]

    operations = [
        migrations.CreateModel(
            name='SecondaryQualification',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('year', models.CharField(blank=True, max_length=200, null=True, verbose_name='Completion Year, eg. 2019,2020')),
                ('secondary_school', models.CharField(blank=True, max_length=300, null=True, verbose_name='Secondary/High school?')),
                ('grade', models.CharField(blank=True, max_length=200, null=True, verbose_name='Grade')),
                ('certificate_number', models.CharField(max_length=500, verbose_name='Certificate Serial Number')),
                ('date_submitted', models.DateTimeField(auto_now_add=True, null=True)),
                ('applicant', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL)),
                ('vacancy', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, to='applicants.vacancy')),
            ],
        ),
    ]

