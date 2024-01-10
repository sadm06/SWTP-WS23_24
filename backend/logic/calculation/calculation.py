import backend.logic.constants as const

# function to convert the percentage-points to notes 1 to 5
# it is implemented according to note conversion table of THM-MNI

# percentage poins is input parameter
# if point >= 95 it corresponds 1
# if point < 50 it corresponds 5
# between values is calculated according to table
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

# list of values and list of weights input parameters of function
# if weighted mean of points is calculated, then points parameter 'p' must be entered
# both lists must be of the same length
    
def calculate_weighted_mean(values, weights, points='n'):
    if len(values) != len(weights):
        return const.ERROR

    total_weighted_sum = sum(value * weight for value, weight in zip(values, weights))
    total_weight = sum(weights)

    if total_weight == 0:
        return const.ERROR

    weighted_mean = total_weighted_sum / total_weight

    # if mean of points is calculated, the decimal places are deleted
    # if mean of notes is calculated, the result is rounded to one decimal place
    if(points == 'p'):
        return int(weighted_mean)

    return round(weighted_mean,1)