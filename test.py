import backend.logic.calculation.ects_calculate as ects
import backend.db_interface.get_module_ects as getECTS


ects_sum = ects.calculate_ects_sum_studyPlan(2)
print(ects_sum)

print(getECTS.get_ects('EB2003',"backend/db/Studytrackr.db"))
print(getECTS.get_ects('CS2377',"backend/db/Studytrackr.db"))
print(getECTS.get_ects('BI2004',"backend/db/Studytrackr.db"))
print(getECTS.get_ects('II1004',"backend/db/Studytrackr.db"))
print(getECTS.get_ects('CS1023',"backend/db/Studytrackr.db"))