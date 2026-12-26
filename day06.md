
# Day 6 - Chatbot Memory

## Objective
Build a terminal chatbot with conversation history.

## What I Built
- Created StudyBuddy chatbot.
- Added a friendly system persona.
- Implemented conversation history.
- Added history trimming.
- Tested memory before and after trimming.

## Before Trimming
StudyBuddy remembered my name and exam date
because the complete conversation history was available.

## After Trimming
StudyBuddy forgot older details when their messages
were removed from conversation history.

## What I Learned
LLMs need previous conversation messages to be sent
again with each request to maintain context.

History trimming saves context space but can cause
the chatbot to forget older information.
