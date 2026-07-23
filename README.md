# EduSarthi — Timetable Scheduler

An automated timetable generator for educational institutions, built with Next.js and a genetic algorithm scheduling engine. Given a set of courses, teachers, rooms, and time slots, it produces a conflict-free weekly timetable and lets you inspect, edit, and analyze it.

## How it works

Scheduling is framed as an optimization problem and solved with a genetic algorithm (`python/ga_engine.py`):

- Each candidate timetable ("chromosome") assigns every course a room and a time slot.
- A fitness function penalizes hard constraint violations — teacher double-booking, room double-booking, and room capacity overflow — much more heavily than soft constraint violations, like uneven spread of a teacher's classes across the week.
- The population evolves over generations (selection, crossover, mutation) toward a high-fitness, conflict-free schedule.

The Next.js API route (`/api/schedule`) receives course/room/time-slot data from the frontend, shells out to the Python GA engine, and returns the optimized schedule as JSON.

## Tech stack

- **Frontend**: Next.js 14 (App Router), TypeScript, Tailwind CSS, shadcn/ui, Recharts
- **Backend**: Next.js API routes, calling a Python genetic algorithm engine as a subprocess
- **Database**: PostgreSQL via Prisma ORM
- **Algorithm**: Custom genetic algorithm (Python) for constraint-based schedule optimization

## Features

- Genetic-algorithm-based timetable generation with configurable population size, generations, and mutation rate
- Hard constraint enforcement: no teacher/room double-booking, room capacity respected
- Soft constraint optimization: balanced class distribution across the week
- Editable master data for classes, subjects, and per-class weekly period requirements
- Persisted timetable runs (Prisma models for runs, slots, subjects, and class sections)
- Analytics view for inspecting generated schedules
- Class-wise data view and CSV/JSON-style data editing UI

## Project structure

```
src/app/
  page.tsx                 # Landing/home page
  timetable/                # Timetable view
  data/, edit-data/         # Master data input & editing
  classwise-data/           # Per-class schedule view
  analytics/                 # Schedule analytics
  api/
    schedule/                # Triggers GA engine, returns generated timetable
    save-data/                # Persists input data
    classwise-data/            # Class-wise data endpoint
    timetable/latest/          # Fetch most recent run
    timetable/persist/         # Save a timetable run
python/
  ga_engine.py               # Genetic algorithm scheduling engine
  generate_data.py           # Sample/test data generator
prisma/
  schema.prisma               # DB schema: subjects, class sections, timetable runs & slots
```

## Getting started

1. Install dependencies:
   ```bash
   npm install
   ```
2. Set `DATABASE_URL` in a `.env` file (PostgreSQL connection string).
3. Push the Prisma schema to your database:
   ```bash
   npm run db:push
   ```
4. Ensure Python 3 is available on your PATH (used by the `/api/schedule` route to run the GA engine).
5. Run the dev server:
   ```bash
   npm run dev
   ```
6. Open `http://localhost:3000`.

## Notes

This project models scheduling as a constraint-satisfaction + optimization problem rather than a simple assignment loop, which is what makes the genetic algorithm approach worthwhile: as the number of courses, rooms, and teachers grows, a naive backtracking search becomes slow, while the GA trades guaranteed optimality for a fast, "good enough" conflict-free solution.