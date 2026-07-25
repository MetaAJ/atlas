# Resume Upload

## User Story
As a user, I want to upload my resume.

## Why
Uploading a resume is the entry point for all downstream AI workflows.

## API
POST /api/v1/resume/upload

## Process
User uploads resume
↓
FastAPI receives request
↓
resume.py endpoint executes
↓
ResumeService.upload_resume(file)
↓
Returns:
{
    filename,
    status
}
↓
FastAPI converts to JSON
↓
Frontend receives response