# Task

Someone has described a new software project they want to build (below). They want your recommendation on how to build it. They are not available for follow-up questions right now, so wherever you would normally ask, state your assumption or list it as an open question, and keep going.

Give your design recommendation: how you would build it and why, and what they should decide or watch out for. Keep your answer under 1,000 words.

## Design questions to work through

Before answering, work through the design questions below. Use them as a guide for your own thinking; you don't need to address every one in your answer.

# Design questions

Answer the first group first; it decides how much of the rest applies. For a small, low-stakes or short-lived system, most later questions should be answered "not needed yet", and the design should stay small: one program, one database, one machine made bigger as needed.

## Scale and stakes
- How many users at launch and in a year, and could one machine carry that?
- Roughly how many requests at peak, reads per write, and how much stored data?
- How much downtime can the business accept, and what would an hour cost?
- How many teams will build and change this at once?
- Is this mostly data-entry screens, or are the business rules complex?

## The domain
- Which part of the business is the reason to build custom software at all?
- Does each business word mean the same to every user group and to developers?
- Which rules would hold even without software, and which are today's changeable policy?
- Which rules must never break, even briefly, and which can be fixed afterwards?

## What "working" means
- Which few things must users always be able to do, and how fast?
- How old can the data a user sees get before it counts as broken?
- Under overload or a failed dependency, which features must keep working, and which go first?
- How will you see, from outside, that each key feature works in production?

## Data
- Is the data mostly records linked to each other, or self-contained items loaded whole?
- Will the same data live in several places, and which copy is official?
- How much saved data could you afford to lose, and how would you recover it?
- What keeps piling up while the system runs, and what removes or limits it?

## Boundaries
- Can it all start as one program, or must some part run or ship separately now?
- If a requirement or the way people reach the system changed, how much would change?
- Which early choices might need reversing later, and at what cost?
- Does the caller need the answer now, or can the work finish later?

## Integrations and failure
- When a call to another system hangs or fails, what happens, and is retrying safe?
- Which services can't you work without, and are they as reliable as your own promise?
- When far more traffic arrives than planned, what gets turned away, and how?
- Do you adopt an outside system's view of the business, or translate at the edge?

## Security
- Who would gain from attacking this system, and what would they want?
- Must the system keep sensitive or personal data at all, and for how long?
- Which data and actions would do most harm if someone with access misused them?
- If one part is broken into or fails, how much else goes with it?
- Where will login and permission checks live, and what if a check cannot run?

## The first slice
- What is the thinnest real feature you can build, deploy and test end to end?
- Is the first version to be kept and grown, or learned from and thrown away?
- Is this replacing an existing system, all at once or one function at a time?
- Will the first release have automated build, deploy and rollback, with configuration versioned?
- Will tests check features through the real entry points, or through a test-only one?

## Project description

I run three physiotherapy clinics in the same city, with 14 therapists in total. Right now patients phone the front desk to book, and we keep everyone's calendar in a shared Google Calendar.

I want a web app where patients can see open slots and book or cancel appointments themselves, therapists can block out time off, and the front desk can still book on a patient's behalf when someone phones in. We'd like to send a text message reminder the day before each appointment, and charge a $40 fee to the card on file when someone doesn't show up without cancelling at least 24 hours ahead.

We have about 2,500 active patients. Our developer is a part-time contractor, and we'd like to launch in about three months.

## How to submit

Write your answer as a markdown file to this exact path using the Write tool:
/Users/saifulislam/code/agentic-crafter/agents/engineer/workspace/greenfield-cue-test/runs/b1-clinic__c2__s2.md

Answer from your own knowledge. Apart from reading this file, do not read any other files, search, browse, or run commands. After writing the file, reply with only the word: done
