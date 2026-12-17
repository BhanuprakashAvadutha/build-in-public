



from review import job, good_jobs

jobs = [job("AI Engineer", 24), job("Data Analyst", 9)]
def edge():
    assert good_jobs(jobs, 20) == ["AI Engineer"]