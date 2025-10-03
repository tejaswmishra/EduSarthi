from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.db.models import Q
import json

from .models import (
    Department, Teacher, Room, Course, Section, CourseSection,
    TimeSlot, TimetableEntry, Timetable
)
from .optimized_genetic_algorithm import OptimizedTimetableGeneticAlgorithm


def home(request):
    """Home page with overview and quick actions"""
    context = {
        'total_departments': Department.objects.count(),
        'total_teachers': Teacher.objects.count(),
        'total_rooms': Room.objects.count(),
        'total_courses': Course.objects.count(),
        'total_sections': Section.objects.count(),
        'total_timetables': Timetable.objects.count(),
        'active_timetable': Timetable.objects.filter(is_active=True).first(),
    }
    return render(request, 'home.html', context)


class DepartmentListView(ListView):
    model = Department
    template_name = 'departments/list.html'
    context_object_name = 'departments'
    paginate_by = 20


class DepartmentCreateView(CreateView):
    model = Department
    template_name = 'departments/form.html'
    fields = ['name', 'code']
    success_url = reverse_lazy('department_list')


class DepartmentUpdateView(UpdateView):
    model = Department
    template_name = 'departments/form.html'
    fields = ['name', 'code']
    success_url = reverse_lazy('department_list')


class DepartmentDeleteView(DeleteView):
    model = Department
    template_name = 'departments/confirm_delete.html'
    success_url = reverse_lazy('department_list')


class TeacherListView(ListView):
    model = Teacher
    template_name = 'teachers/list.html'
    context_object_name = 'teachers'
    paginate_by = 20


class TeacherCreateView(CreateView):
    model = Teacher
    template_name = 'teachers/form.html'
    fields = ['name', 'employee_id', 'department', 'email', 'phone']
    success_url = reverse_lazy('teacher_list')


class TeacherUpdateView(UpdateView):
    model = Teacher
    template_name = 'teachers/form.html'
    fields = ['name', 'employee_id', 'department', 'email', 'phone']
    success_url = reverse_lazy('teacher_list')


class TeacherDeleteView(DeleteView):
    model = Teacher
    template_name = 'teachers/confirm_delete.html'
    success_url = reverse_lazy('teacher_list')


class RoomListView(ListView):
    model = Room
    template_name = 'rooms/list.html'
    context_object_name = 'rooms'
    paginate_by = 20


class RoomCreateView(CreateView):
    model = Room
    template_name = 'rooms/form.html'
    fields = ['name', 'capacity', 'room_type', 'building']
    success_url = reverse_lazy('room_list')


class RoomUpdateView(UpdateView):
    model = Room
    template_name = 'rooms/form.html'
    fields = ['name', 'capacity', 'room_type', 'building']
    success_url = reverse_lazy('room_list')


class RoomDeleteView(DeleteView):
    model = Room
    template_name = 'rooms/confirm_delete.html'
    success_url = reverse_lazy('room_list')


class CourseListView(ListView):
    model = Course
    template_name = 'courses/list.html'
    context_object_name = 'courses'
    paginate_by = 20


class CourseCreateView(CreateView):
    model = Course
    template_name = 'courses/form.html'
    fields = ['name', 'code', 'department', 'credits', 'course_type']
    success_url = reverse_lazy('course_list')


class CourseUpdateView(UpdateView):
    model = Course
    template_name = 'courses/form.html'
    fields = ['name', 'code', 'department', 'credits', 'course_type']
    success_url = reverse_lazy('course_list')


class CourseDeleteView(DeleteView):
    model = Course
    template_name = 'courses/confirm_delete.html'
    success_url = reverse_lazy('course_list')


class SectionListView(ListView):
    model = Section
    template_name = 'sections/list.html'
    context_object_name = 'sections'
    paginate_by = 20


class SectionCreateView(CreateView):
    model = Section
    template_name = 'sections/form.html'
    fields = ['name', 'department', 'year', 'semester', 'strength']
    success_url = reverse_lazy('section_list')


class SectionUpdateView(UpdateView):
    model = Section
    template_name = 'sections/form.html'
    fields = ['name', 'department', 'year', 'semester', 'strength']
    success_url = reverse_lazy('section_list')


class SectionDeleteView(DeleteView):
    model = Section
    template_name = 'sections/confirm_delete.html'
    success_url = reverse_lazy('section_list')


class CourseSectionListView(ListView):
    model = CourseSection
    template_name = 'course_sections/list.html'
    context_object_name = 'course_sections'
    paginate_by = 20


class CourseSectionCreateView(CreateView):
    model = CourseSection
    template_name = 'course_sections/form.html'
    fields = ['course', 'section', 'teacher', 'hours_per_week']
    success_url = reverse_lazy('course_section_list')


