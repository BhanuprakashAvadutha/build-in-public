# A dataclass Job with title (text), salary (whole number) and remote (true/false, default False)
# This list:

from dataclasses import dataclass

@dataclass
class job:
    title: str
    salary: int
    remote: bool=False


jobs = [
    job("AI Engineer", 24),
    job("Data Analyst", 9),
    job("Agent Engineer", 30, True),
]

# A function good_jobs(jobs, min_salary) with full hints, which 
# returns the titles of the jobs paying min_salary or more


def good_jobs(jobs: job[str, int], min_salary: int) -> list[str]:
    bro = []
    for jo in jobs:
        if jo.salary >= min_salary:
            bro.append(jo.title)
    return bro 

print(good_jobs(jobs, 20))


