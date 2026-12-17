from review import job, good_jobs

def test_keeps_high_salary():
    jobs = [job("AI Engineer", 24), job("Data Analyst", 9)]
    assert good_jobs(jobs, 20) == ["AI Engineer"]



# Your task: add a second test at the bottom of test_Review.py:

# Name it test_keeps_exact_salary
# Make a list with one job whose salary is exactly 20
# Call good_jobs with a minimum of 20
# Assert that the job's title comes back

def test_keep_exact_salary():
    jobs = [job("Data Analyst", 9), job("agent engineer", 20)]
    assert good_jobs(jobs, 20) == ["agent engineer"]

# Your task: write test_empty_list

# Give good_jobs an empty list, with a minimum of 20
# Decide what should come back, and assert it


def test_empty_list():
    jobs = []
    assert good_jobs(jobs, 20) == []

# Add test_nobody_matches to test_Review.py:

# Make a list with two jobs, both paying less than 20
# Call good_jobs with a minimum of 20
# Assert what should come back

def test_nobody_matches():
    jobs = [job("ai engineer", 12), job("agent engineer", 2)]
    assert good_jobs(jobs, 20) == []

def test_min_thirty():
    jobs = [job("Tester", 5), job("ML Engineer", 40), job("Data Engineer", 25)]
    assert good_jobs(jobs, 30) == ["ML Engineer"]