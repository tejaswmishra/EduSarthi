# Timetable Scheduler

An intelligent timetable generator for universities and educational institutions using Genetic Algorithm. This Django-based web application automatically generates optimal timetables that satisfy all scheduling constraints while maximizing efficiency and fairness.

## 🚀 Features

### Core Functionality
- **Genetic Algorithm**: Uses advanced genetic algorithm to find optimal timetable solutions
- **Constraint Satisfaction**: Handles both hard and soft constraints intelligently
- **Modern Web Interface**: Responsive, Bootstrap-based UI with intuitive navigation
- **Real-time Generation**: Generate timetables with customizable parameters
- **Interactive Timetable View**: Visual grid-based timetable display with color coding

### Hard Constraints (Must be satisfied)
- ✅ Unique class timing - No overlapping classes
- ✅ Room capacity constraints - Classes fit within room capacity
- ✅ No room conflicts - One class per room per time slot
- ✅ Teacher availability - No teacher double-booking
- ✅ Valid course-teacher assignments - Teachers assigned to correct courses

### Soft Constraints (Optimized)
- ⭐ Even distribution of classes across the week
- ⭐ Department-wise organization
- ⭐ Balanced weekly schedule for each section
- ⭐ Optimal resource utilization

## 🛠️ Technology Stack

- **Backend**: Django 4.2+
- **Frontend**: Bootstrap 5, HTML5, CSS3, JavaScript
- **Database**: SQLite (default), PostgreSQL/MySQL supported
- **Algorithm**: Custom Genetic Algorithm implementation
- **Icons**: Font Awesome 6

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Git (optional, for version control)

## 🚀 Quick Start

### Option 1: Automated Setup (Recommended)

1. **Clone or download the project**
   ```bash
   git clone <repository-url>
   cd timetable-scheduler
   ```

2. **Run the setup script**
   ```bash
   python setup.py
   ```

3. **Start the development server**
   ```bash
   python manage.py runserver
   ```

4. **Open your browser**
   - Main application: http://127.0.0.1:8000
   - Admin panel: http://127.0.0.1:8000/admin

### Option 2: Manual Setup

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up the database**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

3. **Create a superuser account**
   ```bash
   python manage.py createsuperuser
   ```

4. **Start the development server**
   ```bash
   python manage.py runserver
   ```

## 📚 Usage Guide

### Step 1: Setup Master Data

1. **Departments**: Add academic departments
2. **Teachers**: Add faculty members and assign to departments
3. **Rooms**: Add classrooms, labs, and other spaces with capacity
4. **Courses**: Add courses and assign to departments
5. **Sections**: Create student sections for different years/semesters
6. **Course Sections**: Assign courses to sections with teachers and hours
7. **Time Slots**: Define available time slots for your institution

### Step 2: Generate Timetable

1. Go to the "Generate" page
2. Configure algorithm parameters (optional)
3. Click "Generate Timetable"
4. Wait for the genetic algorithm to find an optimal solution
5. Review the generated timetable
6. Set as active if satisfied

### Step 3: Manage Timetables

- View timetables in a visual grid format
- Print or export timetables
- Set active timetables
- Delete unwanted timetables

## ⚙️ Configuration

### Genetic Algorithm Parameters

- **Population Size**: Number of solutions in each generation (50-500)
- **Max Generations**: Maximum iterations (100-5000)
- **Mutation Rate**: Probability of mutation (0.01-0.5)
- **Crossover Rate**: Probability of crossover (0.5-1.0)

### Database Configuration

The application uses SQLite by default. To use PostgreSQL or MySQL:

1. Install the appropriate database adapter:
   ```bash
   # For PostgreSQL
   pip install psycopg2-binary
   
   # For MySQL
   pip install mysqlclient
   ```

2. Update `settings.py` with your database configuration

## 🏗️ Project Structure

```
timetable_scheduler/
├── manage.py                 # Django management script
├── requirements.txt          # Python dependencies
├── setup.py                 # Automated setup script
├── README.md                # This file
├── timetable_scheduler/     # Main Django project
│   ├── __init__.py
│   ├── settings.py          # Django settings
│   ├── urls.py             # Main URL configuration
│   └── wsgi.py             # WSGI configuration
├── scheduler_app/          # Main application
│   ├── models.py           # Database models
│   ├── views.py            # View functions
│   ├── urls.py             # App URL configuration
│   ├── admin.py            # Admin interface
│   └── genetic_algorithm.py # Genetic algorithm implementation
├── templates/              # HTML templates
│   ├── base.html           # Base template
│   ├── home.html           # Home page
│   └── timetables/         # Timetable templates
├── static/                 # Static files
│   ├── css/               # Stylesheets
│   └── js/                # JavaScript files
└── db.sqlite3             # SQLite database (created after migration)
```

## 🔧 Customization

### Adding New Constraints

To add custom constraints, modify the `calculate_fitness` method in `genetic_algorithm.py`:

```python
def calculate_fitness(self, individual):
    fitness = 0.0
    
    # Add your custom constraint checks here
    # Return higher fitness for better solutions
    
    return fitness
```

### Styling

- Modify `static/css/style.css` for custom styling
- Update `templates/base.html` for layout changes
- Add custom JavaScript in `static/js/script.js`

## 🐛 Troubleshooting

### Common Issues

1. **Python not found**
   - Ensure Python 3.8+ is installed and added to PATH
   - Try using `py` instead of `python` on Windows

2. **Database errors**
   - Run `python manage.py migrate` to apply migrations
   - Check database permissions

3. **Static files not loading**
   - Run `python manage.py collectstatic` in production
   - Check `STATIC_URL` and `STATICFILES_DIRS` in settings

4. **Timetable generation fails**
   - Ensure you have added all required master data
   - Check that time slots, rooms, and course sections exist
   - Verify no conflicting constraints

### Getting Help

- Check the Django documentation: https://docs.djangoproject.com/
- Review the genetic algorithm implementation in `genetic_algorithm.py`
- Check the admin interface for data validation

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Django framework for the web framework
- Bootstrap for the UI components
- Font Awesome for the icons
- The genetic algorithm community for optimization techniques

## 📞 Support

For support and questions:
- Create an issue in the repository
- Check the troubleshooting section
- Review the Django documentation

---

**Happy Scheduling! 🎓📅**


