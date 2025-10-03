import random
import numpy as np
from typing import List, Tuple, Dict, Any
from django.db import transaction
from .models import (
    CourseSection, Room, TimeSlot, TimetableEntry, 
    Timetable, Department, Section
)


class OptimizedTimetableGeneticAlgorithm:
    def __init__(self, population_size=24, generations=120, mutation_rate=0.30, crossover_rate=0.70):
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
        
        # Precompute feasible rooms per course section (capacity pruning)
        self.course_section_to_feasible_rooms: Dict[int, List[Room]] = {}
        for cs in self.course_sections:
            feasible = [r for r in self.rooms if r.capacity >= cs.section.strength]
            # Fallback to all rooms to avoid empty list
            self.course_section_to_feasible_rooms[cs.id] = feasible if feasible else self.rooms
        
        print(f"📊 Data loaded: {len(self.course_sections)} course sections, {len(self.rooms)} rooms, {len(self.time_slots)} time slots")
    
    def create_greedy_individual(self) -> List[Dict[str, Any]]:
        """Create a quick feasible-ish individual by placing each course_section into first available (room, slot)."""
        individual: List[Dict[str, Any]] = []
        used_room_time = set()
        used_teacher_time = set()
        
        for cs in self.course_sections:
            placed = False
            feasible_rooms = self.course_section_to_feasible_rooms.get(cs.id, self.rooms)
            for slot in self.time_slots:
                teacher_key = (cs.teacher_id, slot.id)
                if teacher_key in used_teacher_time:
                    continue
                for room in feasible_rooms:
                    room_key = (room.id, slot.id)
                    if room_key in used_room_time:
                        continue
                    # Place it
                    individual.append({'course_section': cs, 'room': room, 'time_slot': slot})
                    used_teacher_time.add(teacher_key)
                    used_room_time.add(room_key)
                    placed = True
                    break
                if placed:
                    break
            if not placed:
                # As a last resort, place randomly (may violate constraints, but keeps GA moving)
                room = random.choice(feasible_rooms)
                slot = random.choice(self.time_slots)
                individual.append({'course_section': cs, 'room': room, 'time_slot': slot})
        return individual
    
    def create_individual(self) -> List[Dict[str, Any]]:
        """Create a random individual (timetable) with feasibility-aware rooms."""
        individual = []
        
        for course_section in self.course_sections:
            feasible_rooms = self.course_section_to_feasible_rooms.get(course_section.id, self.rooms)
            room = random.choice(feasible_rooms)
            time_slot = random.choice(self.time_slots)
            
            individual.append({
                'course_section': course_section,
                'room': room,
                'time_slot': time_slot
            })
        
        return individual
    
    def create_population(self) -> List[List[Dict[str, Any]]]:
        """Create initial population seeded with one greedy solution for faster convergence."""
        population = [self.create_greedy_individual()]
        needed = max(self.population_size - 1, 0)
        population.extend(self.create_individual() for _ in range(needed))
        return population
    
    def calculate_fitness(self, individual: List[Dict[str, Any]]) -> float:
        """Calculate fitness score for an individual (fast, simple)."""
        # Start high and subtract penalties
        hard_constraints_violated = 0
        soft_constraints_violated = 0
        
        room_time_conflicts = set()
        teacher_time_conflicts = set()
        
        for entry in individual:
            room_time_key = (entry['room'].id, entry['time_slot'].id)
            if room_time_key in room_time_conflicts:
                hard_constraints_violated += 1
            else:
                room_time_conflicts.add(room_time_key)
            
            teacher_time_key = (entry['course_section'].teacher_id, entry['time_slot'].id)
            if teacher_time_key in teacher_time_conflicts:
                hard_constraints_violated += 1
            else:
                teacher_time_conflicts.add(teacher_time_key)
            
            # Room capacity
            if entry['room'].capacity < entry['course_section'].section.strength:
                hard_constraints_violated += 1
        
        fitness = 1000 - (hard_constraints_violated * 120) - (soft_constraints_violated * 5)
        return max(fitness, 0)
    
    def selection(self, population: List[List[Dict[str, Any]]], fitness_scores: List[float]) -> List[List[Dict[str, Any]]]:
        """Tournament selection"""
        selected = []
        for _ in range(self.population_size):
            tournament_indices = random.sample(range(len(population)), min(3, len(population)))
            tournament_fitness = [fitness_scores[i] for i in tournament_indices]
            winner_index = tournament_indices[tournament_fitness.index(max(tournament_fitness))]
            selected.append(population[winner_index])
        return selected
    
    def crossover(self, parent1: List[Dict[str, Any]], parent2: List[Dict[str, Any]]) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
        """Single-point crossover"""
        if random.random() > self.crossover_rate or len(parent1) < 2:
            return parent1.copy(), parent2.copy()
        crossover_point = random.randint(1, len(parent1) - 1)
        child1 = parent1[:crossover_point] + parent2[crossover_point:]
        child2 = parent2[:crossover_point] + parent1[crossover_point:]
        return child1, child2
    
    def mutate(self, individual: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Mutation by randomly changing room (feasible-only) or time slot"""
        if random.random() > self.mutation_rate:
            return individual
        mutated = individual.copy()
        mutation_index = random.randint(0, len(mutated) - 1)
        cs = mutated[mutation_index]['course_section']
        if random.random() < 0.5:
            feasible_rooms = self.course_section_to_feasible_rooms.get(cs.id, self.rooms)
            mutated[mutation_index]['room'] = random.choice(feasible_rooms)
        else:
            mutated[mutation_index]['time_slot'] = random.choice(self.time_slots)
        return mutated
    
    def evolve(self) -> Tuple[List[Dict[str, Any]], float]:
        """Main evolution loop with aggressive early stopping"""
        print("🧬 Starting genetic algorithm evolution...")
        population = self.create_population()
        best_fitness = -1
        best_individual = population[0].copy() if population else None
        no_improvement_count = 0
        
        for generation in range(self.generations):
            fitness_scores = [self.calculate_fitness(individual) for individual in population]
            current_best_fitness = max(fitness_scores)
            if best_fitness < current_best_fitness:
                best_fitness = current_best_fitness
                best_individual = population[fitness_scores.index(current_best_fitness)].copy()
                no_improvement_count = 0
            else:
                no_improvement_count += 1
            
            # More frequent progress logs
            if generation % 25 == 0:
                print(f"🔄 Gen {generation}: Best={best_fitness:.1f} Curr={current_best_fitness:.1f}")
            
            # Lower target and aggressive early stop
            if best_fitness >= 800:
                print(f"🎉 Good-enough solution found at generation {generation}!")
                break
            if no_improvement_count > 40:
                print(f"⏹️  Early stop at generation {generation} (no improvement for 40 gens)")
                break
            
            selected = self.selection(population, fitness_scores)
            new_population = []
            if best_individual:
                new_population.append(best_individual)
            while len(new_population) < self.population_size:
                parent1 = random.choice(selected)
                parent2 = random.choice(selected)
                child1, child2 = self.crossover(parent1, parent2)
                child1 = self.mutate(child1)
                child2 = self.mutate(child2)
                new_population.extend([child1, child2])
            population = new_population[:self.population_size]
        
        print(f"🏁 Evolution complete. Best fitness: {best_fitness:.2f}")
        return best_individual, best_fitness
    
    def generate_timetable(self, timetable_name: str = "Generated Timetable") -> Timetable:
        """Generate and save timetable using genetic algorithm (fast mode)."""
        print(f"🚀 Generating timetable: {timetable_name}")
        best_individual, best_fitness = self.evolve()
        if not best_individual:
            print("⚠️  No best individual from GA, seeding with greedy solution.")
            best_individual = self.create_greedy_individual()
            best_fitness = self.calculate_fitness(best_individual)
        
        # Accept lower threshold for speed mode
        if best_fitness < 600:
            print("⚠️  Timetable may have constraint violations (speed mode).")
        
        # Do everything atomically so we never leave empty timetables behind
        with transaction.atomic():
            timetable = Timetable.objects.create(
                name=timetable_name,
                description=f"Fast GA. Fitness: {best_fitness:.2f} (lower accuracy mode)"
            )
            for entry_data in best_individual:
                TimetableEntry.objects.create(
                    timetable=timetable,
                    course_section=entry_data['course_section'],
                    room=entry_data['room'],
                    time_slot=entry_data['time_slot']
                )
        
        print(f"✅ Timetable '{timetable_name}' created successfully!")
        print(f"📊 Generated {len(best_individual)} timetable entries")
        return timetable
