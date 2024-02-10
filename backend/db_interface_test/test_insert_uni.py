# test script to insert into a new University entry in table University
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

# sample data for insertion of a new University
university_data = [
    (1, 'Germany', 'Public', 'Wiesenstraße 14 35390 Gießen', 'Technische Hochsule Mittelhessen'),
    (2, 'Germany', 'Public', 'Max-Planck-Straße 6 21502 Geesthacht', 'Fachhochschule Lübeck'),
    (3, 'Germany', 'Public', 'Hochschulestraße 1 91058 Erlangen', 'Friedrich-Alexander-Universität Erlangen-Nürnberg'),
    (4, 'Germany', 'Public', 'Lennéstraße 1 53113 Bonn', 'Rheinische Friedrich-Wilhelms-Universität Bonn'),
    (5, 'Germany', 'Public', 'Haldesdorfer Straße 182 22179 Hamburg', 'Technische Universität Hamburg'),
]

from insert_uni import insert_university

# call insert_university function to insert values into table
insert_university(university_data, db_path)
