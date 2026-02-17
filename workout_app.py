import random
from workout_tracker import WorkoutTracker

# Main compound lifts for each day
main_lifts = {
    "squat": ["Back Squat", "Front Squat", "Safety Bar Squat", "Pause Squat"],
    "push/pull": ["Bench Press", "Incline Bench Press", "Overhead Press", "Close-Grip Bench Press"],
    "deadlift": ["Conventional Deadlift", "Sumo Deadlift", "Trap Bar Deadlift", "Deficit Deadlift"]
}

# Secondary lifts and accessories
workouts = {
    "squat": {
        "secondary_lift": ["Bulgarian Split Squat", "Leg Press", "Heel-Elevated Goblet Squat"],
        "accessories": ["Leg Extensions", "Sissy Squats", "Hip Thrusts", "Cable Kickbacks", 
                       "Abductor Machine", "Calf Raise", "Step-Ups (Quad Focused)", 
                       "Adductor Machine", "Copenhagen Planks", "Hanging Leg Raises", "Cable Crunches"]
    },
    "push/pull": {
        "accessories": ["DB Lateral Raises", "Cable Lateral Raises", "Upright Cable Raises (light)",
                       "Pec Deck", "Incline Cable Flyes", "Single-Arm Cable Rows", 
                       "Straight-Arm Pulldowns", "Face Pulls", "EZ-Bar Curls", 
                       "Incline DB Curls", "Rope Tricep Pushdowns", "Overhead Tricep Extensions"]
    },
    "deadlift": {
        "secondary_lift": ["Hip Thrust", "Barbell Good Morning", "Deficit RDL"],
        "accessories": ["Seated Hamstring Curl", "Nordic Curl", "Cable Pull-Throughs", 
                       "Reverse Lunges", "Smith Machine Lunges", "Back Extensions", 
                       "EZ Bar Curls", "DB Curls", "Tricep Pushdowns"]
    }
}

def generate_workout(workout_type, accessories_count):
    exercises = []
    
    # 1. Pick a main compound lift
    main_lift = random.choice(main_lifts[workout_type])
    exercises.append(("MAIN", main_lift))
    
    # 2. Pick 1 secondary lift (if available)
    if "secondary_lift" in workouts[workout_type]:
        secondary = random.choice(workouts[workout_type]["secondary_lift"])
        exercises.append(("SECONDARY", secondary))
    
    # 3. Pick accessories based on user's count
    if "accessories" in workouts[workout_type]:
        accessories = workouts[workout_type]["accessories"]
        num_to_pick = min(accessories_count, len(accessories))
        selected_accessories = random.sample(accessories, k=num_to_pick)
        for acc in selected_accessories:
            exercises.append(("ACCESSORY", acc))
    
    return exercises

def display_workout(exercises):
    """Display the workout in a formatted way"""
    print("\n" + "=" * 60)
    print("YOUR WORKOUT:")
    print("=" * 60 + "\n")
    
    for i, (exercise_type, exercise_name) in enumerate(exercises, 1):
        print(f"{i}. [{exercise_type}] {exercise_name}")
    
    print("\n" + "=" * 60)

def log_workout_session(exercises, tracker):
    """Allow user to log their sets for each exercise"""
    print("\n" + "=" * 60)
    print("LOG YOUR WORKOUT")
    print("=" * 60)
    print("\nFor each exercise, log your sets.")
    print("(Press Enter without typing anything to skip an exercise)\n")
    
    for exercise_type, exercise_name in exercises:
        print(f"\n📋 {exercise_name}")
        
        # Show previous history if available
        tracker.view_exercise_history(exercise_name, limit=3)
        
        set_num = 1
        while True:
            response = input(f"  Set {set_num} (weight x reps, or press Enter to finish): ").strip()
            
            if not response:
                break
            
            try:
                # Parse input like "225 x 5" or "225x5" or "225 5"
                response = response.replace('x', ' ').replace('X', ' ')
                parts = response.split()
                
                if len(parts) >= 2:
                    weight = float(parts[0])
                    reps = int(parts[1])
                    tracker.log_set(exercise_name, weight, reps)
                    set_num += 1
                else:
                    print("  ⚠️  Format: weight x reps (e.g., '225 x 5')")
            
            except ValueError:
                print("  ⚠️  Invalid format. Use: weight x reps (e.g., '225 x 5')")

def main():
    tracker = WorkoutTracker()
    
    print("=" * 60)
    print("🏋️  WORKOUT GENERATOR & TRACKER")
    print("=" * 60)

    print("\n1. Generate Squat Day Workout")
    print("2. Generate Push/Pull Workout")
    print("3. Generate Deadlift Day Workout")
    print("4. View workout history")
    print("5. Check personal bests")
    print("6. Exit")

    choice = input("\nEnter your choice: ").strip()
    
    if choice in ["1", "2", "3"]:
        # Generate workout
        workout_map = {"1": "squat", "2": "push/pull", "3": "deadlift"}
        workout_type = workout_map[choice]
        
        accessories = int(input("Enter the number of accessories for this workout: "))
        exercises = generate_workout(workout_type, accessories)
        display_workout(exercises)
        
        # Ask if they want to log it
        log_choice = input("\nWould you like to log this workout? (y/n): ").strip().lower()
        if log_choice == 'y':
            log_workout_session(exercises, tracker)
            print("\n✅ Workout logged successfully!")
    
    elif choice == "4":
        exercise_name = input("Enter exercise name: ").strip()
        tracker.view_exercise_history(exercise_name, limit=10)
    
    elif choice == "5":
        exercise_name = input("Enter exercise name: ").strip()
        tracker.get_personal_best(exercise_name)
    
    elif choice == "6":
        print("\n💪 Keep crushing it!")
        return
    
    # Allow continuing
    cont = input("\nPress Enter to continue or 'q' to quit: ").strip()
    if cont.lower() != 'q':
        main()

if __name__ == "__main__":
    main()
