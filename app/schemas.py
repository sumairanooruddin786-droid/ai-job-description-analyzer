"""Pydantic models for every stage of the pipeline."""
from typing import List, Literal

from pydantic import BaseModel, Field


class JobInput(BaseModel):
    description: str = Field(max_length=12000)


class Extraction(BaseModel):
    is_job_description: bool = Field(description="False if the text is not a job posting")
    job_title: str = Field(description="'Not specified' if missing")
    company_name: str = Field(description="'Not specified' if missing")
    required_experience: str = Field(description="'Not specified' if missing")
    required_skills: List[str]


class Classification(BaseModel):
    job_category: str = Field(description="AI, Web Development, Data Science, Mobile, etc.")
    employment_type: List[Literal["Full-time", "Part-time", "Internship",
                                  "Remote", "Hybrid", "On-site", "Not specified"]]


class SkillAnalysis(BaseModel):
    technical_skills: List[str]
    soft_skills: List[str]
    top_3_skills: List[str] = Field(description="At most 3 skills, most important first")


class HiringReport(BaseModel):
    job_title: str
    company_name: str
    required_experience: str
    required_skills: List[str]
    job_category: str
    employment_type: List[str]
    technical_skills: List[str]
    soft_skills: List[str]
    top_3_skills: List[str] = Field(max_length=3)
