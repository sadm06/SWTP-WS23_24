import backend.logic.constants as const

# Function to convert percentage points to grades (notes) ranging from 1 to 5.
# Implemented based on the note conversion table of THM-MNI.

# Input: grade_percentage - percentage points to be converted.
# Output: Corresponding grade (note) according to the conversion rules.

def convert_point(grade_percentage):
    if(grade_percentage >= 95.0):
        return 1.0
    elif(grade_percentage < 95.0 and grade_percentage >= 50.0):
        note_part = (95.0-grade_percentage) // 1.5
        if((95.0-grade_percentage) % 1.5 == 0.0):
            note = (1.1 + (int(note_part)-1)*0.1)
        else:
            note = 1.1 + (int(note_part)*0.1)
        return round(note,1)
    elif(grade_percentage < 50.0):
        return 5.0

# Function to calculate the weighted mean of values based on provided weights.
# Input: values - list of values, weights - list of corresponding weights, points - 'p' for mean of points (optional).
# Output: Weighted mean calculated according to the specified input parameters.
    
def calculate_weighted_mean(values, weights, points='n'):
    # Check if the length of values and weights lists match.
    if len(values) != len(weights):
        return const.ERROR

    # Calculate the total weighted sum and total weight.
    total_weighted_sum = sum(value * weight for value, weight in zip(values, weights))
    total_weight = sum(weights)

    # Check if total weight is zero to avoid division by zero.
    if total_weight == 0:
        return const.ERROR

    # Calculate the weighted mean.
    weighted_mean = total_weighted_sum / total_weight

    # Adjust the result based on the 'points' parameter.
    if(points == 'p'):
        return int(weighted_mean)

    return round(weighted_mean,1)