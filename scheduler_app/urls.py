from django.urls import path
from . import views

urlpatterns = [
    # Home
    path('', views.home, name='home'),
    
    # Departments
    path('departments/', views.DepartmentListView.as_view(), name='department_list'),
    path('departments/create/', views.DepartmentCreateView.as_view(), name='department_create'),
    path('departments/<int:pk>/edit/', views.DepartmentUpdateView.as_view(), name='department_edit'),
    path('departments/<int:pk>/delete/', views.DepartmentDeleteView.as_view(), name='department_delete'),
    
    # Teachers
    path('teachers/', views.TeacherListView.as_view(), name='teacher_list'),
    path('teachers/create/', views.TeacherCreateView.as_view(), name='teacher_create'),
    path('teachers/<int:pk>/edit/', views.TeacherUpdateView.as_view(), name='teacher_edit'),
    path('teachers/<int:pk>/delete/', views.TeacherDeleteView.as_view(), name='teacher_delete'),
    
    # Rooms
    path('rooms/', views.RoomListView.as_view(), name='room_list'),
    path('rooms/create/', views.RoomCreateView.as_view(), name='room_create'),
    path('rooms/<int:pk>/edit/', views.RoomUpdateView.as_view(), name='room_edit'),
    path('rooms/<int:pk>/delete/', views.RoomDeleteView.as_view(), name='room_delete'),
    
    # Courses
    path('courses/', views.CourseListView.as_view(), name='course_list'),
    path('courses/create/', views.CourseCreateView.as_view(), name='course_create'),
    path('courses/<int:pk>/edit/', views.CourseUpdateView.as_view(), name='course_edit'),
    path('courses/<int:pk>/delete/', views.CourseDeleteView.as_view(), name='course_delete'),
    
    # Sections
    path('sections/', views.SectionListView.as_view(), name='section_list'),
    path('sections/create/', views.SectionCreateView.as_view(), name='section_create'),
    path('sections/<int:pk>/edit/', views.SectionUpdateView.as_view(), name='section_edit'),
    path('sections/<int:pk>/delete/', views.SectionDeleteView.as_view(), name='section_delete'),
    
    # Course Sections
    path('course-sections/', views.CourseSectionListView.as_view(), name='course_section_list'),
    path('course-sections/create/', views.CourseSectionCreateView.as_view(), name='course_section_create'),
    path('course-sections/<int:pk>/edit/', views.CourseSectionUpdateView.as_view(), name='course_section_edit'),
    path('course-sections/<int:pk>/delete/', views.CourseSectionDeleteView.as_view(), name='course_section_delete'),
    
    # Time Slots
    path('time-slots/', views.TimeSlotListView.as_view(), name='time_slot_list'),
    path('time-slots/create/', views.TimeSlotCreateView.as_view(), name='time_slot_create'),
    path('time-slots/<int:pk>/edit/', views.TimeSlotUpdateView.as_view(), name='time_slot_edit'),
    path('time-slots/<int:pk>/delete/', views.TimeSlotDeleteView.as_view(), name='time_slot_delete'),
    
    # Timetables
    path('timetables/', views.TimetableListView.as_view(), name='timetable_list'),
    path('timetables/<int:pk>/', views.TimetableDetailView.as_view(), name='timetable_detail'),
    path('timetables/<int:pk>/view/', views.timetable_view, name='timetable_view'),
    path('timetables/generate/', views.generate_timetable, name='generate_timetable'),
    path('timetables/<int:pk>/delete/', views.delete_timetable, name='delete_timetable'),
    path('timetables/<int:pk>/set-active/', views.set_active_timetable, name='set_active_timetable'),
]
