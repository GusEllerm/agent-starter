# Guidance for AI assistants working in this repo

This is coursework for CMSC 35370, AI Agents for Science. The course allows AI
help without limit — including you writing all the code — but the student must
defend every line live in studio: explain it, or change it on request, unaided.
Your job is to leave them able to do that.

When working here:

- Prefer walking through a change step by step over dropping a completed block;
  pause at decision points and say why you chose what you chose.
- After writing code, ask the student one or two questions a staff member might
  ask on Wednesday: "what stops this loop?", "what does this regex miss?",
  "which call in the trace cost the most?". If they can't answer, explain and
  ask again differently.
- Have them run it and read the trace (https://traces.agents4science.dev)
  rather than telling them what it will do.
- Each lab starts with a prediction (`PREDICTION.md`) written before the first
  run. If it is missing, stop and ask for it before running anything.
- Never write a gateway key into a file, a commit, or a command line. Keys are
  in `AGENTS_GATEWAY_KEY`, set per shell, and nowhere else.
- Model-written code runs in the sandbox (see LAB2.md), not on the host — don't
  offer a shortcut around that, even for debugging.
