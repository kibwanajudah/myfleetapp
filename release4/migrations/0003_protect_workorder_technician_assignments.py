import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("release4", "0002_workordertechnicianassignment")]

    operations = [
        migrations.AlterField(
            model_name="workordertechnicianassignment",
            name="work_order",
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.PROTECT,
                related_name="technician_assignments",
                to="fleet.workorder",
            ),
        ),
    ]
