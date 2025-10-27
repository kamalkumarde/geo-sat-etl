import pytest
from etl.transforms.geo_cleaner import clean_record

def test_clean_record_valid():
    record = {'id':1,'latitude':'10','longitude':'20','sensor_reading':'100'}
    res = clean_record(record)
    assert res['latitude'] == 10.0
    assert res['sensor_reading'] == 100.0
