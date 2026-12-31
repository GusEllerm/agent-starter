# Lab 2 — Tools That Touch the World

*CMSC 35370, week 2. Built in studio Monday January 11; due before class Wednesday January 13, 3:00pm — Wednesday is Bake-off 1, and this agent is your entry. Submission is individual: extend your own week-1 agent. Studio pairs and roles as in week 1.*

Your week-1 agent has one tool, and the tool is a toy. This week it gets two that aren't: a search over the scientific literature, and the ability to run code — real code, which is why it runs in a sandbox and not on your laptop. The loop doesn't change. What changes is that the model's mistakes now have somewhere to land.

## The task

Extend your week-1 agent (bring your own file forward; don't start over) so that:

1. **The ACTION line dispatches over a tool table.** `ACTION: <tool>(<args>)` is parsed once, generically, and routed by name — adding a tool becomes one function and one line in the system prompt, not another regex. Keep `calc`.
2. **`search_arxiv(query)`** returns the top three results — title, arXiv id, year — from the free arXiv API (`http://export.arxiv.org/api/query?search_query=all:<query>&max_results=3`; it's XML, and parsing three titles out of it is a regex, not a framework). No key needed.
3. **`run_python(code)`** executes the model's code in a container and returns stdout and stderr:

   ```python
   subprocess.run(
       ["docker", "run", "--rm", "-i", "--network=none",
        "--memory=256m", "--cpus=1",
        "-v", f"{os.getcwd()}:/work:ro", "-w", "/work",
        "python:3.11-slim", "python", "-"],
       input=code, capture_output=True, text=True, timeout=30)
   ```

   The flags are the lesson: no network, capped memory, your directory mounted **read-only**. The model's code gets stdout and nothing else.

Update your system prompt to list all three tools and — this part you will have to work out — to make the model *chain* them when a task needs more than one.

**Never run model-written code outside the sandbox.** Not for debugging, not once, not "just this line." Week 6 is dedicated to what happens to people who do.

One wrinkle you must handle: in the bake-off, your whole agent already runs inside the course sandbox (no network, read-only, resource-capped), where docker does not exist. The harness sets `AGENTS_SANDBOXED=1` there — when you see it, `run_python` may execute directly (`subprocess.run([sys.executable, "-"], ...)`) because the jail is already around you. On your laptop that variable is never set, and the docker path is the only acceptable one.

## Before your first run: the prediction

`lab2/PREDICTION.md` in your work repo, two sentences, before anything executes: where does the three-tool agent fail first (dispatch? the model inventing a fourth tool? XML parsing? Docker?), and what will the lab cost in tokens. Your week-1 miss is your calibration data; use it.

## Done when

```
python smoke_test.py --lab2 yourfile.py
```

passes: the check writes a `data.csv` of random numbers into your lab directory and asks your agent for the mean of its second column. The agent has to discover the file's shape and compute — guessing is statistically impossible, and `calc` alone won't reach it.

## What to submit (by Wednesday 3:00pm, in `lab2/`)

The agent file, `PREDICTION.md`, and `WRITEUP.md` (≤200 words): what failed first against your prediction, what it cost, a link to one trace showing a **two-tool chain**, and the sentence you added to your system prompt that made chaining work.

## Practical notes

- Models often quote the code argument — `ACTION: run_python("print(1)")` — and if you pass the quoted string straight to Python, it evaluates a string literal and prints nothing. Decide how your parser treats this; it is a parsing decision, not a model bug, and your trace will show you the moment it bites.
- `docker pull python:3.11-slim` before studio, not during it; the room's network at 3:20pm is a shared resource.
- The arXiv API throttles: one request per three seconds is polite and sufficient. If your agent loops on search, that's your stop-condition lesson back for a second visit.
- Budget: well under $1. The expensive failure mode is a chain that re-searches instead of reusing its observations — watch the trace.
- Wednesday's bake-off runs your `agent.py` on the shared harness against tasks you haven't seen, under your own key. The class predicts the leaderboard first.

## Stretch (optional, ungraded)

Give your agent a budget guard: count tokens per run (the gateway returns usage on every call) and make the agent stop itself with a `FINAL: out of budget` once it crosses a limit you set. This is week 3's material arriving early — you will meet the course's governor from the other side.

**The cost challenge, continued.** The reference agent passes the lab-2 check in about 3,800 tokens. Getting under 2,000 takes actual surgery: truncate what an OBSERVATION feeds back, stop re-reading files the agent has already seen, make the system prompt earn each line. Record your best in the writeup — and remember Wednesday's bake-off breaks ties by spend: six-for-six cheap beats six-for-six expensive.
