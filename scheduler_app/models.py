from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=10, unique=True)
    
    def __str__(self):
        return f"{self.name} ({self.code})"
    
    class Meta:
        ordering = ['name']


class Teacher(models.Model):
    name = models.CharField(max_length=100)
    employee_id = models.CharField(max_length=20, unique=True)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=15, blank=True, null=True)
    
    def __str__(self):
        return f"{self.name} ({self.employee_id})"
    
    class Meta:
        ordering = ['name']


class Room(models.Model):
    name = models.CharField(max_length=50)
    capacity = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    room_type = models.CharField(max_length=20, choices=[
        ('lecture', 'Lecture Hall'),
        ('lab', 'Laboratory'),
        ('tutorial', 'Tutorial Room'),
        ('seminar', 'Seminar Room'),
    ], default='lecture')
    building = models.CharField(max_length=50, blank=True, null=True)
    
    def __str__(self):
        return f"{self.name} (Capacity: {self.capacity})"
    
    class Meta:
        ordering = ['name']


class Course(models.Model):
    name = models.CharField(max_length=200)
    code = models.CharField(max_length=20, unique=True)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    credits = models.PositiveIntegerField(validators=[MinValueValidator(1), MaxValueValidator(6)])
    course_type = models.CharField(max_length=20, choices=[
        ('theory', 'Theory'),
        ('lab', 'Laboratory'),
        ('tutorial', 'Tutorial'),
        ('project', 'Project'),
    ], default='theory')
    
    def __str__(self):
        return f"{self.code} - {self.name}"
    
    class Meta:
        ordering = ['code']


class Section(models.Model):
    name = models.CharField(max_length=50)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    year = models.PositiveIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    semester = models.PositiveIntegerField(validators=[MinValueValidator(1), MaxValueValidator(2)])
    strength = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    
    def __str__(self):
        return f"{self.name} - Year {self.year}, Sem {self.semester}"
    
    class Meta:
        ordering = ['department', 'year', 'semester', 'name']


class CourseSection(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    section = models.ForeignKey(Section, on_delete=models.CASCADE)
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)
    hours_per_week = models.PositiveIntegerField(validators=[MinValueValidator(1), MaxValueValidator(10)])
    
    class Meta:
        unique_together = ['course', 'section']
        ordering = ['course', 'section']
    
    def __str__(self):
        return f"{self.course.code} - {self.section.name} ({self.teacher.name})"


class TimeSlot(models.Model):
    DAY_CHOICES = [
        ('Monday', 'Monday'),
        ('Tuesday', 'Tuesday'),
        ('Wednesday', 'Wednesday'),
        ('Thursday', 'Thursday'),
        ('Friday', 'Friday'),
        ('Saturday', 'Saturday'),
    ]
    
    day = models.CharField(max_length=10, choices=DAY_CHOICES)
    start_time = models.TimeField()
    end_time = models.TimeField()
    slot_number = models.PositiveIntegerField()
    
    class Meta:
        unique_together = ['day', 'slot_number']
        ordering = ['day', 'slot_number']
    
    def __str__(self):
        return f"{self.day} {self.start_time}-{self.end_time}"


class Timetable(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=False)
    
    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['-created_at']


class TimetableEntry(models.Model):
    timetable = models.ForeignKey(Timetable, on_delete=models.CASCADE, related_name='entries')
    course_section = models.ForeignKey(CourseSection, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    time_slot = models.ForeignKey(TimeSlot, on_delete=models.CASCADE)
    
    class Meta:
        unique_together = [
            ['timetable', 'room', 'time_slot'],  # No two classes in same room at same time within a timetable
            ['timetable', 'course_section', 'time_slot'],  # No duplicate time slots for same course-section within a timetable
        ]
        ordering = ['time_slot__day', 'time_slot__start_time', 'room']
    
    def __str__(self):
        return f"{self.course_section} - {self.room.name} - {self.time_slot}"
    
    def clean(self):
        from django.core.exceptions import ValidationError
        
        # Check if teacher is already teaching at this time within the same timetable
        teacher_conflicts = TimetableEntry.objects.filter(
            timetable=self.timetable,
            course_section__teacher=self.course_section.teacher,
            time_slot=self.time_slot
        ).exclude(id=self.id)
        
        if teacher_conflicts.exists():
            raise ValidationError(f"Teacher {self.course_section.teacher.name} is already teaching at this time.")
        
        # Check if room capacity is sufficient
        if self.room.capacity < self.course_section.section.strength:
            raise ValidationError(f"Room {self.room.name} capacity ({self.room.capacity}) is less than section strength ({self.course_section.section.strength}).")
