import random
import numpy as np
from typing import List, Tuple, Dict, Any
from django.db import transaction
from .models import (
    CourseSection, Room, TimeSlot, TimetableEntry, 
    Timetable, Department, Section
)


class TimetableGeneticAlgorithm:
    def __init__(self, population_size=100, generations=1000, mutation_rate=0.1, crossover_rate=0.8):
        self.population_size = population_size
        self.generations = generations
        self.mutation_rate = mutation_rate
        self.crossover_rate = crossover_rate
        
        # Get all available resources
        self.course_sections = list(CourseSection.objects.all())
        self.rooms = list(Room.objects.all())
        self.time_slots = list(TimeSlot.objects.all())
        
        if not self.course_sections or not self.rooms or not self.time_slots:
            raise ValueError("Insufficient data. Please add courses, rooms, and time slots.")
    
    def create_individual(self) -> List[Dict[str, Any]]:
        """Create a random individual (timetable)"""
        individual = []
        
        for course_section in self.course_sections:
            # Randomly select room and time slot
            room = random.choice(self.rooms)
            time_slot = random.choice(self.time_slots)
            
            individual.append({
                'course_section': course_section,
                'room': room,
                'time_slot': time_slot
            })
        
        return individual
    
    def create_population(self) -> List[List[Dict[str, Any]]]:
        """Create initial population"""
        return [self.create_individual() for _ in range(self.population_size)]
    
    def calculate_fitness(self, individual: List[Dict[str, Any]]) -> float:
        """Calculate fitness score for an individual"""
        fitness = 0.0
        
        # Hard constraints (must be satisfied)
        hard_constraints_violated = 0
        
        # Soft constraints (preferred but not mandatory)
        soft_constraints_violated = 0
        
        # Check for conflicts
        room_time_conflicts = set()
        teacher_time_conflicts = set()
        
        for entry in individual:
            # Check room-time conflicts
            room_time_key = (entry['room'].id, entry['time_slot'].id)
            if room_time_key in room_time_conflicts:
                hard_constraints_violated += 1
            else:
                room_time_conflicts.add(room_time_key)
            
            # Check teacher-time conflicts
            teacher_time_key = (entry['course_section'].teacher.id, entry['time_slot'].id)
            if teacher_time_key in teacher_time_conflicts:
                hard_constraints_violated += 1
            else:
                teacher_time_conflicts.add(teacher_time_key)
            
            # Check room capacity
            if entry['room'].capacity < entry['course_section'].section.strength:
                hard_constraints_violated += 1
            
            # Check if teacher is assigned to correct course
            if entry['course_section'].teacher not in [cs.teacher for cs in self.course_sections 
                                                     if cs.course == entry['course_section'].course]:
                hard_constraints_violated += 1
        
        # Soft constraints
        # Even distribution of courses per section per week
        section_courses = {}
        for entry in individual:
            section = entry['course_section'].section
            day = entry['time_slot'].day
            if section not in section_courses:
                section_courses[section] = {}
            if day not in section_courses[section]:
                section_courses[section][day] = 0
            section_courses[section][day] += 1
        
        # Check for uneven distribution
        for section, days in section_courses.items():
            if len(days) > 1:
                course_counts = list(days.values())
                max_courses = max(course_counts)
                min_courses = min(course_counts)
                if max_courses - min_courses > 2:  # Allow some flexibility
                    soft_constraints_violated += 1
        
        # Calculate fitness (higher is better)
        # Penalize hard constraint violations heavily
        fitness = 1000 - (hard_constraints_violated * 100) - (soft_constraints_violated * 10)
        
        return max(fitness, 0)  # Ensure non-negative fitness
    
    def selection(self, population: List[List[Dict[str, Any]]], fitness_scores: List[float]) -> List[List[Dict[str, Any]]]:
        """Tournament selection"""
        selected = []
        
        for _ in range(self.population_size):
            # Tournament selection with tournament size of 3
            tournament_indices = random.sample(range(len(population)), min(3, len(population)))
            tournament_fitness = [fitness_scores[i] for i in tournament_indices]
            winner_index = tournament_indices[tournament_fitness.index(max(tournament_fitness))]
            selected.append(population[winner_index])
        
        return selected
    
    def crossover(self, parent1: List[Dict[str, Any]], parent2: List[Dict[str, Any]]) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
        """Single-point crossover"""
        if random.random() > self.crossover_rate:
            return parent1.copy(), parent2.copy()
        
        crossover_point = random.randint(1, len(parent1) - 1)
        
        child1 = parent1[:crossover_point] + parent2[crossover_point:]
        child2 = parent2[:crossover_point] + parent1[crossover_point:]
        
        return child1, child2
    
    def mutate(self, individual: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Mutation by randomly changing room or time slot"""
        if random.random() > self.mutation_rate:
            return individual
        
        mutated = individual.copy()
        
        # Randomly select an entry to mutate
        mutation_index = random.randint(0, len(mutated) - 1)
        
        # Randomly change either room or time slot
        if random.random() < 0.5:
            mutated[mutation_index]['room'] = random.choice(self.rooms)
        else:
            mutated[mutation_index]['time_slot'] = random.choice(self.time_slots)
        
        return mutated
    
    def evolve(self) -> Tuple[List[Dict[str, Any]], float]:
        """Main evolution loop"""
        population = self.create_population()
        best_fitness = 0
        best_individual = None
        
        for generation in range(self.generations):
            # Calculate fitness for all individuals
            fitness_scores = [self.calculate_fitness(individual) for individual in population]
            
            # Track best individual
            current_best_fitness = max(fitness_scores)
            if current_best_fitness > best_fitness:
                best_fitness = current_best_fitness
                best_individual = population[fitness_scores.index(current_best_fitness)].copy()
            
            # Check if we found a perfect solution
            if best_fitness >= 1000:
                break
            
            # Selection
            selected = self.selection(population, fitness_scores)
            
            # Create new generation
            new_population = []
            
            # Elitism: keep best individual
            if best_individual:
                new_population.append(best_individual)
            
            # Generate offspring
            while len(new_population) < self.population_size:
                parent1 = random.choice(selected)
                parent2 = random.choice(selected)
                
                child1, child2 = self.crossover(parent1, parent2)
                child1 = self.mutate(child1)
                child2 = self.mutate(child2)
                
                new_population.extend([child1, child2])
            
            # Trim to population size
            population = new_population[:self.population_size]
            
            # Print progress every 100 generations
            if generation % 100 == 0:
                print(f"Generation {generation}: Best fitness = {best_fitness}")
        
        return best_individual, best_fitness
    
    def generate_timetable(self, timetable_name: str = "Generated Timetable") -> Timetable:
        """Generate and save timetable using genetic algorithm"""
        print("Starting timetable generation...")
        
        best_individual, best_fitness = self.evolve()
        
        print(f"Generation complete. Best fitness: {best_fitness}")
        
        if best_fitness < 500:  # Threshold for acceptable solution
            print("Warning: Generated timetable may have constraint violations.")
        
        # Create timetable record
        timetable = Timetable.objects.create(
            name=timetable_name,
            description=f"Generated using genetic algorithm. Fitness score: {best_fitness}"
        )
        
        # Save timetable entries
        with transaction.atomic():
            for entry_data in best_individual:
                TimetableEntry.objects.create(
                    course_section=entry_data['course_section'],
                    room=entry_data['room'],
                    time_slot=entry_data['time_slot']
                )
        
        print(f"Timetable '{timetable_name}' created successfully!")
        return timetable
