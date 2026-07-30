Atlas

Autonomous Career Intelligence Platform

Atlas is an AI-powered platform that helps engineers accelerate their careers through intelligent resume analysis, company research, job matching, personalized learning roadmaps, and autonomous AI agents.

--> Vision: 
The vision is to build a platform where any engineer could come and see through if the resume is a fit for the job, and what is it missing, what them company is expecting from the candidates and how that person can approach the role correctly so he can get the job. Now this all can be done by a consultant or through on call support from people who are well versed in this field. But, what if your AI companion can do all of this for you in a single click, that is where the vision and future of ATLAS is.



**Current Status

🚧 Under active development

--> Tech Stack:

FastAPI

Next.js

LangGraph

OpenAI

PostgreSQL

Redis

ChromaDB

Docker

--> Roadmap:

Phase 1 - Ongoing

Resume Intelligence

Phase 2

Job Intelligence

Phase 3

Autonomous Research

Phase 4

Career Copilot


## Current Features

- Upload PDF resumes
- Validate file type
- Reject empty uploads or files that are not a pdf.
- Store files with UUID filenames
- Preserve original filename
- Create chunks and vectors for filetext
- Store resumeid, chunks, vectors, metadata using ChromaDB functionality
- Structured API responses with FastAPI and Pydantic