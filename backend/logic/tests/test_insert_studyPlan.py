import pytest, os, sqlite3
import backend.db_interface.insert_StudyPlan as cSP

# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# list of study_plan_info to insert in DB
# user_id,is_theoretical, average_point, average_percentage


# insert theoretical_plan
def test_insert_studyPlan_t():
    # add theoretical_plan first
    result = cSP.insert_into_studyplan(15,1,1.6,86, db_path)

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # number of theoretical_plan should be 1
    cursor.execute('''
    SELECT COUNT(*) AS entry_count_t
    FROM StudyPlan
    WHERE is_theoretical_plan_flag = 1 and user_id = 15
    ''')
    entry_count_t = cursor.fetchone()[0]

    # number of actual_plan should be 0
    cursor.execute('''
    SELECT COUNT(*) AS entry_count_a
    FROM StudyPlan
    WHERE is_theoretical_plan_flag = 0 and user_id = 15
    ''')
    entry_count_a = cursor.fetchone()[0]

    # number of all_plans should be 1
    cursor.execute('''
    SELECT COUNT(*) AS entry_count_all
    FROM StudyPlan
    WHERE user_id = 15
    ''')
    entry_count_all = cursor.fetchone()[0]

    conn.commit()
    conn.close()

    assert result == True
    assert entry_count_t == 1
    assert entry_count_a == 0
    assert entry_count_all == 1

# insert actual_plan
def test_insert_studyPlan_a():
    # add actual_plan second
    result = cSP.insert_into_studyplan(15,0,1.3,92, db_path)

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # number of theoretical_plan should be 1
    cursor.execute('''
    SELECT COUNT(*) AS entry_count_t
    FROM StudyPlan
    WHERE is_theoretical_plan_flag = 1 and user_id = 15
    ''')
    entry_count_t = cursor.fetchone()[0]

    # number of actual_plan should be 1
    cursor.execute('''
    SELECT COUNT(*) AS entry_count_a
    FROM StudyPlan
    WHERE is_theoretical_plan_flag = 0 and user_id = 15
    ''')
    entry_count_a = cursor.fetchone()[0]

    # number of all_plans should be 2
    cursor.execute('''
    SELECT COUNT(*) AS entry_count_all
    FROM StudyPlan
    WHERE user_id = 15
    ''')
    entry_count_all = cursor.fetchone()[0]
    conn.commit()
    conn.close()

    assert result == True
    assert entry_count_t == 1
    assert entry_count_a == 1
    assert entry_count_all == 2