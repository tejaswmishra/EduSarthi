from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('scheduler_app', '0002_add_timetable_fk'),
    ]

    operations = [
        migrations.RunSQL(
            sql=(
                "ALTER TABLE scheduler_app_timetableentry DROP CONSTRAINT IF EXISTS scheduler_app_timetableentry_room_id_time_slot_id_key;"
            ),
            reverse_sql="",
        ),
        migrations.RunSQL(
            sql=(
                "DROP INDEX IF EXISTS scheduler_app_timetableentry_room_id_time_slot_id_key;"
            ),
            reverse_sql="",
        ),
    ]





