import nanodriver as S
def test_reading_count(): assert S.reading_count([1,1,1])==3
def test_range_totals(): assert S.total_range_tenths([27,30,15])==72 and S.max_range_tenths([27,30,15])==30 and S.min_range_tenths([27,30,15])==15
def test_declared_bounds(): assert S.within_bounds(27,30) is True and S.within_bounds(31,30) is False and S.count_within([10,27,45,30],30)==3 and S.first_within([45,27,30],30)==1
def test_calibration_identity(): assert S.count_calibrated([2,1,2,2],2)==3 and S.first_uncalibrated([2,2,1],1)==2 and S.has_calibration(1,1) is True
def test_spoken_absence(): assert S.instrument_present(7,7) is True and S.instrument_present(0,7) is False
def test_deviation(): assert S.total_deviation([1,10,3])==14
def test_ordered():
    S.reading_count([1]); assert S.last_call_ordered() is True
