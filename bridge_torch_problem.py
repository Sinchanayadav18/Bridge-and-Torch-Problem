import math
def bridge_and_torch(): # Define the crossing times for each person
    times = [1, 2, 5, 10]
    
    # Total time taken for all to cross
    
    total_time = 0
    
    # Step 1: A and B cross
    
    total_time += times[1]
    print(f"A and B cross: {total_time} minutes")
    
    # Step 2: A returns
    
    total_time += times[0]
    print(f"A returns: {total_time} minutes")
    
    # Step 3: C and D cross
    
    total_time += times[3]
    print(f"C and D cross: {total_time} minutes")
    
    # Step 4: B returns
    
    total_time += times[1]
    print(f"B returns: {total_time} minutes")
    
    # Step 5: A and B cross again
    
    total_time += times[1]
    print(f"A and B cross again: {total_time} minutes")
    return total_time
    
    # Calculate the total time for all to cross
    
    total_time = bridge_and_torch()
    print(f"Total time for all to cross: {total_time} minutes")