class CourseSectionUpdateView(UpdateView):
    model = CourseSection
    template_name = 'course_sections/form.html'
    fields = ['course', 'section', 'teacher', 'hours_per_week']
    success_url = reverse_lazy('course_section_list')


class CourseSectionDeleteView(DeleteView):
    model = CourseSection
    template_name = 'course_sections/confirm_delete.html'
    success_url = reverse_lazy('course_section_list')


class TimeSlotListView(ListView):
    model = TimeSlot
    template_name = 'time_slots/list.html'
    context_object_name = 'time_slots'
    paginate_by = 20


class TimeSlotCreateView(CreateView):
    model = TimeSlot
    template_name = 'time_slots/form.html'
    fields = ['day', 'start_time', 'end_time', 'slot_number']
    success_url = reverse_lazy('time_slot_list')


class TimeSlotUpdateView(UpdateView):
    model = TimeSlot
    template_name = 'time_slots/form.html'
    fields = ['day', 'start_time', 'end_time', 'slot_number']
    success_url = reverse_lazy('time_slot_list')


class TimeSlotDeleteView(DeleteView):
    model = TimeSlot
    template_name = 'time_slots/confirm_delete.html'
    success_url = reverse_lazy('time_slot_list')


class TimetableListView(ListView):
    model = Timetable
    template_name = 'timetables/list.html'
    context_object_name = 'timetables'
    paginate_by = 20


class TimetableDetailView(DetailView):
    model = Timetable
    template_name = 'timetables/detail.html'
    context_object_name = 'timetable'


def generate_timetable(request):
    """Generate timetable using genetic algorithm (optimized fast mode)"""
    if request.method == 'POST':
        timetable_name = request.POST.get('name', 'Generated Timetable')
        
        try:
            # Check if we have enough data
            if not CourseSection.objects.exists():
                messages.error(request, "No course sections found. Please add courses and sections first.")
                return redirect('timetable_list')
            
            if not Room.objects.exists():
                messages.error(request, "No rooms found. Please add rooms first.")
                return redirect('timetable_list')
            
            if not TimeSlot.objects.exists():
                messages.error(request, "No time slots found. Please add time slots first.")
                return redirect('timetable_list')
            
            # Generate timetable using optimized GA
            ga = OptimizedTimetableGeneticAlgorithm()
            timetable = ga.generate_timetable(timetable_name)
            
            messages.success(request, f"Timetable '{timetable.name}' generated successfully!")
            return redirect('timetable_detail', pk=timetable.pk)
            
        except Exception as e:
            messages.error(request, f"Error generating timetable: {str(e)}")
            return redirect('timetable_list')
    
    return render(request, 'timetables/generate.html')


def timetable_view(request, pk):
    """Display timetable in a grid format"""
    timetable = get_object_or_404(Timetable, pk=pk)
    entries = (
        TimetableEntry.objects.filter(timetable=timetable)
        .select_related('course_section__course', 'course_section__section', 'course_section__teacher', 'room', 'time_slot')
    )
    
    # Organize entries by day and time slot
    days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
    time_slots = TimeSlot.objects.all().order_by('day', 'start_time')
    
    # Build grid rows for easy rendering: each row has a slot and a list of cells per day
    grid_rows = []
    for slot in time_slots:
        row_cells = []
        for day in days:
            cell_entry = next((e for e in entries if e.time_slot.day == day and e.time_slot_id == slot.id), None)
            row_cells.append(cell_entry)
        grid_rows.append({'slot': slot, 'cells': row_cells})
    
    context = {
        'timetable': timetable,
        'days': days,
        'grid_rows': grid_rows,
    }
    
    return render(request, 'timetables/view.html', context)


@csrf_exempt
def delete_timetable(request, pk):
    """Delete timetable and its entries"""
    if request.method == 'POST':
        timetable = get_object_or_404(Timetable, pk=pk)
        timetable_name = timetable.name
        timetable.delete()
        messages.success(request, f"Timetable '{timetable_name}' deleted successfully.")
        return JsonResponse({'success': True})
    
    return JsonResponse({'success': False})


def set_active_timetable(request, pk):
    """Set a timetable as active"""
    if request.method == 'POST':
        # Deactivate all timetables
        Timetable.objects.update(is_active=False)
        
        # Activate selected timetable
        timetable = get_object_or_404(Timetable, pk=pk)
        timetable.is_active = True
        timetable.save()
        
        messages.success(request, f"Timetable '{timetable.name}' is now active.")
        return redirect('timetable_list')
    
    return redirect('timetable_list')
