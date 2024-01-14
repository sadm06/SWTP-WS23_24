import pytest, os, sqlite3

import backend.db_interface.get_module_code as gmC
import backend.logic.module.add_module as addM
import backend.logic.information.study_plan_module as spM
import backend.logic.calculation.calculation as calc
import backend.logic.constants as const


# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# test add_module in StudyPlan_Module function
# check also if the input is true in DB

# input values
study_plan_id = 7
modul_code1 = 'CS1013'
modul_name1 = 'Objektorientierte Programmierung'
grade_percentage1 = 70
grade_point1 = calc.convert_point(grade_percentage1)

modul_code2 = 'CS1014'
modul_name2 = 'Grundlagen der Informatik'
grade_percentage2 = 49
grade_point2 = calc.convert_point(grade_percentage2)


# test get_modul_code by modul_name / db_interface
def test_get_modul_code():
    modul_c = gmC.get_module_code_by_name(modul_name1, db_path)
    assert modul_c == modul_code1

# test add_module with grade >= 50 / if success returns const.MODULE_ADD_SUCCESS / check also db_table
def test_add_module_grade_passed():

    result = addM.add_module_in_studyPlan(study_plan_id, modul_name1, grade_percentage1)
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute('''
        SELECT * FROM StudyPlan_Module WHERE studyplan_id = ? AND module_code = ?
    ''', (study_plan_id, gmC.get_module_code_by_name(modul_name1, db_path),))

    studyplan_module_info = cursor.fetchall() 

    conn.commit()
    conn.close()

    assert studyplan_module_info[0][0] == study_plan_id
    assert studyplan_module_info[0][1] == modul_code1
    assert studyplan_module_info[0][2] == grade_point1
    assert studyplan_module_info[0][3] == grade_percentage1
    assert studyplan_module_info[0][4] == 1
    assert result == const.MODULE_ADD_SUCCESS

# test add_module with grade < 50 / if success returns const.MODULE_ADD_SUCCESS / check also db_table
def test_add_module_grade_failed():

    result = addM.add_module_in_studyPlan(study_plan_id, modul_name2, grade_percentage2)
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute('''
        SELECT * FROM StudyPlan_Module WHERE studyplan_id = ? AND module_code = ?
    ''', (study_plan_id, gmC.get_module_code_by_name(modul_name2, db_path),))

    studyplan_module_info = cursor.fetchall() 

    conn.commit()
    conn.close()

    assert studyplan_module_info[0][0] == study_plan_id
    assert studyplan_module_info[0][1] == modul_code2
    assert studyplan_module_info[0][2] == grade_point2
    assert studyplan_module_info[0][3] == grade_percentage2
    assert studyplan_module_info[0][4] == 0
    assert result == const.MODULE_ADD_SUCCESS

# test if it is tried to add same modul again 
def test_add_same_modul():
    result = addM.add_module_in_studyPlan(study_plan_id, modul_name1, grade_percentage1)

    assert result == const.SAME_MODULE_ERROR

# test if any module required
def test_if_module_required():
    result = addM.add_module_in_studyPlan(study_plan_id, 'Softwaretechnik', 60)
    modul_c = gmC.get_module_code_by_name(result[1][0], db_path)
    assert type(result) is tuple
    assert result[0] == const.REQUIRED_MODULES_NOT_AVAILABLE
    assert type(result[1]) is list
    assert result[1][0] == 'Algorithmen und Datenstrukturen'
    assert modul_c == 'CS1017'
