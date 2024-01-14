import pytest

import backend.logic.calculation.calculation as calc

# list of points < 50
point_lt50 = [12,23,45,49,19]
# list of points >= 95
point_ge95 = [95,96,98,100,97]
# list of points < 95 / >= 50
points = [94,93,91,89,88,87,85,83,82,81,79,77,76,74,72.5,71.5,70,68.5,67,66,64,62.5,61,60,58,56,54.5,53,51.5,50]
converted = [1.1,1.2,1.3,1.4,1.5,1.6,1.7,1.8,1.9,2.0,2.1,2.2,2.3,2.4,2.5,2.6,2.7,2.8,2.9,3.0,3.1,3.2,3.3,3.4,3.5,3.6,3.7,3.8,3.9,4.0]

# convertion test point < 50
def test_convert_point_lt50():
    result = []
    for point in point_lt50:
        result.append(calc.convert_point(point))
    for note in result:
        assert note == 5.0

# convertion test point >= 95
def test_convert_point_ge95():
    result = []
    for point in point_ge95:
        result.append(calc.convert_point(point))
    for note in result:
        assert note == 1.0

# convertion test point < 95 and >= 50
def test_convert_points():
    for i in range(len(points)):
        assert converted[i] == calc.convert_point(points[i])

# list of points
values_points = [50, 59, 60, 78, 85, 95]
# list of notes
value_notes = [4.0,3.4,3.4,2.2,1.7,1.0]
# list of ects
weight = [6,6,3,3,9,6]

# calculation test of weighted_mean - points
def test_calculate_mean_point():
    result = calc.calculate_weighted_mean(values_points,weight, 'p')
    assert result == 72

# calculation test of weighted_mean - notes
def test_calculate_mean_point():
    result = calc.calculate_weighted_mean(value_notes,weight)
    assert result == 2.5