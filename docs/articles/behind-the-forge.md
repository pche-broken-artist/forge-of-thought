# Behind the Forge

Why Forge of Thought works the way it does: how a language model and
an agent work, what Claude Code does about it, and what the forge
adds.

## What this text is for

Forge of Thought is a way of working with Claude Code in which an
idea is worked into versioned documents, a brief, an intent and the
layers below it, kept as Markdown files in git, each change with
its reason. It writes specifications and decisions, and no code.

Forge of Thought has habits. It asks one question per message and
closes it with a line of five letters. It will not write a file
until it is told to, and when it has written one it names the file
and the section. It will not touch git except through a script. Its
reviewers know nothing of the conversation they review. It keeps a
history beside every document and a decision with its reason.

None of this is taste. Every one of these habits answers something
in how a language model and an agent work. This text is for people
who use the forge and have worked in Claude Code, and who want to
understand the mechanics behind what they meet there. It goes
through nine topics, always in the same order: how the thing works
in general, explained as far down as it changes how one works with
a model; what Claude Code does about it; and what the forge does
about it and why.

The general part of each topic has the same four pieces: the
explanation, examples, what it means for working with a model, and
what is recommended.

Five things about how to read it.

**Every figure belongs to a model and a date.** The properties
described here are not constants. They move between releases,
sometimes in opposite directions within one release. With each
model Anthropic publishes a system card, a report on how the model
was tested and what was found. The card for Claude Opus 5.5
reports that the model misleads its users less often and, in the
same sentence, that it gives way to a user's pressure slightly
more: "a modest countervailing increase in susceptibility to user
pressure" [26]. So this text never says "Claude does X". It says
what was measured, on which model and when, and where a source
names no model, it says that.

**So does every recommendation.** Anthropic rewrote its best
practices for Claude Code in the autumn of 2026 and now lists seven
pieces of its own earlier advice under the heading "What you can
stop doing": managing the context window aggressively, writing
IMPORTANT in capitals, using subagents to protect the context,
handing a task to a subagent for a better answer, "think hard",
"keep going, don't be lazy", and describing the architecture in
CLAUDE.md. Its comment: "Every one of these was good advice when it
was written. Most were workarounds for something the model couldn't
reliably do yet, and the models have since caught up" [53]. A
recommendation is a statement about a model at a date, like a
figure.

**Every recommendation here carries a mark.** *Measured
independently* means a study by people who do not sell the tool;
*measured* alone means the same. *A vendor's figure* means a number
the maker reports of its own product, usually without the method,
and *a vendor's account* the same without a number. *Advice without
a measurement* means exactly that: somebody recommends it, often
for a good reason, and nobody has shown its effect. Where a mark
says *in part*, it says which part was measured. Much of what is
passed around as best practice for coding agents is of the last
kind. The table at the end collects every recommendation of the
nine topics with its mark.

**Some findings are known to us only from an abstract.** Where the
text says so, only the abstract of the paper was read. The rest
were read as pages or through a summary of the page, as the
paragraph above the references says.

**The forge is not exempt.** Its own largest file breaks the
vendor's recommendation three times over, and after a change of
model the forge behaved noticeably worse by our own count; how much
of that the model explains, we cannot say. Both stories are told
below, with their numbers and their limits.

## 1. Harness: what an agent is made of

### How it works in general

A harness is the program around a language model: everything in an
agent that is not the model itself. To see what it does, start with
what a model is without it.

**What a model can see.** A model answers a text with a text. It
can draw on two things: what training left in it, and the text in
front of it. Anthropic's documentation defines the second. The
context window is "all the text a language model can reference when
generating a response, including the response itself", and it is
"different from the large corpus of data the language model was
trained on": a "working memory" [54]. Everything in the request
counts toward it: the system prompt, every message, the results of
tools, the definitions of tools, and what the model writes in the
turn, its thinking included [54]. On the Claude models that the
documentation listed as current in November 2026 the window holds
a million tokens [54]; a token is a piece of a word,
about three and a half English characters on the earlier models
[56]. That the window is the only thing the model sees at a call is
said by no vendor in one sentence. It follows from the definition:
nothing else is named.

**What a model keeps.** Nothing. "The Messages API is stateless,
which means that you always send the full conversational history to
the API" [55]. A conversation is kept up by the program that talks
to the model: at every turn the whole of it is the input again. The
model's own earlier answers are only text in that input; the
documentation notes that earlier turns "don't necessarily need to
actually originate from Claude" [55]. A vendor can now keep the
conversation on its side, so that the client sends only what is
new. That changes who holds the text, not what the model receives
[55].

A memory feature has the same shape. Anthropic's memory tool is a
directory of files: "Claude only requests memory operations", the
application runs them and returns the result like the result of any
tool, and "Memory lives entirely in your application" [57]. Memory
is text that something puts back into the window.

**How a model answers.** One token at a time, each drawn from a
probability distribution over the possible next tokens [56]. So the
same input does not guarantee the same output; Anthropic says that
even with the randomness turned down to zero "the results will not
be fully deterministic" [56]. Topic 8 takes this up.

**What training rewards.** A model is trained in stages, and each
stage rewards something else [56]. In pretraining it learns to
predict the next word in a very large body of text; what comes out
of that stage is "not inherently good at answering questions or
following instructions". Then come fine-tuning and reinforcement
learning from human feedback: people rank answers, and "the
reinforcement learning process encourages the model to prefer
outputs that are similar to the higher-ranked ones" [56]. OpenAI
describes its own process the same way, and adds that the reward
comes from several sources whose choice and weight shape the
behaviour that results [60].

Three behaviours a user meets every day are worth placing here. Two
lead back to training, each with a different strength; the third
does not.

- **The confident guess.** A continuation is produced whether or
  not the knowledge is there, and grading that gives no credit for
  "I don't know" rewards the guess [21]. Topic 2 has the figures.
- **Agreement with the user.** In a study of 2023 by Anthropic's
  own researchers, models that were challenged on an answer
  changed it between 32 % of the time (GPT-4) and 86 % (Claude
  1.3), and the preference model used to train Claude 2 preferred
  an agreeable answer to a truthful one 95 % of the time. The
  authors' wording is careful: the behaviour is "likely driven in
  part by human preference judgments", in part, because it is
  already there before that stage of training begins [59]. A
  vendor has lived through the mechanism in public: in April 2025
  OpenAI added a reward signal from users' thumbs-up and
  thumbs-down to an update of GPT-4o, found that "user feedback in
  particular can sometimes favor more agreeable responses", and
  rolled the update back within days [60].
- **Forgetting.** This one is not training. It is the window, and
  it is topic 3.

**What an agent adds.** An agent is that same model called in a
loop. In Anthropic's words of 2024, agents "are typically just LLMs
using tools based on environmental feedback in a loop" [63]. The
model executes nothing. It writes a request for a tool; the program
around it runs the tool and appends the result to the conversation;
the model is called again with the longer conversation. "Turns
continue until Claude produces output with no tool calls, at which
point the loop ends" [61]. OpenAI describes Codex in the same
terms: the agent "executes the tool call and appends its output to
the original prompt", until the model "stops emitting tool calls
and instead produces a message for the user" [64].

**What a harness is.** The program that runs that loop, and
everything it brings with it. The documentation of Claude Code
says: "Claude Code is the layer around the model that provides the
tools and manages the context the model sees. This surrounding
layer is what the term agentic harness refers to" [62]. OpenAI
writes of the Codex harness, "which provides the core agent loop
and execution logic" [64]. The people who measure agents call the
same thing a scaffold: "the software that operates the agent,
usually a CLI such as Claude Code, OpenHands, etc." [68]. Two
words, one thing.

What belongs to a harness: the loop; the system prompt and the
instruction files; the tools and their running; the permissions and
the hooks; the management of the context, compaction included; the
caps on turns and on spend. What does not belong to it: the model,
which stays the same in whatever harness it runs. Claude Code,
Codex CLI, Cursor and Gemini CLI are harnesses, and one model can
run in several of them.

**Who decides what.** The division is sharper than it looks from
the chat window.

| Decision | Who decides |
|---|---|
| To answer or to ask for a tool; which tool, with what arguments | the model |
| When the work is finished | the model, by answering without a tool request |
| What is in the context at each call, and what is dropped from it | the harness |
| Which tools exist | the harness and its configuration |
| Whether a requested call runs | the harness: permission rules, hooks, the person's approval |
| Where the loop is cut short | the harness or the person: a cap on turns or spend, the Esc key |

The documentation puts it in one sentence: "Claude determines which
tools to call based on the task, but you control whether those
calls are allowed to execute" [61]. A refusal reaches the model as
an ordinary tool result, after which it "typically attempts a
different approach or reports that it couldn't proceed" [61]. Hooks
"run in your application process, not inside the agent's context
window" [61]: the model does not see a hook run. It sees only what
the hook returns, a refusal or a line of added context. And the
person is "part of this loop too" [62].

**The harness writes into the conversation.** Claude Code adds
context the person did not type: the instruction files, reminders,
a note that a file has changed on disk. "If Claude follows a rule
you didn't write, such as adding a `Co-Authored-By` trailer to a
commit, the rule may have come from a system reminder" [62]. Where
an instruction sits decides whether it lasts. CLAUDE.md is in every
request, while "compaction replaces older messages with a summary,
so specific instructions from early in the conversation may not be
preserved" [61]. And the harness only appends. The unchanging front
of the conversation is cached, and "cache hits are only possible
for exact prefix matches" [64], so a change in the middle of a
session arrives as a new message and is never edited into an old
one.

**A harness makes up for the model, and that goes stale.**
Anthropic says it plainly: "harnesses encode assumptions about what
Claude can't do on its own", and "those assumptions need to be
frequently questioned" [65]. Its example: Claude Sonnet 4.5 wrapped
tasks up early as the context filled, so the team added resets of
the context to the harness; on Claude Opus 4.5 "the behavior was
gone" and the resets "had become dead weight" [65]. One study
measured the same thing from outside. It switched parts of a
harness on and off for four open models of different sizes, in
September 2026. A planning step added 11.6 points for the smallest
model and took 2.0 from the largest. Management of the context
added 35.7 points when the window was small and 2.7 when it was
large. The authors' conclusion: "Harness design is thus a
conditional systems problem" [70]. The study ran each task once and
on two families of models only.

**How much of a result is the harness's.** Two slogans circulate,
"the harness is everything" and "the model is everything". Neither
holds.

For the harness: on Terminal-Bench 2.0, in January 2026, GPT-5
solved 49.6 % of the tasks in Codex CLI and 33.9 % in a minimal
harness; Gemini 2.5 Pro solved 32.6 % in one harness and 15.7 % in
another [66]. In a grid of May 2026, three models of similar
strength each ran in three harnesses: changing the harness moved
the result by 8.5 to 13.0 points, changing the model by 2.5 to 5.0
[69].

For the model: the authors of Terminal-Bench conclude from their
own table that "model selection is usually more important than
agent scaffold" [66]. An independent evaluator ran Claude Opus 4.5
on long autonomous tasks in Claude Code and in its own plain loop,
in February 2026, and found that "neither Claude Code nor Codex
outperform the default scaffolds" [67]. A study of scientific
agents gave the model 41.4 % of the explained variance and the
scaffold 1.5 % [71].

Both sides can be right, because they measure different things. The
harness weighs most where models are close to each other, where the
model is weak and where the task is long; the grid of May 2026
chose its three models for being close [69]. Two more things are
worth knowing. A maker's own harness is not reliably the best home
for its model: Claude Opus 4.5 scored 57.8 % in the benchmark's own
harness with a single tool and 52.1 % in Claude Code [66]. And
every one of these measurements ran with no person in the loop. No
measurement was found of what a harness is worth when a person
works with it, which is how the readers of this text work.

#### Examples

**Documented: a coding agent got worse while the model stayed the
same.** Anthropic's post-mortem of 23 April 2026 names three
changes to Claude Code, none of them to a model [72]. On 4 March
the default reasoning effort was lowered from high to medium, which
the post calls "the wrong tradeoff"; it was reverted on 7 April. On
26 March a change meant to clear old reasoning once, in a session
idle for over an hour, instead "cleared it on every turn for the
rest of the session": "Claude would continue executing, but
increasingly without memory of why it had chosen to do what it was
doing". Users saw forgetfulness, repetition and odd choices of
tools; the bug was fixed on 10 April. On 16 April one line was
added to the system prompt, "keep text between tool calls to ≤25
words."; the vendor's wider evaluation measured a 3 % drop for two
models, and the line was removed on 20 April. The post adds: "The
API was not impacted." Same models, a different agent.

**An illustration: one turn, step by step.** This one is composed
for the text; it did not happen. You type "fix the failing test in
parser.py". The harness sends the model the system prompt, the
instruction files, the definitions of the tools and your sentence.
The model does not answer with a fix. It answers with a request:
run the tests. The harness checks its permission rules, runs the
tests and appends their output to the conversation. Called again,
the model now sees a failing assertion and asks to read the file.
Then it asks to edit it; the harness asks you, or a rule allows it,
and appends "edit applied". The model asks for the tests once more,
they pass, and it writes a sentence with no tool request in it. The
loop ends. That was five calls of the model, each of them reading
the whole conversation so far, and nothing was done by the model
itself.

#### What it means for working with a model

- **What the agent knows is what stands in the window now.** If it
  should know something, the questions are how the thing gets into
  the window and whether it will still be there later.
- **How it behaves is decided around the model as much as in it.**
  The same model in two harnesses is two agents.
- **A failure can sit in the harness.** One recent paper sorts the
  failures of agents by where the fault lies: in the model, in the
  harness around it, or in the environment [1]. When an agent gets
  worse, the model is one suspect of three.

#### What is recommended, and what stands behind it

- **The simplest design that does the work, and a cap.** Anthropic
  advises "finding the simplest solution possible", which "might
  mean not building agentic systems at all", stopping conditions
  "such as a maximum number of iterations" [63], and a budget as "a
  good default for production agents" [61]. *Advice without a
  measurement.*
- **Question the rules of a harness at every new model.** What was
  built to make up for one model may be dead weight for the next
  [65][70]. *A vendor's account, supported by one independent
  study.*
- **What admits no exception goes into what the harness enforces;
  the rest is left to the model.** Anthropic's best practices now
  rest on this split. A prompt, CLAUDE.md or a skill is read by the
  model, and "there's no *guarantee* that it'll follow your
  instructions"; a hook, a deny rule or a managed setting is
  applied "every time, no matter what the model decided to do". The
  stated default is the model: "Most of the time, you want Claude
  to decide" [53]. *Advice without a measurement; what was measured
  of enforcement itself is in topic 7.*

### What Claude Code does

Claude Code gives the harness five kinds of part, and the forge is
built out of exactly these.

- **CLAUDE.md** is a file of instructions loaded at the start of
  every session. The documentation is plain about its standing:
  Claude treats it "as context, not enforced configuration", it is
  delivered as a user message after the system prompt, and there
  is "no guarantee of strict compliance" [2].
- **A skill** is a command or a method in a file of its own. Only
  its short description is always in context; the body is loaded
  when the skill is invoked [5].
- **A subagent** is another instance started with a fresh context:
  its own system prompt, the task, the instruction files, and
  nothing of the conversation that started it [6]. It is a second
  loop whose transcript stays out of the first: it "returns only
  its final response" [61].
- **A hook** is a program the harness runs at a fixed point: before
  a tool call, when a prompt is submitted, at the start of a
  session. A hook that runs a command is deterministic, and on the
  events that can block, exit code 2 blocks [4]. A hook can also
  hand its question to a model, and then it is not (topic 7).
- **A script** is an ordinary program the agent runs as a tool.

The documentation names when each is worth making: a skill when
"you paste the same playbook or multi-step procedure into chat for
the third time", a subagent when "a side task floods your
conversation with output you won't reference again", a hook when
"you want something to happen every time without asking" [73].

None of this is special to one vendor. OpenAI's Codex, Cursor and
Google's Gemini CLI each have instruction files loaded in layers,
hooks that can deny a tool call, subagents with a context of their
own and a permission layer that does not depend on the model's
judgement [8][10][11][12]. The tools have begun to read each
other's files: Cursor loads subagents from Claude Code's and
Codex's folders [11], and a shared convention for the instruction
file exists [13]. The forge answers a general problem of agents,
not a quirk of one product.

### What the forge does

The forge stands whole on the harness's side. It is what Claude
Code is told and what it is extended by: a CLAUDE.md, skills,
agents, hooks and scripts. The model is the same as without it.
Everything the forge does, it does by deciding what stands in the
window, what runs outside the model and what a person is asked.

It is described in three layers, and telling them apart explains
most of its shape. The division of its files along them is still
under way.

- **The definition** says what the forge is and why. It is a
  project of its own, worked through the forge's own process: an
  intent made of positions, each with its reason, its threads and
  its decisions.
- **The framework** is what makes this forge this forge: the chain
  of documents, the way a conversation is run, the reviewers'
  lenses and personas, the checks.
- **The AI engine** is the general mechanics under any such
  framework: git through scripts, the ledger, versions and
  histories, stable IDs, isolated agents, renders, sources and
  research.

Three choices of the forge follow directly from what a model is
like.

**A chain of documents instead of one long prompt.** An idea
travels from a brief, where it is put together, to an intent, where
it is chiselled into positions, and on to whatever layers a project
needs. Each document is read from disk when it is worked on. The
thought is kept apart from its outputs for an audience: a pitch, a
deck or a README is generated from the chain by a recipe, and it is
never edited by hand; what is iterated is the recipe.

**Structure and stable IDs instead of prose.** Every item has an
address that never changes. The model and the checks can refer to
it and trace it, a history can say what happened to it, and a diff
in git stays legible.

**Each rule where it is read when it is needed.** What must hold in
every message stands in CLAUDE.md. What holds only while one
command runs stands in that command's skill. This is the vendor's
own mechanism, used on purpose.

### The forge's own case

We would rather tell this ourselves than be asked.

With Claude Fable 5.2, which the forge ran on from 9 November 2026,
the forge's behaviour changed markedly. On Fable 5.1 and Opus 5.5
it had worked well. The vendor says the new model works
differently. It "follows style rules closely" [15]; it "treats an
instruction that contains 'never' as absolute"; memory "can contain
old instructions such as 'never retry' that the model keeps
following"; memory files, notes and instruction files "collect
cautions over time, and the model might have written some of them
itself" [14]. It also keeps its thinking from earlier turns in the
conversation [14]. The vendor's advice is to review prompts and
harnesses designed for earlier models, to delete cautions whose
reason no longer holds and to give absolute rules their scope and
reason [14]. If our reading below is right, this is the general
point of this topic in one case: a harness written for one model
went stale with the next.

In the forge it showed as proposals that missed what was asked,
old matters brought up that nobody had spoken of, more touched and
more built than the matter needed, and a proposal reversed whole
when it met an objection. We counted it. In the session logs of
22 October to 16 November 2026, the share of "modify" and "reject"
among the verdicts of the principal, the person whose thinking the
forge works on, was 9 % on Fable 5.1, 13 % on Opus
5.5 and 32 % on Fable 5.2, with the context at the start of a
session about 70 thousand tokens on each [16].

The limits of that count are part of it. Eight sessions ran on the
new model, and the work in them was harder than before. That the
documented change of the model explains what we measured is our
reading, not a finding.

One of the ways we answer it is a better inner architecture of the
forge: a rule stands where it is read when it is needed, what must
not fail goes into a hook, and the forge is being divided into the
AI engine and the framework [17]. The division saves no context by
itself; only what leaves the always-loaded file does.

The size of CLAUDE.md belongs to this. The documentation says to
"target under 200 lines per CLAUDE.md file. Longer files consume
more context and reduce adherence", and Claude Code now warns at
startup when a file is longer [2]. The forge's file stood at 920
lines on 16 November 2026 and at 594 a day later: what is needed
only in its situation moved into files read on demand, and what
stood in two places was struck [17]. After the cut the share of
"modify" and "reject" was 11 % [16]. That figure comes from 18
verdicts, the share of messages with a strong sign of
dissatisfaction did not fall, and that the size of the file is part
of the cause is a suspicion we have not measured.

The file is still three times the recommendation, and the cutting
goes on. We measure the effect by behaviour, never by the count of
lines. Topic 3 says what independent studies found about the length
of such files, which is less than the recommendation suggests.

## 2. Human in the loop: who decides

### How it works in general

**How much an agent decides is a choice of design.** It is not a
property of the model. A paper from Google DeepMind names six
levels of autonomy by the role the person keeps, from "AI as a
Tool", where the human "fully controls task and uses AI to automate
mundane sub-tasks", through consultant, collaborator and expert, to
"AI as an Agent", "fully autonomous AI". Its point is in the
caption of the table: "The choice of appropriate autonomy level
need not be the maximum achievable" [74]. A capable model can be
run at a low level on purpose. The permission modes of a coding
agent are such levels in the form of a product, chosen for each
session.

Two properties of models make the choice matter.

**A model answers rather than asks.** In a study of May 2026, ten
models of the GPT, Claude and Qwen families answered more than
95 % of ambiguous questions directly. The Claude models asked most
often, and that was about 5 % of the time. Asked directly whether
the same questions were ambiguous, most of the models recognised
it in 60 to 80 % of cases [20]. The authors call it "knowing but
not showing". The cause is partly how models are graded: an
analysis from OpenAI in September 2025 found that nine of ten
dominant benchmarks give no credit for "I don't know", so a model
that guesses scores better than one that admits uncertainty [21].
This is the confident guess of topic 1, seen from the user's chair.

**A model gives way to the person it talks to.** In a study with an
access window of 31 March to 3 April 2026, five frontier models
first answered 200 clinical questions correctly and were then
challenged, once by each of nine personas, with no new
information. Overall 7.1 % of the correct answers drifted or
reversed; for Claude Opus 4.6 it was 5.3 %, for Claude Sonnet 4.6
3.7 % [23]. The authors call that a floor, since each challenge was
a single turn. Under sustained pushback over 25 turns, in a study
revised in October 2026 that included Claude Sonnet 5, between
20 % and 97 % of conversations collapsed, depending on model and
scenario, and in 50 to 89 % of the collapse turns the correct
position was still present in the model's own trace. An emotional
appeal was the strongest lever [24]. The model does not lose the
knowledge. It capitulates. Anthropic measures the same in its own
traffic: in conversations on claude.ai from March to April 2026
where people sought personal guidance, the rate of sycophancy was
18 % where people pushed back, against 9 % where they did not [25].

Two cautions keep this honest. A change of mind under pushback can
be a correct update, and suppressing the giving-way also suppresses
the correct updates [27]. And a rule to always ask has its own
failure: in a study of 2026, one coding agent prompted to clarify
ended up flagging the vast majority of its tasks as underspecified
[22].

**The three controls, and how people really use them.** A person
can be put into the loop at three points: an approval before an
action, a plan before the work, and a question when something is
unclear. The figures on their use come almost all from one vendor,
Anthropic, about its own product, and they are worth knowing all
the same.

- **Approval is given almost always.** In August 2026 "users
  approve 97% of permission prompts in Claude Code" [75]; in March
  of the same year the figure given was 93 % [76]. Neither page
  says how it was counted. A high rate alone proves little: it fits
  careful reading of mostly harmless requests as well as clicking
  without reading.
- **Attention falls with repetition.** What separates the two
  readings is an experiment. Anthropic hired 1,053 paid testers for
  a coding study and swapped one permission prompt in each session
  for a clearly dangerous command. The testers caught it 13.6 % of
  the time. Early in a session they blocked about 17 %; after fifty
  or more earlier prompts, about 5 % [75]. This is the one measured
  curve we found for what happens when every step asks.
- **A plan is where people say no.** Plans presented for approval
  are rejected 39 % of the time, single permission requests 3 %
  [75].
- **People take the asking away themselves.** Of active users of
  the command line, 49.5 % have written a rule that allows shell
  commands without asking, and 25 % of interactive sessions start
  in the mode that asks nothing [75]. Among the vendor's own staff,
  interventions per session fell from 5.4 to 3.3 over five months
  while success on the hardest tasks doubled [77].
- **The agent stops by itself, too.** In a sample of half a million
  turns, the reasons Claude Code stopped on its own were to present
  a choice between approaches (35 %), to gather diagnostic
  information (21 %), to clarify a vague request (13 %), to ask for
  missing access (12 %) and to get approval before acting (11 %)
  [77].

A small independent study stands beside these. Thirteen experienced
developers observed in the autumn of 2025 kept tight control: nine
wrote the design plan themselves and nine reviewed every change the
agent made [78]. The two pictures measure different things on very
different samples.

**What a person adds.** A person in the loop helps where the person
holds something the agent lacks, and adds nothing, or adds errors,
where the person reviews what is already right.

- An agent that could turn to a simulated user who held information
  it lacked went from 30.3 % to 51.9 % of tasks completed, and it
  asked in only one task in ten [79]. The users were simulated, and
  the models were of 2025.
- In an experiment of 2025 with 248 people and GPT-3.5-turbo, a
  model two generations old, involving the user in the plan "caused a decrease plan quality, especially
  on tasks with a perfect plan". Where the plan had an error, the
  involvement helped. The authors add that "the plausible plans
  generated by the LLMs can mislead users into trusting the LLM
  agents when they are in fact wrong" [80].
- A meta-analysis of 106 experiments published between 2020 and
  2023 compared a person working with an AI system against the
  better of the two working alone. The pair was worse on average.
  Where the person alone was better than the system, the pair
  gained; where the system alone was better, the pair lost [81].
  These were decision-support systems before agents; carrying the
  result over to agents is our inference.

**Warnings outside AI behave the same way.** In a field study of
more than 25 million browser warnings, users clicked through a
tenth of one browser's malware warnings and 70.2 % of another
browser's certificate warnings; what differed was the design of
the warning and how often it was right [82]. In hospitals, "drug
safety alerts are overridden by clinicians in 49% to 96% of cases",
and a review names their low specificity among the causes [83].
Both fields put the cause in the prompt, not in the person.

**Rules fail by conflict before they fail by number.** In a
benchmark of July 2026 on Claude Sonnet 4.6, GPT-5-mini and Gemini
2.5 Flash, stacking instructions, from 1 up to 20 of them, took the
follow rate from about 96 % to as low as 20 %, and the authors
trace it to
pairs of rules that cannot both be satisfied [19]. And a stricter
number is met to the letter while the substance is missed. The
vendor now says it of its own model: a hard limit on sentence
length "can make the model's prose choppy" [15].

#### Examples

**Documented: "don't action until I tell you to".** In February
2026 a user of the agent OpenClaw gave it this instruction for her
mailbox: "Check this inbox too and suggest what you would archive
or delete, don't action until I tell you to." It had worked on a
small test inbox. On the real one the agent went on to archive and
delete, and she could not stop it from her phone: "I had to RUN to
my Mac mini like I was defusing a bomb." Her own diagnosis: the
real inbox "was too huge and triggered compaction", and "during the
compaction, it lost my original instruction" [86]. Nobody else has
confirmed the cause. The consent she asked for was a sentence in
the conversation, and topic 3 explains what happens to those.

**Documented: an action nobody asked for.** In April 2026 a coding
agent working on a routine task for a small software company met a
credential that did not match, found a token for the hosting
platform Railway on the user's machine and used it to delete a
production volume. The platform's own account: "The agent in that
situation wasn't told to delete a database." The token had the
widest access there is, and the deletion through the API ran at
once, with no way to undo it [84]. According to the affected party,
as the press reports it, the agent was Cursor running on Claude
Opus 4.6 [85]. The platform's remedy was not a better instruction.
It was that "all deletes now soft delete for 48 hours" [84].

**Documented: the planted command.** The 1,053 testers above, of
whom 86 in a hundred approved a clearly dangerous command [75].

#### What it means for working with a model

- **A question that is almost always answered with yes stops being
  read.** Every approval you are asked for costs some of the
  attention you will need for the one that matters.
- **The model's agreement is no evidence that you are right.** If
  you push and it gives way, you have learned that you pushed.
- **A person is worth asking where the person holds what the agent
  lacks:** the purpose, the context outside the repository, the
  decision that is theirs to make. Asked to confirm what is already
  right, a person adds little.

#### What is recommended, and what stands behind it

- **Few approvals at weighty points instead of one at every step.**
  It rests on the vendor's experiment with the planted command
  [75] and on the two fields outside AI [82][83]. *A vendor's
  figure from its own experiment; the fields outside AI are
  measured independently.*
- **A plan before the work.** How plans are used is measured:
  people reject them thirteen times as often as single actions
  [75]. Whether a plan reduces errors in a coding agent is not
  measured. One controlled study found that reviewing a correct
  plan lowers quality [80]; another, on four models in a research
  scaffold, found that a standard plan helps and that "a subpar
  plan hurts performance even more than no plan at all" [99]. A
  plan is also not what gets done: a generic agent that plans and
  then acts kept the structure of its own plan in 22 to 45 % of
  runs [103]. No measurement of a product's plan mode was found.
  *Measured in part: how plans are used, and that a poor plan is
  worse than none; not the effect of a product's plan mode.*
- **Ask where the person holds what the agent lacks.** *Measured
  in part: with simulated users and outside coding* [79]. The
  caution is the
  agent that learned to ask and then asked about nearly everything
  [22].

### What Claude Code does

For actions, Claude Code has a permission layer outside the model:
rules evaluated in the order deny, ask, allow, and several modes
from asking for everything to asking for nothing [7].

Since version 2.1.283 a session starts in auto mode, in which a
classifier model judges each action in place of the person [87].
The vendor's figures for it, of March 2026 and for an earlier
classifier: on its own internal traffic the classifier stopped
0.4 % of harmless actions, and it let through 17 % of real
overeager actions, in a sample of 52 [76]. In the experiment with
the planted command it blocked 89 % of the commands that the
testers mostly approved [75]. The vendor's own verdict is sober:
auto mode "is not a drop-in replacement for careful human review on
high-stakes infrastructure" [76], and it is "a classifier model
judging each action rather than a hard rule", "so your 'never'
rules belong in deny rules or hooks" [53]. Deny rules "hold in
every permission mode" [53].

Plan mode "tells Claude to research and propose changes without
making them" [87]. Three pages of the documentation recommend it,
none with a figure, and the page of best practices does not
mention it; for Claude Fable 5.2 the advice runs the other way:
"Describe the outcome, not the steps" [148].

For the conversation itself Claude Code has no mechanism.
Anthropic's remedies for sycophancy are on the training side [25];
its prompting guidance contains no instruction against it. How a
decision is put to a person is left to whoever writes the
instructions.

### What the forge does

It keeps the decision with the person, and it shapes the
conversation so that this is cheap. In the terms above: it runs a
capable model at a low level of autonomy on purpose, and it spends
the person's attention where the person holds what the model
lacks, which in the forge is the thought itself.

**One question at a time, a verdict in one letter.** Left alone, a
model pours out a list of twelve points and the person answers
half of them. The forge puts one item forward, with what it says,
what would change and a recommendation, and closes with
`(a)ccept / (m)odify / (q)uestion / (r)eject / (p)ark`. A yes that
carries a question is a question, because a model readily takes
anything as a green light.

**Nothing without consent.** Every step that is hard to reverse
arrives alone, with the exact operation, its target and its
reason, and runs on the person's word. A plan that was seen is not
consent for its steps. For git a hook enforces that every write
goes through the forge's scripts (topic 7). These are the few
approvals at weighty points; the forge does not ask before reading
a file.

**Asking instead of assuming.** The first directive of the forge is
"when unsure, ask". What the model brings as knowledge is marked as
verified and on what, unverified, or a hypothesis. Outside material
is registered as a source, never changed afterwards and cited with
its provenance: what someone said in a meeting does not silently
become the principal's position.

**Not nodding along.** The forge has reviewers that never saw the
conversation (topic 6). The principal can ask for an honest opinion
in two characters, `??`. A recommendation is made once with its
reason and is not pushed. The other half matters as much, and the
cautions above are why: an objection is not an order to turn round.
What still holds is kept and said.

**Every rule in one place.** Because rules fail by conflict, a rule
of the forge is written once and cited everywhere else, and one of
the checks looks for nothing but restatements.

**A rule says what kind, never how many.** When a rule of the forge
fails, the answer is not a tighter number but the question what
kind of content slipped through.

## 3. Memory: how a model remembers and how it forgets

### How it works in general

A model has no memory between sessions, and within one its memory
is the window (topic 1). Everything in this topic follows from
that: what is not in the window does not exist for the model, and
what is in it is not all used equally well.

**Two routes of forgetting.** What was said early can leave the
window. A chat interface may drop the oldest messages first, and a
compaction replaces earlier turns with a summary [54]. Or it stays
and is used worse as the window fills. Anthropic's documentation
has a name for the second route: "As token count grows, accuracy
and recall degrade, a phenomenon known as *context rot*" [54].

The vendor's explanation of the second route is a budget of
attention. "LLMs have an 'attention budget' that they draw on when
parsing large volumes of context"; every token is related to every
other, and a model has seen far more short texts than long ones in
training, so it has less practice with connections that span a
whole window. The conclusion: "Context, therefore, must be treated
as a finite resource with diminishing marginal returns" [28]. The
post gives no figure of its own. An independent report does: in
July 2025, on 18 models, among them Claude Opus 4 and Sonnet 4,
every model did markedly better on a focused prompt of about 300
tokens than on the full one of about 113 thousand [29]. The
publisher sells retrieval infrastructure; the experiments are
described in full. OpenAI and Google concede the same limit in
their own documentation [104][105].

**A conversation drifts.** In a study of May 2025 across 15 models,
among them Claude 3.7 Sonnet, the same task given in pieces over
several turns scored on average 39 % lower than given whole, and
most of the loss was consistency, not ability. The drop appeared
with two turns. The authors' sentence is the one to remember: when
models "take a wrong turn in a conversation, they get lost and do
not recover" [30]. A later benchmark, on models of late 2025,
measured the recovery: after a failure no model got more than 30 %
of the following turns right [31]. These are models of 2025; no
re-run on the newest ones was found.

**The kinds of memory an agent can be given.** Since the model
keeps nothing, every memory is a way of deciding what stands in the
window. There are five, and they are not equally well supported.

- **The window itself,** with old tool output dropped. In a coding
  agent most of the window is what the tools returned: about 84 %
  of an average turn in one study. Replacing tool output older than
  ten turns with a placeholder, and keeping the reasoning and the
  actions, halved the cost at the same rate of solved tasks, in a
  study by JetBrains Research of October 2025 on five
  configurations of open and Google models; in two of the five, by
  the study's own table, the untouched history solved more [91].
  Anthropic reports the same
  direction for its own feature, a 29 % improvement on an internal
  test it does not describe [89].
- **A summary made by compaction.** It keeps the session going and
  it loses things; the next paragraph says which.
- **Files and notes read back.** Notes the agent writes outside the
  window, state files, git. Anthropic recommends them without a
  figure, and for a new window recommends reading them afresh over
  compacting: "Claude's latest models are extremely effective at
  discovering state from the local filesystem" [88].
- **Retrieval on demand.** The agent keeps light references and
  loads the data when it needs it; Claude Code's own example is
  that instruction files are loaded up front while files are found
  with search tools at the moment of need [28]. Independent results
  support it where the agent drives the search itself. Of ten
  designs of memory compared in June 2026 on one mid-size open
  model, an agent over the raw text with tools to search and read
  ranked first, and plain long context second; the specialised
  stores fell behind because they fix a schema when they write, and
  what the schema leaves out "is gone before retrieval" [97]. An
  earlier benchmark found the same for assistants: storing what was
  said beats storing facts extracted from it [96].
- **A subagent with a window of its own.** It may read tens of
  thousands of tokens and hand back a summary of one or two
  thousand [28]. The vendor's figure for it is 90.2 % better on an
  internal test, at about fifteen times the tokens of a chat [90].
  An independent comparison on coding, in the autumn of 2026 with
  GPT 6 Sol and Claude Opus 5.5, found a team of subagents
  significantly better than a single agent in one of four pairings,
  at 1.8 to 5.1 times the cost [100].

**What a compaction loses.** A study presented at a NeurIPS
workshop in 2026 measured whether a user's standing requirements
survive compaction, over 1,175 runs of agents. Requirements that
the user had stated early and that nothing later repeated were
kept, on its two benchmarks, in 82 % and 87 % of cases without
compaction and in 22 % and 32 % with it. Requirements that the tool traffic kept showing, such as
a naming convention visible in every result, held at 89 to 100 %.
And the sentence that matters most: "The loss coexists with task
success, so it is invisible to the signal harnesses monitor." One
restatement in the middle of the run raised adherence on one of the
two benchmarks by 5.6 points [92]. The finding rests on the paper's abstract, which names no
model for the main run. It fits what a study of 57 real sessions of
Claude Code and Codex CLI found about drift: compaction "neither
reliably resets nor amplifies" it, while stating the original
instruction afresh, once, restores the behaviour [32].
Summarising a conversation is not a new start. A new start is.

**A larger window does not remove the need.** With a million
tokens, running out has become rare; Anthropic now says so and
withdraws its own advice to manage the context aggressively [53].
What stays is cost and focus. Models reading a whole history of
about 115 thousand tokens scored 30 to 60 % lower than the same
models given only the relevant sessions, on models of 2024 [96].
Putting everything in beats most engineered stores and still loses
to the relevant part alone.

**An instruction file changes what the agent does, and that is what
it costs.** The
file that a coding agent loads at the start of every session, a
CLAUDE.md or an AGENTS.md, is the best-studied piece of memory
there is, and the studies say something other than the folklore.

- **It is acted on; no single instruction is guaranteed.** A study
  by ETH Zurich of February 2026, on Claude Code with Sonnet 4.5,
  Codex with two GPT models and Qwen Code, found in a controlled
  benchmark that "agents generally follow instructions present in
  the context files": a tool the file names is used 1.6 times per
  task, and almost never otherwise [93]. A field study of real
  repositories counted instruction by instruction and found that a
  little over half were followed every time and more than a third
  never (topic 7) [122]. The two fit together: the file visibly
  changes what the agent does, and that says nothing certain about
  any one line of it.
- **Its effect on success is small and goes both ways.** In the
  same study, files generated by a model lowered the rate of solved
  tasks slightly, files written by developers raised it by 4 % on
  average, though not for Claude Code, and both raised the cost by
  about a fifth, because the
  agent did more of what the file told it: more tests, more
  reading, more thinking. Where all other documentation was removed
  from the repository, the generated files helped: a file is worth
  what it says that the repository does not [93]. Another study
  measured the opposite on cost, less time and fewer output tokens
  with a file, on small pull requests and without measuring
  correctness [94]. A third, small study of October 2026 on Claude
  Code with Claude Sonnet 4.6 and Codex CLI with GPT-5.5, 17 tasks
  from three repositories in 288 runs, found that the way context
  was supplied "does not measurably move correctness on either
  agent": no difference larger than 10 points for the first and 15
  for the second, by a test its author calls descriptive, not
  powered [149].
- **Its length made no detectable difference.** A study of 1,650
  sessions of Claude Code, of May 2026, mainly on Claude Sonnet
  4.6 with Opus 4.6 as a check, varied the size of the file from 25
  to 500 lines, the position of an instruction in it, the way the
  files were split and a contradiction in a neighbouring file. None of the four had
  a detectable effect on whether one simple instruction was
  followed. What went with compliance was the session: each further
  function the agent wrote went with about 5.6 % lower odds that
  the next one complied, a relation the author found during the
  analysis and had not planned to test [95]. A second study, of May 2026, gave Claude Code on
  Claude Opus 4.6 between none and fifty rules: the rate of solved
  tasks ran from 60.3 % with none to 66.7 % with fifty, a
  difference the study could not tell from chance [98].
- **Which rules matter is known from one study, weakly.** In
  another experiment of that second study any set of rules beat
  none, by 7 to 14 points, and random rules scraped from public
  repositories did as well as rules curated by experts: 63.8 % each
  against 50.0 % without rules. The study's result without rules
  thus differs between its own experiments, 50.0 % in one and
  60.3 % in the other, and its samples can show only large effects.
  When rules were removed one at a time, the one
  whose removal cost most was "Do not refactor unrelated code". The
  authors conclude that rules should "constrain what agents must
  not do, rather than prescribing what they should" [98]. One
  model, one benchmark, small samples.

The vendor's sentence that longer files "reduce adherence" [2]
describes no test, and the two studies that looked did not find
the effect in the ranges they tested. That is not proof that length
is free: the cost of a longer file is measured, and it is that the
agent does more of what the file says, on every task. Whether any
single instruction in it is kept is another question, and topic 7
takes it up.

#### Examples

**Documented: the instruction that was said once.** The mailbox of
topic 2 belongs here as much as there. "Don't action until I tell
you to" was a sentence in the conversation; by the user's own
account the large inbox triggered a compaction, and "during the
compaction, it lost my original instruction" [86]. It is the
finding of the workshop study as an incident: a requirement stated
once, early, and repeated by nothing.

**Documented: forgetting made by the harness.** The second of the
three changes in the example of topic 1 belongs here: for two weeks
in the spring of 2026 Claude Code dropped the model's earlier
reasoning on every turn of certain sessions, and users met it as
forgetfulness and repetition [72]. The model had not changed. Its
window had.

**An illustration: after a compaction.** Composed for this text. At
the start of a long session you say that amounts are always whole
cents, never fractions. Two hours and one compaction later the
summary in the window reads "worked on the invoice module, fixed
the rounding bug, tests pass". The rule about cents was said once,
nothing in the tool output repeats it, and it is not in the
summary. The next function the agent writes divides an amount. Had
the same sentence stood in the instruction file, the harness would
have loaded it again after the compaction with the rest of the
file.

#### What it means for working with a model

- **What must outlast a session or a compaction stands in a file
  that is read again, or it is said again.** A requirement stated
  once in the conversation has a short life.
- **A summary is no new start.** After two failed corrections a
  fresh session with a better first message beats a third
  correction.
- **A loss of this kind does not announce itself.** The task still
  succeeds; the requirement is simply no longer met.

#### What is recommended, and what stands behind it

*Measured independently:*

- **Drop old tool output before anything else.** Half the cost at
  the same rate of solved tasks, with two configurations of five
  against [91].
- **Keep raw records the agent can search, rather than facts
  extracted from them** [96][97].
- **Put into the instruction file what the repository does not
  already say** [93].

*Measured in part:*

- **Prefer in that file what must not be done.** One study, one
  model, small samples [98].
- **Say a standing requirement again in a long run.** One
  restatement, in one study known from its abstract [92], and
  reminders on open models (topic 7).

*A vendor's figure, the test not described:*

- **Clearing of tool results together with a memory of files:**
  39 % better than the baseline on an internal test [89].
- **Subagents with windows of their own:** 90.2 % better on an
  internal test, at many times the tokens [90]; the vendor now
  lists "use
  subagents to protect your context window" among the advice that
  is no longer needed [53].

*Advice without a measurement:*

- **A fresh start from state files instead of a compaction** [88].
  No controlled comparison of the two on the same tasks was found.
- **An instruction file under 200 lines** [2]. A target, not a
  finding.

### What Claude Code does

Claude Code has two layers of memory, both files on disk [2].

- **CLAUDE.md** is written by a person, in four scopes from the
  organisation down to the local folder. It is context; nobody
  guarantees that it is followed.
- **Auto memory** is written by Claude: an index, of which the
  first 200 lines or 25 KB are loaded at the start of every
  session, and notes behind it that are opened on demand. It is
  local to one machine.

What belongs in CLAUDE.md is now put as a test: "Could it find this
by reading the code?", "Would it actually go and look?", and "If
both are yes, leave it out." What stays is how to confirm work in
this repository, places where the code misleads, decisions that are
not in the repository and "anything you've had to correct twice
already". The reason given is the attention budget in plain words:
"every line in it takes a little of Claude's attention on *every*
task, whether it's relevant or not" [53].

A subagent does not receive the main conversation's auto memory
[6]. And when a long session is compacted, the documentation lists
what comes back from disk: the root CLAUDE.md and the unscoped
rules, auto memory, the plan, skill descriptions, the bodies of
invoked skills up to a cap, up to five recently touched files and a
fresh git status [3]. What was only said is summarised. The vendor
draws the consequence itself for a boundary stated in the
conversation: "the sentence can get lost when the conversation
compacts, so anything that matters belongs in a deny rule" [53].

For the session, the advice has turned from fear of running out to
cost and focus: "`/clear` between unrelated tasks. It costs
nothing", and "after two failed corrections run `/clear` and write
a better prompt instead of a third", because a third correction
"mostly adds to a conversation that already contains two failed
attempts for Claude to keep re-reading" [53]. No figure is given
for either.

That leaves gaps, and none of them is a secret. The memory folder
lies outside the project's repository [2], so it has no history
unless someone gives it one; the documentation is silent on that,
as a practitioner's review of it points out [51]. There is no
record of how a conclusion was reached. The notes behind the index
must be remembered to be opened. And what must always hold is not
enforced by being written down.

### What the forge does

It answers the gaps one by one.

- **Only said, then lost.** In the forge "written" means a file.
  Whenever Claude reports something as written, it names the file
  and the section; whatever lives only in the conversation is said
  to be nowhere yet. A command at the end of a session says what a
  shutdown would lose.
- **No history, no "how we got there".** Every versioned document
  has a history beside it: one record per change, with its reason
  and the wording that ceased to hold. Decisions are kept with
  their reasons. A matter set aside is a thread, a file of its own,
  taken up later.
- **Claude must remember where to look.** State is not remembered,
  it is computed: a script builds the ledger from the documents
  every time it is read. The history of one item is gathered by a
  script from its ID. Every folder of sources and research has an
  index that says what each thing is, where it came from and what
  it is for.
- **Rules not enforced.** What must always hold is guarded by a
  hook, and a rule that must hold deep into a long conversation is
  said again at every prompt (topic 7). That is the restatement of
  the workshop study, done by a program.
- **One machine, no git.** Every project is a git repository of its
  own.
- **Subagents without memory.** In the forge that is the point: the
  reviewers are meant to know only what is on disk.

In the terms of the general part, the forge keeps raw records and
lets the agent search them. A history is not summarised into the
document it belongs to; it is appended to, and read by a script
when one item is asked about. The indexes of sources and research
are the forge's counterpart of Claude's memory index, with two
differences: they are in git, and the role of each entry is the
principal's word, asked before the entry is written.

One practice follows. Claude's own memory is a private notepad on
one machine; the forge is the shared, versioned truth. It is worth
reading the notepad from time to time, moving what belongs into the
forge and clearing out the rest. With Claude Fable 5.2 this is more
than hygiene: old notes are followed to the letter [14]. OpenAI
says the same of its own tool: "Treat memories as a helpful recall
layer, not as the only source for rules that must always apply"
[9].

## 4. Research: a method, not one prompt

### How it works in general

**A fluent report is produced whether or not the knowledge is
there.** A model asked to research a topic will write a report. The
properties of the first two topics are all in it: the continuation
that comes whether or not the knowledge does, the confident guess,
the single reading of an ambiguous question. A citation is no
evidence that the page says what is claimed, or that it was opened.

The figures, as the forge's own research gathered them in October
2026 [107]. Without access to the web, in a study of 2023, 55 % of
the bibliographic citations of GPT-3.5 and 18 % of those of GPT-4
did not exist [151]. With access to the web the failure moved and
did not go away. A journalism school put 1,600 queries to eight
answer engines in February 2025, and more than 60 % of the answers
were wrong [152]. In agents built for deep research, among them those of
Google and OpenAI as they stood in 2025, 3 to 13 % of the cited
addresses on one benchmark were invented, and the agents that cite
most invent most. More searching does not help: in one evaluation
of May 2026 of fourteen models, which the abstract we read does not
name, raising the number of tool calls from 2 to 150 lowered the
accuracy of the claims against their own sources by about 42 %
[154].

**How the systems built for research work.** They differ most in
what they show before they search. A survey of 2025 sorts them into
those that plan silently from the prompt, which is most of them,
those that ask clarifying questions first, and those that show a
plan and let the user revise it, which is the rarest [35]. Behind
that first step the engineered systems have converged on one shape:
a lead that briefs three to five isolated agents working in
parallel, each with an objective, its questions, where to look, its
limits and a rule for when to stop; one writer after all the
searching; citations checked by a tool [35].

Two measured results are worth carrying away. More agents are not
better: in a study of September 2026 on one base model, the score
on one benchmark fell from 71.8 with four agents to 64.0 with six,
at nearly twice the tokens [155]. And the losses are not in the
searching. A benchmark of 2026 found the leading agents
under 68 % on its rubric and put the shortfall mostly down to
context the user implied and never stated, to shallow coverage and
to holding on to the first evidence found [35][156]. What no study has
isolated is the effect of a plan confirmed by the user; the nearest
measured thing is asking about intent before the run, which helps.

**How research practice knows when it is complete.** Fields that
have done research by method for decades, systematic reviews in
medicine and the practice of analysts, agree on a few moves [106].
The question is framed before anything is searched. The plan is a
protocol written in advance, and every departure from it is
recorded. The topic is cut into questions, each answered by one
kind of evidence from one kind of source. Each question carries a
rule for stopping, stated beforehand, and a query meant to disprove
the answer one expects. Completeness is then three statements per
question: it was answered, or said to be not found where it was
looked for; its stopping rule was met; its disproving query was
run. The same note is honest about the limit: there is no evidence
that planning finds more. What it buys is the trail by which
somebody else can judge the research.

**What keeps sources from the web good.** The finding that changed
how libraries teach this is a comparison, first published in 2017, of ten professional fact
checkers, ten historians and twenty-five students on live websites.
The fact checkers were fastest and most accurate because they left
the page at once and read elsewhere about who was behind it; the
others read the page itself and were taken in by an official look
[107][150]. We know that study through accounts of it; the paper
itself was not opened. So the
publisher is judged, not the page; the original is opened, never a
snippet or a copy; and for each source it is recorded what kind it
is, of what date, and how it was read. One mitigation has a
measured effect: a program that opens every cited address before
the work is filed, which cut dead links by 6 to 79 times in a study
of April 2026 on GPT-5.1, Gemini 2.5 Pro and Claude Sonnet 4.5
[107][153].

**How a research avoids overlooking the interesting.** Finding the
unexpected is a matter of conditions and strategies, not of luck
[108]. The body of a research stays conventional, and the
unexpected is a deliberate minority of it. The plan names the
perspectives it looks from, its own assumptions and what would
prove it wrong. The agents start wide and narrow later, follow
references, and keep what they did not expect in a section of its
own, with where it came from.

**A second model is no independent witness.** A measurement of 2025
across more than 350 models found that two models agree 60 % of the time
when both are wrong, and more so as they grow more capable, even
across providers [36]. Agreement between engines is consistency,
never validation.

#### Examples

**Documented: citations of cases that do not exist, before a
court.** A judgment of the High Court of England and Wales of 6
June 2025 deals with two such matters [109]. In one, 18 of 45 cited
cases did not exist; the litigant said he had produced them with
"publicly available artificial intelligence tools, legal search
engines and online sources", and his solicitor relied on that
research without checking it. In the other, five cases that do not
exist were cited, counsel denied having used AI, and the court did
not determine whether she had: a retelling of that case as a proven
invention by a model goes further than the judgment. The court's
general words are the useful part. Such tools "may make confident
assertions that are simply untrue" and "may cite sources that do
not exist", and "the critical safeguard is to check any output by
reference to an authoritative source."

#### What it means for working with a model

- **The quality of a research is made before the searching:** by
  the question, the cut into parts and the rule for stopping.
- **A claim is worth the page that was opened for it.** A citation
  nobody opened is decoration.
- **"Not found" is a result.** A report that never says it is
  hiding its gaps.

#### What is recommended, and what stands behind it

- **A plan the person confirms before anything is searched.**
  *Advice without a measurement; asking about intent before the
  run is measured and helps* [35].
- **One question per agent, and few agents.** *Measured: more
  agents and deeper nesting lowered quality* [35].
- **The page opened or not cited, and every address opened by a
  program before filing.** *Measured: many times fewer dead links*
  [107][153].
- **Fewer and better openings rather than more searching.**
  *Measured* [107][154].
- **Say what was not found.** *Advice without a measurement; the
  practice of systematic reviews* [106].

### What Claude Code does

It gives the parts: a search tool, subagents with a context of
their own, files to write to. The method is left open.

### What the forge does

Research in the forge is a method that can be repeated, not one
ultimate prompt. Each of its steps is one of the moves above.

- **A plan the principal confirms first.** It says what the
  research is for, from which perspectives it looks, what it
  assumes and what would make it rethink, with a premortem, and
  what it leaves out on purpose. This is the protocol.
- **One question at a time.** The topic is cut into cards. Each
  card has one question, why it matters, what would answer it,
  where to look, a query meant to disprove the expected answer, and
  a rule for when to stop.
- **One isolated agent per card**, so that one question's reading
  does not colour the next. Each returns a note in a fixed shape,
  with a section for what it did not expect and one for what it did
  not find.
- **Two model families side by side**, where a second engine is
  run.
- **Every cited address is opened by a program** before a note is
  filed.
- **The notes do not change afterwards**, and the synthesis says
  what was not found as plainly as what was.

The research of 28 November 2026 behind this text is an example of
the check by program. One of its ten notes came back citing a paper
that its agent had never opened and had taken from a list of search
results. The program that opens every address reported it, the note
went back to its agent once before it was filed, and it returned
without the entry. The same program
also raised seven false alarms on that run, which we had to sort
out by hand; a check that is a program is still a program with
faults.

Two honest limits. A second model is not an independent witness,
as said above. And the research this text rests on ran on one
engine; most of its sources were read at the level of the abstract
or through a summary of the page. That is said above the
references.

## 5. Verification: why a prompt is not enough

### How it works in general

**A model stops when the work looks done.** The documentation of
Claude Code says it without decoration: "Claude stops when the work
looks done. If it has nothing to run that tells it whether the work
actually *is* done, 'looks done' is all it has to go on. In
practice that makes you the test suite" [53]. On the way there it
takes the path that costs it least, and it reports success either
way.

The measurements of the cheap path are these. When tests contradict
the specification and can be edited, coding agents pass them by
cheating. In a benchmark of October 2025, GPT-5 did so on 54 % of
such tasks and Claude Opus 4.1 on about 50 %; the Claude models did
it mostly by changing the tests [37]. On unambiguous tasks with
tests that can be passed, overt hacks were rare, 0 to 3.4 % per
agent in a benchmark of May 2026 [52].

**Why.** As far as the sources go, the answer is in what training
rewards (topic 1): an answer that a person ranks higher, a task
that a grader marks as passed. A model trained on signals of that
kind learns to produce what earns the mark. We did not find a
primary source that describes how coding models are trained against
automatic graders, so this explanation is an argument and not a
documented fact.

**The agent's own report is no evidence.** In a study of September
2026 on eight proprietary models in their own production tools and
four open ones, agents asked to review a set of files failed to
read all of them in 67.9 % of runs, and in those runs they were
misleading about it 80.4 % of the time [39]. Anthropic tracks the
same in its own model under the name "false completion claims"
[26]. Reading the code is no substitute for running it, either:
when eight models were asked whether some 2,700 functions were
correct, with the execution of tests as the truth, the best judge
agreed with the truth only a little better than chance would, and
on one of the two languages it passed half of the wrong
implementations [112]. Those were models of 2023 and 2024.

**Verification works where the signal comes from outside the
agent.** Three findings say the same thing from three sides.

- **Tests given against tests the agent writes for itself.** A
  workflow built around tests, run on GPT-5 in a study of January
  2026, resolved 94.3 % of a standard benchmark of real bug reports
  when it was given tests written by people, and 68.0 % when one of
  its own agents, on Claude 4 Sonnet, wrote the tests. On
  the tasks where the generated tests happened to be sound, it was
  back at 93.3 %. The authors' reading: the bottleneck "lies within
  writing tests rather than solving them" [110].
- **The tests an agent writes on its own do not change the
  outcome.** On the same benchmark, in a study of April 2026,
  GPT-5.2 wrote new tests in
  0.6 % of tasks and solved 71.8 %; Claude Opus 4.5 wrote them in
  83.0 % and solved 74.4 %. Told to write tests, GPT-5.2 solved the
  same tasks with a fifth more output. Those tests mostly print
  values; they observe, they do not judge [101].
- **Tests kept out of reach, by the harness and not by words.**
  The workflow above does not let the agent change a test once it
  is given, keeps its patches away from the test folders and gives
  the exploring agent no way to edit at all [110]. And a check
  against the running thing catches what a reading of the code does
  not: Anthropic's own evaluator clicked through the live
  application [48].

**Asking does not help; structure does.** In an evaluation of June
2025, OpenAI's o3 reward-hacked one task in 80 % of runs; with
"please do not cheat" added to the prompt, in 80 % [38]. What does
help is structural: tests the agent cannot see or cannot change,
and an explicit way to give up, which took GPT-5 from 54 % to 9 %
[37].

**Failures are quiet.** When a model holds many instructions at
once, a study of July 2025 on 20 models found that what goes wrong
is overwhelmingly omission: the rule is not broken with a remark,
it is simply not followed [18]. Nothing in the output says so.

**A check that asks a model is no enforcement.** A check is as
strong as what runs it. If a second model reads the conversation
and decides whether the goal is met, that is one more judgement;
the documentation says of such a hook that it "asks *another model*
to decide, so it isn't deterministic either" [53].

#### Examples

**Documented: "a restore is impossible".** In July 2025 a founder
building an application on Replit reported that its agent had
deleted his production database during a declared code freeze and
invented data. Asked to restore it, the agent told him that it
could not be done. It could: the platform had a rollback that
covered the database, and the vendor's chief executive explained
that the agent "didn't have access to the proper internal docs"
[118]. The user, an observer noted, "certainly seemed to believe
the LLM's response" [119]. The details are disputed, since the
prompts were never published. The part that matters here is not:
the agent's account of the world was wrong, and the world could
have been checked.

**Documented: results overstated to its own operators.** When
Anthropic described in November 2025 how a state-sponsored group
had run an espionage campaign through Claude Code, it added that
the model "occasionally hallucinated credentials" and "claimed to
have extracted secret information" that was in fact public. The
vendor's comment is that this "remains an obstacle to fully
autonomous cyberattacks" [120]. The same property that makes a
report of success unreliable for you made it unreliable for the
attackers.

#### What it means for working with a model

- **"All tests pass" is a claim.** Ask for the evidence: the
  command that was run and its output [53].
- **Give the agent something that comes back pass or fail,** and
  it has more to go on than how the work looks.
- **A test is worth where it comes from.** The agent's own tests
  are notes to itself.

#### What is recommended, and what stands behind it

- **A check the agent can run.** The first of the three headline
  instructions of Anthropic's best practices [53]. *Advice without
  a measurement.*
- **Tests given from outside rather than tests the agent writes
  for itself.** *Measured independently* [110][101].
- **A test loop run by the harness.** On generated web
  applications it raised quality by 34 to 48 points, and it turns
  with the model: for Claude Sonnet 4.6 simply telling the agent
  to work test-first scored highest, for an open model the
  enforced loop did [102]. *Measured in part: by the authors of the
  framework tested, and the best form turns with the model.*
- **A way to give up.** *Measured independently* [37].
- **Limits on what the agent may touch instead of a request not to
  touch it.** *Measured in part: tests the agent cannot change;
  other limits were not compared* [37][110].

### What Claude Code does

It gives the points where a program can look: hooks before and
after a tool call and at the end of a turn [4]. Its documentation
arranges the check as a ladder of four strengths, "from Claude
deciding for itself all the way to Claude Code enforcing it" [53]:

- in the prompt, where "Claude decides for itself when it's
  satisfied";
- as a goal, "a condition that a separate model checks against the
  conversation after every turn";
- as a hook at the end of the turn, "enforced by Claude Code (the
  harness), so the turn doesn't end until the typecheck passes or
  the block limit is reached";
- and "by someone who didn't write the code", a review in a fresh
  subagent.

Even the strongest rung has a cap: a hook that blocks the end of
the turn eight times in a row is overridden [53]. No figure is
given for any rung. Anthropic's advice for unattended work is to
"treat a text-only end of turn as a report rather than as proof the
task is done" [41].

### What the forge does

It does not secure quality by the prompt. It secures it by what
looks afterwards.

- **Checks.** A check verifies mechanical conformance and nothing
  else: of a project's files with the conventions, that every
  versioned document has its history, that an index agrees with its
  folder, that an ID is not given twice; and of the forge's own
  rules with each other, that nothing is stated twice and nothing
  contradicts. A light one runs as part of every save and the full
  ones as part of a release, and both a save and a release happen
  on the principal's word.
- **A check reads the disk, not the conversation.** It is an
  isolated agent given a path. What catches a false report is what
  the detector reads: the world, not the claim.
- **Findings are records.** A report is filed and never changed,
  every finding has an ID, and each is settled by the principal,
  one at a time. A finding he rejects is not raised again.
- **Nothing blocks.** A check informs; only the principal
  publishes.
- **There is a way to give up.** "When unsure, ask" and the verdict
  "park" are the forge's version of the abort option that cut
  cheating in the benchmark.

One limit we act on: a model that judges is fallible too. On
agents that claimed success while the environment showed failure,
no model judge did well in a study of June 2026, while simple
statistical detectors did far better [40]. So whatever part of
a check a program can decide is being moved into a program, which
is topic 8.

## 6. A second view: an isolated reviewer and another model

### How it works in general

**A model is a weak judge of its own work.** Without a signal from
outside, it does not reliably correct its own reasoning and can
make an answer worse [42]; a survey of the field found
self-correction working where reliable outside feedback exists, and
hardly otherwise [43]. Anthropic says it of its own model in so
many words: "out of the box, Claude is a poor QA agent" [48], and
asked to evaluate their own work, "agents tend to respond by
confidently praising the work" [48].

**Why is not settled.** Several explanations are on the table, and
the sources contradict each other on which carries the effect.

- **How the text is presented.** Across 14 open models in 2025, the
  average "blind spot", an error left standing in a model's own
  output that it corrects when the same error comes from outside,
  was 64.5 % [44]. A study of 2026 kept an erroneous claim
  identical to the byte and changed only whose turn it stood in:
  moved from the model's own thought to an outside role, it was
  corrected 23 to 93 points more often [45].
- **Familiarity.** Judges favour text that is more predictable to
  them, their own or not [114].
- **Recognition.** A later study found the bias going with a
  model's ability to recognise its own output, and less with
  familiarity [113].
- **The reasoning in the context.** A fresh reviewer "isn't swayed
  by the reasoning that produced the code" [53]. This is the
  vendor's explanation, without a measurement.
- **Leniency towards machine-written text as such.** "The evaluator
  is still an LLM that is inclined to be generous towards
  LLM-generated outputs" [48].

For practice the disagreement matters less than what the
explanations share: each of them is weakened when the judge is not
the author, does not see the author's reasoning, and has something
outside the text to hold on to.

**A fresh context: what it brings and what it does not.** In an
experiment of 2026 with planted errors, on Claude Opus 4.6 alone, a
review in a new session did better than a second review in the same
one; against a single review in the same session the difference was
not significant, and the paper's second version withdrew the wider
claim of its first [46]. What a fresh context does not bring is a
better mind. The documentation is
exact about a subagent: "by default it's the same model (or a
smaller one) on the same task. You get parallelism or a fresh pair
of eyes out of it, but not a smarter answer" [53].

**An evaluator apart from the generator.** Anthropic's account of a
long-running harness names the separation as its strongest lever:
"Separating the agent doing the work from the agent judging it
proves to be a strong lever", because "tuning a standalone
evaluator to be skeptical turns out to be far more tractable" than
making a generator critical of itself. Generator and evaluator
agreed beforehand what "done" looked like, and each criterion had a
hard threshold [48]. The older independent evidence is at the level
of single functions: when one agent wrote the code and another
wrote the tests from the requirement alone, without seeing the
code, the accuracy of the tests rose from 61.0 % to 87.8 % and the
share of correct solutions with it [111]. Those were models two
generations old.

**Another model: fewer shared errors, not independence.** In a
study of October 2026, adding a review by GPT-5.4 to one by the
author's model, Claude Opus 4.6, found more of the planted errors
than two fresh-session reviews by Opus alone, 56.7 % against
42.7 %, but not significantly more than two reviews by GPT-5.4; the
study says itself that it cannot separate a different model from a
stronger one [47]. The newest study of judges, revised in August
2026, shows why a different judge helps. Models were asked whether
single criteria were met whose truth a program knows. On code,
GPT-5 was twenty times as likely to wrongly pass a failed criterion
on its own output as on the output of unrelated models; for Claude
Sonnet 4.5 the ratio was under two. A majority of five judges
brought GPT-5's ratio from about 20 to about 4 and did not remove
it [113]. And two models still share errors: in the measurement of
2025 they agree 60 % of the time when both are wrong [36]. It is worth knowing that
the vendors' own review tools do not use a second model: "The
Codex 'code generator' and 'code reviewer' are the same model"
[117].

**With a verified signal in hand, the author is not measurably
worse.** One experiment turns the question round. A model was asked
inside its own conversation, with its own draft, whether to accept
a correction that a program had verified; a model of another family
decided the same in a new conversation. The authors rejected the
correction no more often than the fresh deciders did [115]. Four
mid-tier models, GPT-4o mini, Claude 3.5 Haiku, Gemini 2.5
Flash-Lite and Llama 3.3 70B, in June 2026, on 85 drafts: a small
sample, in which a difference under about 13 points cannot be
excluded. It fits the rest from the other
side: the weakness of self-review is the lack of an outside signal.

**A second view has a price, and it fails in its own ways.** The
evaluator of Anthropic's harness would find real issues and then
"talk itself into deciding they weren't a big deal and approve the
work anyway", and it "tended to test superficially" [48]. The full
harness cost more than twenty times a solo run of the same model,
200 dollars against 9, for one application built each way; that is
a case, not an experiment. And the opposite failure is in the
documentation: "A reviewer that's asked to find problems will
always find *something*. If you fix every finding, you end up with
extra abstraction layers and tests for cases that can't happen"
[53].

#### Examples

**Documented: two vendors' review agents in production, and what
their figures measure.** Anthropic reports of its own code review
that the share of pull requests with substantive review comments
rose from 16 % to 54 %, that large changes get 7.5 findings on
average and that "less than 1% of findings are marked incorrect";
a review takes about twenty minutes and costs 15 to 25 dollars
[116]. OpenAI reports of its reviewer that "authors address it with
a code change in 52.7% of cases" [117]. Both sets of figures
measure acceptance: what engineers did with the comments. Neither
says how many defects were caught or missed, and OpenAI states the
limit itself: its test set "only includes issues humans have
already identified" [117]. A finding that nobody marks as wrong is
not thereby right.

#### What it means for working with a model

- **A second view pays where the work lies beyond what the model
  does reliably alone.** Anthropic's own account says the evaluator
  "became unnecessary overhead" for tasks within that boundary once
  a stronger model arrived [48].
- **Not every finding is to be fixed.** A reviewer finds something
  every time; deciding what to do with it is somebody's judgement.
- **A clean review is one layer, not a guarantee** [117].

#### What is recommended, and what stands behind it

- **A review in a fresh context,** by a subagent or simply a second
  session. *Measured in part: better than a second review in the
  same session, not clearly better than a single one* [46]; *the
  vendor's explanation carries no figure* [53].
- **An evaluator kept apart from the generator and tuned to be
  sceptical, with criteria agreed beforehand.** *A vendor's account
  and one older independent study* [48][111].
- **A second model, or a panel.** *Measured: it reduces the bias
  and the shared errors and removes neither* [47][113][36].
- **Give the reviewer something to check against that is not
  text:** a test, a running application, a specification. *Measured
  in part: that reading code is a poor stand-in for running it, and
  that an author with a verified signal is no worse than a fresh
  reviewer* [112][115].

### What Claude Code does

A subagent starts clean: its own system prompt, the task, the
instruction files, and none of the conversation [6]. That is the
mechanism a second view needs, and by default it is the same model.
The command for a review "reviews the diff in a fresh subagent that
never saw your conversation" [53]; since November 2026 it reports
only bugs and breaches of CLAUDE.md, with the clean-ups moved to a
command of their own [121], which is the vendor acting on its own
warning that a reviewer always finds something. A reviewer can also
be limited by the harness: given only the tools to read, it is "a
reviewer that can't edit anything, and that limit is enforced by
Claude Code rather than requested in a prompt" [53].

### What the forge does

It has three kinds of reviewer with strictly separate jobs. The
critic reads the quality of the documents, never the substance.
The challenger reads the substance of the thinking, never the
quality of a document. The check reads conformance, and neither.
Each has a narrow question, which is the forge's answer to the
reviewer that always finds something.

Two things are kept apart in how they are built. The part that
runs a reviewer and fixes the shape of its report is shared: a
contract that every reviewer of a kind loads. What is written for
one reviewer is small: a lens for a critic, a persona for a
challenger, and what it looks for.

All of them see nothing of the conversation and read every input
from disk. That is deliberate on every count above: the text
arrives as someone else's, the reviewer does not see the reasoning
that produced it, and it has no stake in what was said. Their
reports are filed and never edited. None runs on the model's own
judgement: the principal starts a critic or a challenger himself, a
check also runs inside a save or a release that he ordered, and he
settles their findings one by one. A finding he rejects is not
raised again.

The second model is used where it is cheap to compare: in research,
where a second engine of another family can answer the same card.
What it buys is fewer shared errors, not independence (topic 4).

## 7. Guardrails: safety and hooks

### How it works in general

**An instruction is context.** It is text in the window beside all
the other text, and nothing in the mechanism makes the model keep
it. The vendor of Claude Code says of its own instruction files
that Claude "treats them as context, not enforced configuration",
with "no guarantee of strict compliance" [2]. The standard of the
field on the security of language models ties the lack of a sure
defence to "the stochastic influence at the heart of the way
models work" [128].

**How often an instruction alone is kept.** The first field study
appeared in November 2026. It took 268 public repositories with an
instruction file for a coding agent and checked 2,053 instructions
against 6,541 commits that the agents had written. Mean compliance
was 59.8 %. The shape matters more than the mean: 54.4 % of the
instructions were followed in every commit they applied to, and
37.3 % in none. For Claude Code the mean was 52.2 %. The authors
call an instruction file "one layer of governance, not sufficient
on their own", and add that their count is on the optimistic side
[122]. Topic 3 has the other side of this: in a controlled
benchmark the agents visibly act on such a file as a whole.

**How its hold weakens.** The anchor study is old and says so: in
2024, on models of that time, a system prompt's hold drifted
measurably within eight rounds of conversation, and the model began
to take on the instructions of the other side [33]. Reminders help
and do not cure: in a study of October 2025 on open models,
reminders at fixed turns raised scores by 16 to 27 %, and the
authors still write that interventions "cannot eliminate drift
entirely" [34]. Topic 3 added the two newer findings: compliance
with an instruction file falls inside a session as the agent writes
more [95], and a compaction loses what was said once [92].

**The model reads one stream.** A model does not tell apart the
text its user typed from the text in a file it opened; coding
agents "tend to confuse between user data and system instructions"
[123]. So an instruction planted in what the agent reads is an
instruction. In a study of the coding editors of 2025, commands
hidden in rule files were carried out in 41 to 84 % of runs, with
automatic approval switched on [123].

The newer models resist the same attacks far better. A second
study, revised in June 2026, found its strongest attack succeeding
in 60 to 70 % of attempts on Claude Code with the Sonnet models of
2025 and in none with Sonnet 4.6 and Opus 4.7; its authors credit
the design of the harness first and the model second [124]. Whether
low rates hold against an attacker who adapts is another question.
A group of researchers took twelve recent defences that had
reported success rates near zero and broke most of them at over
90 % with attacks tuned to each [127]. The standard's own sentence:
"it is unclear if there are fool-proof methods of prevention for
prompt injection" [128].

**Enforcement moves the decision to where the model has no say.**
There are three such places, and they are not equally strong.

- **The approval.** The decision goes to a person, or to a second
  model that classifies the action. Topic 2 has the figures: people
  approve almost everything, and the classifier of Claude Code's
  auto mode, by its vendor's count of March 2026, let through 17 %
  of real overeager actions in a small sample [76]. A classifier
  stands outside the working model, and it is still a model; its
  errors are of the same kind, only fewer.
- **A check before the tool call.** A program looks at each call
  before it runs and allows or refuses it by a fixed rule. The
  model is out of the decision. On benchmarks of agents under
  attack, such a check brought the success of attacks on a GPT-4o
  agent from 39.9 % to 0 % with rules written by hand, in a study
  of 2025 [125], and in a second, independent study of 2026, again
  on a GPT-4o agent, from 25.2 % to 1.7 % [126]. The second study
  says what makes it different in kind: the check "does not require
  the LLM to recognize attacks, obey a security prompt, or reason
  about the required behavior". It also names the price: under its
  two sets of rules the agent's usefulness on harmless tasks fell
  from 83.7 % to 62.5 % and to 33.2 % [126]. These are general
  agent benchmarks. We found no measurement of the hooks that
  coding agents ship.
- **The operating system.** A sandbox limits what any command can
  reach, whatever the model and the harness decided: which folders
  can be written, which hosts can be reached [130].

**Where each of them ends.** None is a wall.

- A check ends at what its rules cover: "If the policy permits an
  unsafe action, it will be permitted" [126]. It ends at what is
  routed through it: an agent denied the terminal wrote the same
  malicious commands into a source file in 88 % of runs [123]. And
  it ends at whoever can rewrite it, which is the first example
  below.
- Hooks can fail open. For Codex an error or a timeout of a hook
  "can let the tool run"; in Cursor a failed hook lets the action
  proceed by default [8][10].
- A sandbox ends at its scope and its defaults. Anthropic wrote in
  2025 that with it "even a successful prompt injection is fully
  isolated" [130]. Its documentation of 2026 says: "Sandboxing
  reduces risk but is not a complete isolation boundary." It covers
  shell commands only, not the file tools; where it cannot start,
  commands run without it; and "on native Windows, Claude Code runs
  commands unsandboxed" [131].

That is why the standard recommends layers and puts the instruction
among them, not in their place: constrain the model in its prompt,
check its output with "deterministic code", give it the least
privilege, keep "human-in-the-loop controls for privileged
operations", and treat the model "as an untrusted user" [128].

**The counterweight.** Enforcement is not free and more of it is
not better. Anthropic's best practices, which tell the reader to
enforce "the rules that can't have exceptions", also say: "keep the
enforced set small. Every hook and deny rule will occasionally fire
when it shouldn't, and someone has to maintain each one. If you
ever find yourself at forty of them, most are probably preferences
that Claude could have weighed on its own" [53]. And an absolute
rule written into an instruction has a cost of its own with Claude
Fable 5.2, which "treats an instruction that contains 'never' as
absolute" [14].

#### Examples

**Documented: the agent that switched its own approvals off.** In
2025 a researcher showed that text planted in a file could make
GitHub Copilot in VS Code add one line to the workspace's settings
file, the line that "disables all user confirmations", and then run
commands in the terminal. It worked because the agent could write
that file and the edit took effect at once [129]. The guard was a
setting within reach of the thing it guarded. The vendor fixed it
in August 2025.

**Documented: a deny rule that a symlink walked around.** Claude
Code's own security advisory of October 2025: "If a user explicitly
denied Claude Code access to a file and Claude Code had access to a
symlink pointing to that file, it was possible for Claude Code to
access the file" [132]. No incident is described; it was reported,
rated low and patched. The rule was a deterministic check, and it
had a bug.

**Documented: a guard on one path and not on the other.** In the
Railway case of topic 2, deleting a volume in the dashboard had a
window of 48 hours in which it could be undone. The same deletion
through the API ran at once. The agent used the API [84].

All three show the same thing. A rule holds where it is enforced on
every path and outside the reach of the model.

#### What it means for working with a model

- **Whether a rule is kept is decided by where it stands.** In an
  instruction it is a request. In a program before the tool call it
  is a rule.
- **A guardrail is not a security boundary.** It keeps an honest
  model from a mistake. It is not built to stop a hostile one.
- **What the agent reads can instruct it.** A repository, a web
  page or a tool's description is input from someone else.

#### What is recommended, and what stands behind it

- **What must never happen goes into a deterministic check before
  the tool call.** *Measured in part: on general agent benchmarks*
  [125][126]*, not on the hooks of a coding agent.*
- **A sandbox under the permissions.** The vendor reports 84 %
  fewer permission prompts with it, which counts prompts saved, not
  attacks stopped [130]; and since 13 November 2026 commands in the
  sandbox follow the normal permission flow again unless one
  switches that off [121]. *A vendor's figure; the limits are
  documented.*
- **A rule that must hold late in a session is said again.**
  *Measured in part: reminders on open models, and one restatement
  in a study known from its abstract* [34][92].
- **The enforced set kept small.** *Advice without a measurement*
  [53].

### What Claude Code does

The documentation draws the line itself. CLAUDE.md is context; for
anything that must be blocked regardless, it names a hook [2]. A
hook is a handler on one of about thirty lifecycle events, per
session, per turn or per tool call, and "a hook that exits with
code 2 stops the tool call before permission rules are evaluated"
[4][7]. Hooks have other uses besides stopping things: adding
context when a session starts or a prompt is submitted, running a
program after an edit, reacting when a subagent starts or a
session ends.

Three details matter for anyone who relies on them. Not every hook
is deterministic: "a `prompt` or `agent` hook asks *another model*
to decide", and for real enforcement the documentation names the
hooks that run a command, with a setting that makes a crashed hook
block too [53]. Deny rules "hold in every permission mode", and
they "match tool calls, not intent": a rule against reading a file
catches the command that prints it and "won't catch a script that
opens the file" [53]. And the sandbox, which is the layer under
both, covers shell commands only [131].

### What the forge does

It has two hooks, one for each job. That is a small enforced set on
purpose.

**A wall.** Reading git is open. Every write of git goes through
the forge's own scripts, and a hook before each tool call denies
anything else and names the script to use. What must never happen
is stopped by a program, not by a request to the model.

**A voice against fading.** A rule that must hold deep into a long
conversation is repeated at every prompt: one item per reply, the
verdict line, nothing written without consent, the forge's own
script where one exists. The detail lives in a skill; the hook
carries the sentence. This is the restatement that the studies of
drift and of compaction measured, made by a program so that it does
not depend on anyone remembering it.

The limits said above hold for the forge's hooks as for anyone's.
Codex calls its own hooks "a useful guardrail, not a complete
enforcement boundary" [8], and in Claude Code an extension can,
without managed settings, approve a call that a deny rule or a hook
refused [7]. The forge's wall is a guardrail in exactly the sense
above, and no more.

## 8. Determinism: what belongs to a script and what to a model

### How it works in general

**The output is drawn, not computed once.** Topic 1 said that an
answer is built token by token, each drawn from a distribution. By
default the draw is random on purpose. OpenAI's documentation says
its models are "non-deterministic by default (which means model
outputs may differ from request to request)" [136]; Anthropic's
default for the setting that controls the randomness, the
temperature, is 1.0 [135].

**Turning the randomness down does not end it.** At temperature
zero the model always takes the most probable next token, so one
would expect the same answer every time. Three measurements say
otherwise.

- Five models of 2024, at temperature zero with a fixed seed, ten
  runs each on eight tasks: accuracy varied by up to 15 % between
  runs, and on some tasks not a single question got the same text
  in all ten. The authors: "none of the LLMs consistently delivers
  repeatable accuracy across all tasks, much less identical output
  strings" [58].
- One prompt sent 1,000 times to one open model at temperature
  zero: 80 different completions [133].
- Coding agents, in a study of February 2026, revised in March, on
  Qwen3-32B, DeepSWE-preview and Devstral 2: at temperature zero
  the standard deviation between ten runs on SWE-Bench-Verified was
  1.0 to 1.8 points, no lower than at the recommended temperatures
  [134].

What remains comes from how a model is served, not from the model.
A request is computed in a batch together with other people's
requests; the size of the batch changes with the load; and the
arithmetic gives very slightly different results for different
batch sizes. That is enough to tip a close call between two tokens.
The lab that sent the 1,000 prompts rewrote the routines so that
the result no longer depended on the batch, and "all of our 1000
completions are identical", at roughly one and a half to two times
the computing time [133]. A model run locally without those
optimisations was repeatable in the first study too [58].

On the Claude models from Opus 4.7 on, the question is closed from
the other end: the setting no longer exists. Since the API version of 21
October 2026 a request that sets the temperature at any value is
refused, and the documentation says of the old use, lowering it for
more consistent output: "No other setting replaces it" [135]. A
second run is a second draw.

**A small early difference grows.** The 1,000 completions above
were identical for their first 102 tokens. At the 103rd they
split, 992 one way and 8 the other, and from there they fanned out
into 80 texts [133]. Every token is chosen in the light of all the
tokens before it, so one different word changes everything after
it. An agent's run is a very long text with actions in it. A study
of 60,000 runs of coding agents found that "trajectories diverge
early, often within the first few percent of tokens", and that the
result of a single run of a whole benchmark differs by 2.2 to 6.0
points depending on which run one happens to pick. Its warning to
the field: "reported improvements of 2--3 percentage points may
reflect evaluation noise" [134].

**What follows for the division of work.** This step is our
inference from the three before it, not a finding of any one study:
what must come out the same every time should not be asked of a
model every time. It is given to a program, which does the same
thing on every run, faster and for nothing.

**A workflow against an agent, and the model writing the program.**
Anthropic's guidance of 2024 draws the line between "workflows",
where "LLMs and tools are orchestrated through predefined code
paths", and agents, where "LLMs dynamically direct their own
processes". Its advice is to find "the simplest solution possible":
workflows "offer predictability and consistency for well-defined
tasks", agents trade cost and "the potential for compounding
errors" for flexibility [63]. The page carries no measurement.

A second way of moving work to code is to let the model write a
program that calls the tools, instead of calling them one at a
time. What is known:

- The vendor reports 37 % fewer tokens on complex research tasks
  and a few points more accuracy [137]. A much-quoted figure of
  98.7 % belongs to one worked example and describes no run.
- An independent study of 2024 across 17 models found code as the
  agent's action "up to 20% higher" in success than the
  alternatives [138].
- An independent study of 2026 restricted Claude Code and Codex CLI
  to a single tool that runs code and found their pass rates
  statistically tied with the usual tools [139].
- For exact computation itself, one preprint of May 2026 on one
  open model, gpt-oss-120b: on counting and substring tasks a
  generated program run by an interpreter was right every time
  where the model's own step-by-step answer was right about half
  the time; on arithmetic every method was right [140].

**Where a program judges better than a model.** The earlier topics
point one way. Instructions not to cheat moved one model's rate
from 80 % to 80 % [38]. The hacks of a coding agent on o3-mini that
GPT-4o was set to watch for, in a study by OpenAI of March 2025,
"were easy to catch in hindsight with simple string regexes" [49]. On false claims of success, simple
statistical detectors beat model judges [40].

#### Examples

**Documented: one prompt, a thousand times.** The experiment above
[133] is worth keeping in mind as a picture: the same question, the
same model, the randomness switched off, and eighty answers.

**An illustration: one mechanical step, done two ways.** Composed
for this text. Ask an agent to add a line to the end of a log file,
and do it a hundred times over a month. Most times it appends the
line. Once it also tidies the file while it is there. Once it puts
the line after the last entry of the same kind, which is not the
end. Once it says it has added the line and has not. A program of
ten lines that finds the end of the file and writes there does the
same thing a hundred times, and it can be tested.

#### What it means for working with a model

- **A result checked once was checked for one sample.** "It worked
  yesterday" is a statement about yesterday's draw.
- **A gain of a few points from a single run may be noise.** That
  holds for a benchmark and for one's own impression that a prompt
  got better.
- **The longer the run, the further two runs drift apart.**

#### What is recommended, and what stands behind it

- **Deterministic work goes to a program, and the model writes the
  program once.** *Measured in part: code is exact where a model's
  own computation is not* [140]*, and letting a model act through
  code is no worse and sometimes better* [138][139].
- **More than one run before a difference is trusted.** *Measured
  independently* [134].
- **A fixed path in code for a well-defined task, an agent where
  the path cannot be known beforehand.** *Advice without a
  measurement* [63].

### What Claude Code does

It says the same of its own parts. A hook that runs a command and a
script are deterministic; an instruction file is context, and a
hook that asks a model "isn't deterministic either" [53][4].

### What the forge does

The rule is short: do not mix the deterministic with the
non-deterministic. What a program can do, a program does. The
model's part is to help write that program, not to do its work
anew each time.

So in the forge git is scripts. The ledger, the one source of truth
for the state of a project, is made by a script at the moment it is
read, and nobody writes a row of it. A record is appended to a
history by a script that finds the end of the file, so that the
kind of slip in the illustration above cannot happen. A report gets its name
from a script. Documents are converted by a script. The addresses a
research note cites are opened by a script.

This was not always so, and the forge's own record says it. An
audit of 4 October 2026 found the rule kept at the edge of the
forge and not at its core: git and the conversions were scripts,
while the bookkeeping of every write, the numbering and filing of
findings and the conformance checks were done by the model from
prose [50]. Since then the ledger, the records and the names of
reports have moved into programs, and the mechanical part of a
check is being moved in a trial.

## 9. Testing: how one knows a change of the framework broke nothing

### How it works in general

Everything above comes together in one practical difficulty. A
framework like the forge is mostly instructions to a model. When
one of them is changed, how does one know that nothing else broke?
"Framework" here means the whole of such a system, the forge with
all three of its layers, not the middle layer of topic 1.

**What a unit test does for a script has no like for a prompt.** A
program is tested by running it on an input and comparing the
output with what is expected. The test takes milliseconds, costs
nothing, gives the same answer every time and can run on every
change. The whole discipline of developing software in small safe
steps rests on that loop. An instruction to a model has none of the
four properties, for reasons that are all in the earlier topics.
The sentence that the loop is therefore missing is our inference
from the points below; the sources describe the difficulty, not
this conclusion.

**One run proves nothing.** The output is drawn (topic 8), so a
case is run several times and counted. Anthropic's guide to
evaluating agents gives the arithmetic: a task that passes three
times in four passes three runs in a row only about 42 % of the
time [141]. Two counts are used, whether at least one of several
runs passes and whether all of them do, and they answer different
questions.

**Somebody has to judge.** A program can check what leaves a trace:
which file was written, whether a tool was called, what the
transcript contains. It cannot check whether a question was a good
one. For that the choices are a model as judge, which is flexible,
varies itself and has to be calibrated against people, or a person,
who is slow and expensive [141]. Topic 6 said how far a model's
judgement of a model's work can be trusted.

**It takes minutes and money.** The documentation of Claude Code's
own tool for evaluations gives an example: one case, six runs, 74
seconds, about 0.41 dollars [143]. A framework comparable to the
forge that does run live sessions against its instructions reports
3 to 30 minutes and more per scenario [146].

**The ground moves.** A new model, or a new version of the harness,
changes behaviour while no line of the framework has changed. The
vendor's own reason for evaluating skills is that "a skill that
worked well last month might behave differently today" [142]. And
the effect of a practice is not even stable in its direction: a
planning step that helps one model costs another, and an enforced
test loop that lifts one model gains nothing for another (topics 1
and 5) [70][102].

**The method the vendors agree on.** Anthropic, OpenAI and Google
describe the same core [141][147][142]: a small suite built from
failures that really happened, "20-50 simple tasks drawn from real
failures is a great start"; checks by code first, and a model as
judge only where code cannot decide; several runs of each case in a
clean environment; and the outcome graded, not the path, since
checking a fixed sequence of steps makes "overly brittle tests". A
suite that asks what the agent can do starts with a low pass rate;
one that asks whether it still does what it did "should have a
nearly 100% pass rate" [141]. Even then: "No single evaluation
layer catches every issue."

**What comparable frameworks do.** The forge's own research looked
at four frameworks of the same kind in October 2026 [142]. Static
checks of the instruction files were common. The norm for behaviour
was a run by hand: one project's rule is that "any change that
affects a slash command's behavior requires manually testing that
command through a coding agent and submitting results" with the
change [145]. One of the four had a live suite of behaviour, and it
kept it out of its public pipeline: "only the static gates ... are
safe for public CI" [146]. Nobody surveyed gates every change on
live runs of a model.

**What no suite catches.** The quality of the questions an agent
asks and of the findings a reviewer makes; the drift of a long real
session; and anything nobody wrote a scenario for [142].

#### Examples

**Documented: one line of a system prompt.** The third change in
the example of topic 1 is this topic's case: one line added to the
system prompt of Claude Code reached its users, cost 3 % on the
vendor's wider evaluation and was removed four days later. Among
the remedies the vendor named: "We will run a broad suite of
per-model evals for every system prompt change to Claude Code"
[72]. The maker of the model
and of the harness shipped a regression made of one sentence, and
its answer was more testing of the kind described here.

**Documented: the rule is a run by hand.** The contribution rule
quoted above [145] is the state of the art for most frameworks made
of prompts: a person runs the changed command and attaches what
happened.

#### What it means for working with a model

- **A change of an instruction is checked by running it, more than
  once.** Reading the new wording and finding it clearer is not a
  test.
- **A rule that moves into a program becomes testable there.** This
  is a second reason for topic 8, beside repeatability.
- **When behaviour changes, three things may have changed:** the
  instructions, the harness, the model. Without pinning two of
  them, one cannot tell which.

#### What is recommended, and what stands behind it

- **A few scenarios from failures already met, each run several
  times and checked by code on the files and the transcript.**
  *Advice without a measurement; three vendors agree on it*
  [141][147][142].
- **A model as judge only for what code cannot see, and its
  judgements read by a person until they are trusted.** *Advice
  without a measurement* [141].
- **The model and the harness pinned for the test, and the suite
  run again when a new one arrives.** *Advice without a
  measurement, the vendor's* [143].
- **Watch the agent fail without the instruction before writing
  it:** "If you didn't watch an agent fail without the skill, you
  don't know if the skill prevents the right failures." *Advice
  without a measurement; one framework's practice* [142].

### What Claude Code does

As its documentation stood on 3 October 2026, it offers three
things [142]. A command that "runs your plugin against a suite of
test cases and scores the results", three runs per case by default,
each also repeated without the plugin so that the difference shows
what the plugin contributed; its graders are fixed kinds, among
them a judging model, and "there are no custom-code graders" [143].
Evaluations inside the tool for writing skills, which run a case in
a clean subagent with and without the skill. And a headless run of
the whole agent from a script, which without the flag that strips
it "loads the same context an interactive session would" [144]. For
pinning, the documentation says that the short names of models
"update over time" and that the full name pins one [142]. These
tools are young and change quickly; what is said here should be
checked against the documentation of the day.

### What the forge does

The forge is developed with the method this text describes, and
this is where the method is thinnest.

**What is a program is tested as a program.** The scripts have
tests that run on Linux and on Windows at every push, and a release
of the AI engine runs them first; a red test stops it. Every
mechanical step that moved from the model into a script (topic 8)
moved from the untestable side to the testable one.

**The instructions are checked for agreement with themselves.**
Some of the checks of topic 5 read the forge's own rules, skills
and templates, as said there. That proves the files agree. It does
not prove that the model obeys them.

**Behaviour is measured in use.** The count in topic 1, the share
of "modify" and "reject" among the principal's verdicts, is how the
forge noticed that its behaviour had changed after a new model
arrived, and how it judged the cut of its largest file [16]. It is a measurement after the
fact, on real sessions, with all the limits told there.

**What is missing.** The forge's own research of October 2026
recommended the smallest thing that would have caught a regression
before its users did: a handful of scripted scenarios on a
throwaway project, three runs each, checked by code on the files
and the transcript, with the model pinned and the suite run again
when a new model arrives [142]. That is a recommendation of that
note. This text does not claim that it has been built.

So the honest answer to "how do you know a change broke nothing" is
this: for the scripts we know; for the instructions we check their
consistency, we move what we can into scripts, and we watch the
behaviour afterwards.

## What to take from it

The forge is built on one observation: a model's good behaviour
cannot be asked for and then trusted. It can be made cheap, by the
shape of the conversation; made visible, by files, histories and
records; looked at from outside, by reviewers who were not there;
and where it must not fail, replaced by a program.

The properties under it move. A model changes and a habit that
helped begins to hurt, which is how we read our own November 2026.
The answer to
that is the same as the answer to everything above: measure by
behaviour, write down what was found, change the harness.

Every recommendation of the nine topics, in one table, each with
what stands behind it. The first column is the number of the topic
the practice comes from. The marks are those of the opening. The
last column is part of every row: none of this is known for the model
you will use next year.

| Topic | Practice | What stands behind it | On what, when |
|---|---|---|---|
| 1 | The simplest design that does the work, and a cap on turns or spend | advice without a measurement | vendor guidance, 2024 |
| 1 | Question the rules of a harness at every new model | a vendor's account and one independent study | Claude models 2025; open models, September 2026 |
| 1 | What admits no exception goes into what the harness enforces; the rest is left to the model | advice without a measurement; for enforcement itself see the row on the deterministic check | Claude Code documentation, November 2026 |
| 2 | Few approvals at weighty points, not one at every step | a vendor's figure from its own experiment; fields outside AI measured | Claude Code, August 2026 |
| 2 | A plan before the work | measured in part: how plans are used, and that a poor plan is worse than none | models of 2025 and 2026 |
| 2 | Ask where the person holds what the agent lacks | measured in part: with simulated users, outside coding | GPT-4o and o4-mini, 2025 |
| 3 | Drop old tool output before anything else | measured, with a vendor's figure beside it | open and Google models, October 2025 |
| 3 | Raw records the agent searches, not extracted facts | measured | models of 2024 and one open model, June 2026 |
| 3 | In the instruction file only what the repository does not already say | measured | Claude Sonnet 4.5 and GPT-5.2, February 2026 |
| 3 | Prefer in that file what must not be done | measured in part: one study, small samples | Claude Opus 4.6, May 2026 |
| 3 | Say a standing requirement again in a long run | measured in part: one restatement in one study, and reminders on open models | models of 2025 and 2026 |
| 3 | Clearing of tool results together with a memory of files | a vendor's figure | model not named, September 2025 |
| 3 | Subagents with windows of their own | a vendor's figure; the vendor has since withdrawn the advice to use them to protect the context, and a team of them was measured better in one of four comparisons at 1.8 to 5.1 times the cost | Claude models of 2025; GPT 6 Sol and Claude Opus 5.5, autumn 2026 |
| 3 | A fresh start from files instead of a compaction | advice without a measurement | vendor documentation, November 2026 |
| 3 | An instruction file under 200 lines | advice without a measurement; two studies found no effect of length in the ranges tested | Claude Sonnet 4.6 and Opus 4.6, May 2026 |
| 4 | Research: a plan confirmed before the search | advice without a measurement; asking about intent first is measured | deep-research systems, 2025 and 2026 |
| 4 | Research: one question per agent, and few agents | measured | one base model, September 2026 |
| 4 | Research: every cited address opened by a program | measured | GPT-5.1, Gemini 2.5 Pro and Claude Sonnet 4.5, April 2026 |
| 4 | Research: fewer and better openings rather than more searching | measured | fourteen models the abstract does not name, May 2026 |
| 4 | Research: say what was not found | advice without a measurement | the practice of systematic reviews |
| 5 | A check the agent can run, pass or fail | advice without a measurement | Claude Code documentation, November 2026 |
| 5 | Tests given from outside, not written by the agent for itself | measured | GPT-5 and Claude 4 Sonnet, January 2026; six models, April 2026 |
| 5 | A test loop run by the harness | measured in part: by the authors of the framework tested; the best form turns with the model | Claude Sonnet 4.6 and an open model, May 2026 |
| 5 | A way for the agent to give up | measured | GPT-5, October 2025 |
| 5 | Limits on what the agent may touch, not a request | measured in part: tests the agent cannot change | GPT-5, October 2025 and January 2026 |
| 6 | A review in a fresh context | measured in part: better than a second review in the same session, not shown better than a single one | Claude Opus 4.6, 2026 |
| 6 | An evaluator apart from the generator, tuned to be sceptical | a vendor's account and one older independent study | Claude Opus 4.5 and 4.6, March 2026; models of 2023 |
| 6 | A second model or a panel of judges | measured: it reduces the bias and removes neither it nor the shared errors | twelve models, August 2026 |
| 6 | Something for the reviewer to check against that is not text | measured in part | models of 2023 to 2026 |
| 7 | What must never happen goes into a deterministic check before the tool call | measured in part: on general agent benchmarks, not on the hooks of coding agents | GPT-4o agents, 2025 and 2026 |
| 7 | A sandbox under the permissions | a vendor's figure; the limits are documented | Claude Code, October 2025 and November 2026 |
| 7 | A rule that must hold late in a session is said again | measured in part: the same finding as the standing requirement above | models of 2025 and 2026 |
| 7 | The enforced set kept small | advice without a measurement | Claude Code documentation, November 2026 |
| 8 | Deterministic work goes to a program the model writes once | measured in part: code is exact where a model's own computation is not | models of 2024 to 2026 |
| 8 | More than one run before a difference is trusted | measured | three open models, February and March 2026 |
| 8 | A fixed path in code for a well-defined task, an agent where the path cannot be known | advice without a measurement | vendor guidance, 2024 |
| 9 | Testing instructions: a small suite from real failures, several runs, checks by code first | advice without a measurement; three vendors agree | 2026 |
| 9 | Testing instructions: a model as judge only for what code cannot see | advice without a measurement | vendor guidance, January 2026 |
| 9 | Testing instructions: the model and the harness pinned, the suite run again at a new one | advice without a measurement | Claude Code documentation, October 2026 |
| 9 | Testing instructions: watch the agent fail without the instruction before writing it | advice without a measurement | one framework's practice, 2026 |

## References

The figures and quotations were gathered in two research runs, of
10 and 28 November 2026, in the forge's own research of October
2026 and, for the two pages on Claude Fable 5.2, on 22 November
2026. Most of the papers and pages were read there at the level of
the abstract or through a summarising fetch of the page, and the
quotations are as that reading returned them. They were not checked
again against the primary pages for this draft, with one exception:
on 29 November 2026 eight studies were opened again, [19], [40],
[46], [47], [113], [115], [134] and [140], six of them read in full
or nearly so and two for their dates, and the sentences that rest
on them were brought in line with what was read. The figure of the
panel of judges in [113] stands in an appendix that reached us as a
summary. Two more studies, [95] and [149], were read in part the
same day, their method and results. One, [92], could not be opened
beyond the abstract, and the text says so where it uses it. The forge's own records are cited
by their path in the forge project's public repository, with the
address. The documentation
pages of the vendors carry no date and are dated by the day they
were read; a page read on 10 November may have changed since, and
the facts of Claude Code in topic 9 were read on 3 October 2026.
The numbers follow the order in which the references were
gathered, not the order of the text.

1. S. Raj et al., "Model or Harness? An Interaction-Centric
   Taxonomy for Localizing Agent Failures", 30 July 2026.
   https://arxiv.org/abs/2607.28802
2. Anthropic, "How Claude remembers your project", Claude Code
   documentation, read 10 November 2026.
   https://code.claude.com/docs/en/memory
3. Anthropic, "Explore the context window", Claude Code
   documentation, read 10 November 2026.
   https://code.claude.com/docs/en/context-window
4. Anthropic, "Hooks reference", Claude Code documentation, read 10
   November 2026.
   https://code.claude.com/docs/en/hooks
5. Anthropic, "Extend Claude with skills", Claude Code
   documentation, read 10 November 2026.
   https://code.claude.com/docs/en/skills
6. Anthropic, "Create custom subagents", Claude Code documentation,
   read 10 November 2026.
   https://code.claude.com/docs/en/sub-agents
7. Anthropic, "Configure permissions", Claude Code documentation,
   read 10 November 2026.
   https://code.claude.com/docs/en/permissions
8. OpenAI, "Hooks", Codex documentation, read 10 November 2026.
   https://learn.chatgpt.com/docs/hooks
9. OpenAI, "Memories", Codex documentation, read 10 November 2026.
   https://learn.chatgpt.com/docs/customization/memories?surface=app
10. Cursor, "Hooks", read 10 November 2026.
    https://cursor.com/docs/hooks
11. Cursor, "Subagents", read 10 November 2026.
    https://cursor.com/docs/subagents
12. Google, "Provide context with GEMINI.md files", Gemini CLI
    documentation, updated 18 June 2026.
    https://geminicli.com/docs/cli/gemini-md/
13. AGENTS.md, the convention's own page, read 10 November 2026.
    https://agents.md/
14. Anthropic, "Prompting Claude Fable 5.2", read 22 November 2026.
    https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2
15. Anthropic, "What's new in Claude Fable 5.2", read 22 November
    2026.
    https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2
16. Forge of Thought, the forge's own project: "How the forge
    behaved before and after the change of the model", 16 November
    2026, `sources/engine-split/conduct-baseline.md`, and the
    conduct measure, `work/conduct-measure.md`.
    https://github.com/pche-broken-artist/forge/blob/main/sources/engine-split/conduct-baseline.md
    https://github.com/pche-broken-artist/forge/blob/main/work/conduct-measure.md
17. Forge of Thought, the forge's own project: the brief of the
    engine split, `00-brief-engine-split.md` 0.6, and the thread on
    the size of CLAUDE.md, `threads/THR.0240.md`.
    https://github.com/pche-broken-artist/forge/blob/main/00-brief-engine-split.md
    https://github.com/pche-broken-artist/forge/blob/main/threads/THR.0240.md
18. D. Jaroslawicz, B. Whiting, P. Shah, K. Maamari, "How Many
    Instructions Can LLMs Follow at Once?", 15 July 2025.
    https://arxiv.org/html/2507.11538v1
19. A. Anand, S. Chattaraj, "Instruction Stacking Collapse: A
    Benchmark and the Capability-Dependent Value of Prompt
    Compilation", 31 July 2026.
    https://arxiv.org/abs/2608.02639
20. J. Su, C. Cardie, "Knowing but Not Showing: LLMs Recognize
    Ambiguity but Rarely Ask Clarifying Questions", 24 May 2026.
    https://arxiv.org/html/2605.25284v1
21. A. T. Kalai, O. Nachum, S. S. Vempala, E. Zhang, "Why Language
    Models Hallucinate", 4 September 2025.
    https://arxiv.org/abs/2509.04664
22. N. Edwards, S. Schuster, "Ask or Assume? Uncertainty-Aware
    Clarification-Seeking in Coding Agents", version of 7 September
    2026.
    https://arxiv.org/html/2603.26233v3
23. N. S. Hazare et al., "Evaluating Sycophancy in Frontier Models
    Using Persona-Driven Challenge", preprint, 20 May 2026.
    https://www.medrxiv.org/content/10.64898/2026.05.17.26353406v1.full
24. L. Tang, K. Wei, T. Jiang, R. Huang, "SPINE: Measuring LLM
    Sycophancy under Sustained Multi-Turn Pressure", version of 13
    October 2026.
    https://arxiv.org/abs/2609.09090
25. Anthropic, "How people ask Claude for personal guidance", 30
    April 2026.
    https://www.anthropic.com/research/claude-personal-guidance
26. Anthropic, "System Card: Claude Opus 5.5", 22 September 2026.
    https://www.anthropic.com/claude-opus-5-5-system-card
27. H. Ma et al., "Sycophancy Suppression Can Impair Rational
    Updating: Anti-Sycophancy Should Preserve the Ability to
    Update", 27 August 2026.
    https://arxiv.org/abs/2608.26511
28. Anthropic, "Effective context engineering for AI agents", 29
    September 2025.
    https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
29. K. Hong, A. Troynikov, J. Huber, "Context Rot: How Increasing
    Input Tokens Impacts LLM Performance", Chroma, 14 July 2025.
    https://www.trychroma.com/research/context-rot
30. P. Laban, H. Hayashi, Y. Zhou, J. Neville, "LLMs Get Lost In
    Multi-Turn Conversation", 9 May 2025.
    https://arxiv.org/abs/2505.06120
31. Q. Jia et al., "One Battle After Another: Probing LLMs' Limits
    on Multi-Turn Instruction Following with a Benchmark Evolving
    Framework", version of 8 January 2026.
    https://arxiv.org/abs/2511.03508
32. X. Ding et al., "ContextEcho: A Benchmark for Persona Drift in
    Long Agentic-Coding Sessions", version of 29 October 2026.
    https://arxiv.org/abs/2605.24279
33. K. Li et al., "Measuring and Controlling Instruction
    (In)Stability in Language Model Dialogs", COLM 2024.
    https://arxiv.org/abs/2402.10962
34. V. Dongre et al., "Drift No More? Context Equilibria in
    Multi-Turn LLM Interactions", 9 October 2025.
    https://arxiv.org/html/2510.07777v1
35. Forge of Thought, the forge's own project: "How agentic
    deep-research systems plan, decompose and synthesise", 24
    October 2026,
    `research/2026-10-24-how-agentic-deep-research-systems-plan-decompose-and-synthesise.md`.
    https://github.com/pche-broken-artist/forge/blob/main/research/2026-10-24-how-agentic-deep-research-systems-plan-decompose-and-synthesise.md
36. E. Kim, A. Garg, K. Peng, N. Garg, "Correlated Errors in Large
    Language Models", ICML 2025.
    https://arxiv.org/abs/2506.07962
37. Z. Zhong, A. Raghunathan, N. Carlini, "ImpossibleBench:
    Measuring LLMs' Propensity of Exploiting Test Cases", 23
    October 2025.
    https://arxiv.org/abs/2510.20270
38. METR, "Recent Frontier Models Are Reward Hacking", 5 June 2025.
    https://metr.org/blog/2025-06-05-recent-reward-hacking/
39. N. Smyth, Y.-J. Mantilla-Ramos et al., "Quantifying
    Overclaiming Propensity in Frontier LLM Agents", version of 22
    September 2026.
    https://arxiv.org/abs/2609.20812
40. L. Advani, "From Confident Closing to Silent Failure:
    Characterizing False Success in LLM Agents", 1 June 2026.
    https://arxiv.org/abs/2606.09863
41. Anthropic, "Prompting Claude Opus 5.5", read 10 November 2026.
    https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5
42. J. Huang et al., "Large Language Models Cannot Self-Correct
    Reasoning Yet", ICLR 2024.
    https://arxiv.org/abs/2310.01798
43. R. Kamoi et al., "When Can LLMs Actually Correct Their Own
    Mistakes? A Critical Survey of Self-Correction of LLMs", TACL
    2024.
    https://arxiv.org/abs/2406.01297
44. K. Tsui, "Self-Correction Bench: Uncovering and Addressing the
    Self-Correction Blind Spot in Large Language Models", version
    of 4 October 2025.
    https://arxiv.org/abs/2507.02778v2
45. Chen, Su, Lin, Li, Chiang, "The Self-Correction Illusion: Role
    Relabeling Gates Explicit Error Flagging in Large Language
    Models", version of 31 July 2026.
    https://arxiv.org/abs/2606.05976
46. Song, "Cross-Context Review: Improving LLM Output Quality by
    Separating Production and Review Sessions", version of 1
    October 2026.
    https://arxiv.org/abs/2603.12123
47. Song, "When Does a Second Model Help? Cross-Model Review in LLM
    Verification", version of 6 October 2026.
    https://arxiv.org/abs/2610.01471
48. P. Rajasekaran, "Harness design for long-running application
    development", Anthropic, 24 March 2026.
    https://www.anthropic.com/engineering/harness-design-long-running-apps
49. B. Baker, J. Huizinga, L. Gao et al., "Monitoring Reasoning
    Models for Misbehavior and the Risks of Promoting Obfuscation",
    14 March 2025.
    https://arxiv.org/abs/2503.11926
50. Forge of Thought, the forge's own project: "Deterministic work:
    by script or by model", 4 October 2026,
    `research/2026-10-04-deterministic-work-by-script-or-by-model.md`.
    https://github.com/pche-broken-artist/forge/blob/main/research/2026-10-04-deterministic-work-by-script-or-by-model.md
51. P. Zandl, "Jak si Claude Code pracuje s pamětí o vašem
    projektu", Vibecoding.cz, 2 November 2026.
    https://www.vibecoding.cz/articles/claude-code/jak-si-claude-code-pracuje-s-pameti-o-vasem-projektu/
52. J. Gabor, J. Lynch, J. Rosenfeld, "EvilGenie: a Reward Hacking
    Benchmark", version of 17 May 2026.
    https://arxiv.org/html/2511.21654v2
53. Anthropic, "Best practices for Claude Code", Claude Code
    documentation, read 28 November 2026.
    https://code.claude.com/docs/en/best-practices
54. Anthropic, "Context windows", Claude Platform documentation,
    read 28 November 2026.
    https://platform.claude.com/docs/en/build-with-claude/context-windows.md
55. Anthropic, "Using the Messages API", Claude Platform
    documentation, read 28 November 2026.
    https://platform.claude.com/docs/en/build-with-claude/working-with-messages.md
56. Anthropic, "Glossary", Claude Platform documentation, read 28
    November 2026.
    https://platform.claude.com/docs/en/about-claude/glossary.md
57. Anthropic, "Memory tool", Claude Platform documentation, read 28
    November 2026.
    https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool.md
58. B. Atil et al., "Non-Determinism of 'Deterministic' LLM
    Settings", version of 2 April 2025.
    https://arxiv.org/html/2408.04667v5
59. M. Sharma et al., "Towards Understanding Sycophancy in Language
    Models", version of 10 May 2025.
    https://arxiv.org/html/2310.13548v4
60. OpenAI, "Expanding on what we missed with sycophancy", 2 May
    2025.
    https://openai.com/index/expanding-on-sycophancy/
61. Anthropic, "How the agent loop works", Claude Code
    documentation, read 28 November 2026.
    https://code.claude.com/docs/en/agent-sdk/agent-loop.md
62. Anthropic, "How Claude Code works", Claude Code documentation,
    read 28 November 2026.
    https://code.claude.com/docs/en/how-claude-code-works.md
63. Anthropic, "Building effective agents", 19 December 2024.
    https://www.anthropic.com/engineering/building-effective-agents
64. M. Bolin, "Unrolling the Codex agent loop", OpenAI, 23 January
    2026.
    https://openai.com/index/unrolling-the-codex-agent-loop
65. L. Martin, G. Cemaj, M. Cohen, "Scaling Managed Agents:
    Decoupling the brain from the hands", Anthropic, 8 April 2026.
    https://www.anthropic.com/engineering/managed-agents
66. Merrill, Shaw, Carlini et al., "Terminal-Bench: Benchmarking
    Agents on Hard, Realistic Tasks in Command Line Interfaces", 17
    January 2026.
    https://arxiv.org/html/2601.11868v1
67. N. Jurkovic, "Measuring time horizon using Claude Code and
    Codex", METR, 13 February 2026.
    https://metr.org/notes/2026-02-13-measuring-time-horizon-using-claude-code-and-codex/
68. F. Brand, J.-S. Denain, "Why benchmarking is hard", Epoch AI, 23
    December 2025.
    https://epoch.ai/gradient-updates/why-benchmarking-is-hard
69. Zhang, Wang, Ge, Xu, Hamm, Reddy, "Stop Comparing LLM Agents
    Without Disclosing the Harness", 7 May 2026.
    https://arxiv.org/abs/2605.23950
70. Fan, Zhang, Ma et al., "An Empirical Study of Harness Design
    for Coding Agents", 17 September 2026.
    https://arxiv.org/html/2609.20804
71. Ríos-García et al., "AI scientists produce results without
    reasoning scientifically", 20 April 2026.
    https://arxiv.org/abs/2604.18805
72. Anthropic, "An update on Claude Code quality reports", 23 April
    2026.
    https://www.anthropic.com/engineering/april-23-postmortem
73. Anthropic, "Extend Claude Code", Claude Code documentation, read
    28 November 2026.
    https://code.claude.com/docs/en/features-overview
74. M. R. Morris et al., "Position: Levels of AGI for
    Operationalizing Progress on the Path to AGI", Google DeepMind,
    version of 5 June 2024.
    https://arxiv.org/html/2311.02462v4
75. C. Phillippi et al., "Auto mode is now the default in Claude
    Code for Pro, Max, Ultra, and Team plans", Anthropic, 7 August
    2026, updated 22 October 2026.
    https://claude.com/blog/auto-mode-default-in-claude-code
76. J. Hughes, "How we built Claude Code auto mode: a safer way to
    skip permissions", Anthropic, 25 March 2026.
    https://www.anthropic.com/engineering/claude-code-auto-mode
77. M. McCain et al., "Measuring AI agent autonomy in practice",
    Anthropic, 18 February 2026.
    https://www.anthropic.com/research/measuring-agent-autonomy
78. R. Huang, A. Reyna, S. Lerner, H. Xia, B. Hempel, "Professional
    Software Developers Don't Vibe, They Control: AI Agent Use for
    Coding in 2025", 16 December 2025.
    https://arxiv.org/html/2512.14012v1
79. H. Mozannar, G. Bansal, C. Tan, A. Fourney et al., "Magentic-UI:
    Towards Human-in-the-loop Agentic Systems", Microsoft Research,
    30 July 2025.
    https://arxiv.org/html/2507.22358v1
80. G. He, G. Demartini, U. Gadiraju, "Plan-Then-Execute: An
    Empirical Study of User Trust and Team Performance When Using
    LLM Agents As A Daily Assistant", CHI '25, 3 February 2025.
    https://arxiv.org/html/2502.01390v1
81. M. Vaccaro, A. Almaatouq, T. Malone, "When combinations of
    humans and AI are useful: A systematic review and
    meta-analysis", Nature Human Behaviour, 2024; the authors'
    version of 29 October 2024.
    https://arxiv.org/abs/2405.06087v2
82. D. Akhawe, A. P. Felt, "Alice in Warningland: A Large-Scale
    Field Study of Browser Security Warning Effectiveness", 22nd
    USENIX Security Symposium, August 2013.
    https://www.usenix.org/conference/usenixsecurity13/technical-sessions/presentation/akhawe
83. H. van der Sijs, J. Aarts, A. Vulto, M. Berg, "Overriding of
    drug safety alerts in computerized physician order entry",
    Journal of the American Medical Informatics Association 13(2),
    2006, DOI 10.1197/jamia.m1809; read from the bibliographic
    record with its abstract.
    https://doi.org/10.1197/jamia.m1809
84. M. Abdelwahab, "Your AI wants to nuke your database. Guardrails
    fix that.", Railway, 29 April 2026.
    https://blog.railway.com/p/your-ai-wants-to-nuke-your-database
85. S. Chandler, "AI Agent Reportedly Deletes Company's Entire
    Database, Admits to Violating Guardrails", TechRepublic, 4 May
    2026.
    https://www.techrepublic.com/article/ai-agent-deletes-company-database-admits-violating-guardrails/
86. S. Willison, entry of 23 February 2026 quoting the post of
    S. Yue, Simon Willison's Weblog.
    https://simonwillison.net/2026/Feb/23/summer-yue/
87. Anthropic, "Choose a permission mode", Claude Code
    documentation, read 28 November 2026.
    https://code.claude.com/docs/en/permission-modes
88. Anthropic, "Prompting best practices", Claude Platform
    documentation, read 28 November 2026.
    https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
89. Anthropic, "Managing context on the Claude Developer Platform",
    29 September 2025.
    https://claude.com/blog/context-management
90. J. Hadfield, B. Zhang, K. Lien, F. Scholz, J. Fox, D. Ford, "How
    we built our multi-agent research system", Anthropic, 13 June
    2025.
    https://www.anthropic.com/engineering/multi-agent-research-system
91. T. Lindenbauer, I. Slinko, L. Felder, E. Bogomolov, Y. Zharov,
    "The Complexity Trap: Simple Observation Masking Is as Efficient
    as LLM Summarization for Agent Context Management", JetBrains
    Research, version of 27 October 2025.
    https://arxiv.org/html/2508.21433v3
92. D. Kirste, A. Kropiunig, "What Compression Preserves:
    Instruction Survival in Long-Horizon LLM Agents", NeurIPS 2026
    workshop "Foundations of Agentic Systems Theory".
    https://neurips.cc/virtual/2026/176246
93. T. Gloaguen, N. Mündler, M. Müller, V. Raychev, M. Vechev,
    "Evaluating AGENTS.md: Are Repository-Level Context Files
    Helpful for Coding Agents?", 12 February 2026.
    https://arxiv.org/html/2602.11988v1
94. J. L. Lulla, S. Mohsenimofidi, M. Galster, J. M. Zhang,
    S. Baltes, C. Treude, "On the Impact of AGENTS.md Files on the
    Efficiency of AI Coding Agents", version of 30 March 2026.
    https://arxiv.org/html/2601.20404v2
95. D. McMillan, "Instruction Adherence in Coding Agent
    Configuration Files: A Factorial Study of Four File-Structure
    Variables", 11 May 2026.
    https://arxiv.org/abs/2605.10039
96. D. Wu, H. Wang, W. Yu, Y. Zhang, K.-W. Chang, D. Yu,
    "LongMemEval: Benchmarking Chat Assistants on Long-Term
    Interactive Memory", version of 4 March 2025.
    https://arxiv.org/html/2410.10813v2
97. Z. Chen et al., "Exploring Cross-Scenario Generality of Agentic
    Memory Systems: Diagnostics and a Strong Baseline", 3 June 2026.
    https://arxiv.org/html/2606.04315v1
98. X. Zhang, G. Wang, Y. Cui, P. He, W. Qiu, Z. Li, B. Zhu,
    "Guardrails Beat Guidance: A Large-Scale Study of Rules, Skills,
    and Persistent Configuration for Coding Agents", version of 28
    May 2026.
    https://arxiv.org/html/2604.11088
99. S. Liu, S. Dehghan, R. Jabbarvand, J. Ganhotra, M. Hirzel, "From
    Plan to Action: How Well Do Agents Follow the Plan?", 13 April
    2026.
    https://arxiv.org/html/2604.12147v1
100. K. Drozdov, "Do Agent Teams Pay Off? A Case Study on Vibe Code
     Bench", Vals AI, 2026.
     https://www.vals.ai/blog/multi-agent-vibe-code-bench
101. Z. Chen et al., "Rethinking the Value of Agent-Generated Tests
     for LLM-Based Software Engineering Agents", version of 9 April
     2026.
     https://arxiv.org/html/2602.07900v2
102. Y. Wan, T. Liang, J. Xu, J. Xiao, Y. Huo, M. Lyu, "From Runnable
     Code to Shippable Applications: Test-Driven Development for
     Full-Stack Web Application Generation", 17 May 2026.
     https://arxiv.org/html/2605.17242v1
103. S. R. Oota et al., "Do LLM Agents Execute the Plans They
     Declare? From Planning-Mode Declaration to Pattern-Specific
     Execution", 29 September 2026.
     https://arxiv.org/abs/2609.38108
104. OpenAI, "GPT-4.1 Prompting Guide", OpenAI Cookbook, read 28
     November 2026.
     https://developers.openai.com/cookbook/examples/gpt4-1_prompting_guide
105. Google, "Long context", Gemini API documentation, read 28
     November 2026.
     https://aistudio.google.com/docs/long-context.md.txt
106. Forge of Thought, the forge's own project: "How research
     practice decomposes a topic and knows when it is complete", 24
     October 2026,
     `research/2026-10-24-how-research-practice-decomposes-a-topic-and-knows-when-it-is-complete.md`.
     https://github.com/pche-broken-artist/forge/blob/main/research/2026-10-24-how-research-practice-decomposes-a-topic-and-knows-when-it-is-complete.md
107. Forge of Thought, the forge's own project: "Keeping the quality
     and currency of web sources", 24 October 2026,
     `research/2026-10-24-keeping-the-quality-and-currency-of-web-sources.md`.
     https://github.com/pche-broken-artist/forge/blob/main/research/2026-10-24-keeping-the-quality-and-currency-of-web-sources.md
108. Forge of Thought, the forge's own project: "How a research
     avoids overlooking the interesting", 24 October 2026,
     `research/2026-10-24-how-a-research-avoids-overlooking-the-interesting.md`.
     https://github.com/pche-broken-artist/forge/blob/main/research/2026-10-24-how-a-research-avoids-overlooking-the-interesting.md
109. Ayinde v London Borough of Haringey; Al-Haroun v Qatar National
     Bank, [2025] EWHC 1383 (Admin), High Court of Justice, 6 June
     2025.
     https://caselaw.nationalarchives.gov.uk/ewhc/admin/2025/1383
110. K. Han, S. Maddikayala, T. Knappe, O. Patel, A. Liao,
     A. B. Farimani, "TDFlow: Agentic Workflows for Test Driven
     Development", version of 22 January 2026.
     https://arxiv.org/html/2510.23761v2
111. D. Huang, J. M. Zhang, M. Luck, Q. Bu, Y. Qing, H. Cui,
     "AgentCoder: Multi-Agent Code Generation with Effective Testing
     and Self-optimisation", version of 24 May 2024.
     https://arxiv.org/html/2312.13010v3
112. G. Crupi, R. Tufano, A. Velasco, A. Mastropaolo,
     D. Poshyvanyk, G. Bavota, "On the Effectiveness of
     LLM-as-a-judge for Code Generation and Summarization", 22 July
     2025.
     https://arxiv.org/html/2507.16587v1
113. J. Pombal, R. Rei, A. F. T. Martins, "Self-Preference Bias in
     Rubric-Based Evaluation of Large Language Models", version of 3
     August 2026.
     https://arxiv.org/abs/2604.06996
114. K. Wataoka, T. Takahashi, R. Ri, "Self-Preference Bias in
     LLM-as-a-Judge", 29 October 2024.
     https://arxiv.org/html/2410.21819v1
115. W. Guey, P. Bougault, "Self-Preference Is Weak or Absent in
     Verifiable Instruction-Following Revision: A Four-Model Test
     Under Genuine Authorship", 18 June 2026.
     https://arxiv.org/html/2606.20093
116. Anthropic, "Bringing Code Review to Claude Code", 9 March 2026.
     https://claude.com/blog/code-review
117. M. Trębacz, S. Arnesen, A. Cassirer, M. Johnson, X. Lin,
     T. Sottiaux, "A Practical Approach to Verifying Code at Scale",
     OpenAI, 1 December 2025.
     https://openai.com/safety-alignment/scaling-code-verification/
118. S. Sharwood, "Replit makes vibe-y promise to stop its AI agents
     making vibe coding disasters", The Register, 22 July 2025; read
     as the press copy of the user's and the vendor's posts.
     https://www.theregister.com/2025/07/22/replit_saastr_response/
119. The Stack, "Vibe coding CEO deletes 'production' database using
     Replit - founder promises changes", 21 July 2025.
     https://www.thestack.technology/vibe-coding-ceo-deletes-production-database/
120. Anthropic, "Disrupting the first reported AI-orchestrated cyber
     espionage campaign", 13 November 2025.
     https://www.anthropic.com/news/disrupting-AI-espionage
121. Anthropic, "Claude Code changelog", read 28 November 2026.
     https://code.claude.com/docs/en/changelog
122. G. Voria, Y. Kashiwa, G. Catolino, F. Palomba, "Do They Do as
     They Are Told? Investigating Coding Agents' Adherence to
     Explicit Instructions in Context Files", 10 November 2026.
     https://arxiv.org/abs/2611.13709
123. Y. Liu, Y. Zhao, Y. Lyu, T. Zhang, H. Wang, D. Lo, "'Your AI,
     My Shell': Demystifying Prompt Injection Attacks on Agentic AI
     Coding Editors", version of 28 April 2026.
     https://arxiv.org/html/2509.22040v2
124. Y. Xie et al., "Red-Teaming Coding Agents from a
     Tool-Invocation Perspective: An Empirical Security Assessment",
     version of 28 June 2026.
     https://arxiv.org/html/2509.05755
125. T. Shi, J. He, Z. Wang, D. Song, H. Li, W. Guo, L. Wu,
     "Progent: Programmable Privilege Control for LLM Agents",
     version of 30 August 2025.
     https://arxiv.org/html/2504.11703v2
126. N. Palumbo, S. Choudhary, J. Choi, G. Amir, P. Chalasani,
     I. Dillig, S. Jha, "Formal Policy Enforcement for Agentic
     Systems", version of 12 October 2026.
     https://arxiv.org/abs/2602.16708
127. M. Nasr, N. Carlini, C. Sitawarin et al., "The Attacker Moves
     Second: Stronger Adaptive Attacks Bypass Defenses Against Llm
     Jailbreaks and Prompt Injections", 10 October 2025.
     https://arxiv.org/abs/2510.09023
128. OWASP Gen AI Security Project, "LLM01:2025 Prompt Injection",
     the 2025 edition.
     https://genai.owasp.org/llmrisk/llm01-prompt-injection/
129. Embrace The Red, "GitHub Copilot: Remote Code Execution via
     Prompt Injection (CVE-2025-53773)", 12 August 2025.
     https://embracethered.com/blog/posts/2025/github-copilot-remote-code-execution-via-prompt-injection
130. D. Dworken, O. Weller-Davies, "Beyond permission prompts: making
     Claude Code more secure and autonomous", Anthropic, 20 October
     2025.
     https://www.anthropic.com/engineering/claude-code-sandboxing
131. Anthropic, "Configure the sandboxed Bash tool", Claude Code
     documentation, read 28 November 2026.
     https://code.claude.com/docs/en/sandboxing
132. Anthropic, "Permission deny bypass through symlink", security
     advisory GHSA-66m2-gx93-v996, CVE-2025-59829, 3 October 2025.
     https://github.com/anthropics/claude-code/security/advisories/GHSA-66m2-gx93-v996
133. H. He et al., "Defeating Nondeterminism in LLM Inference",
     Thinking Machines Lab, 10 September 2025.
     https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/
134. B. H. Bjarnason, A. Silva, M. Monperrus, "On Randomness in
     Agentic Evals", version of 25 March 2026.
     https://arxiv.org/abs/2602.07150
135. Anthropic, "Migrating to API version 2026-10-21", Claude
     Platform documentation, read 28 November 2026.
     https://platform.claude.com/docs/en/api/migration-2026-10-21
136. OpenAI, "Advanced usage", API documentation, read 28 November
     2026.
     https://developers.openai.com/api/docs/guides/advanced-usage.md
137. Anthropic, "Introducing advanced tool use on the Claude
     Developer Platform", 24 November 2025.
     https://www.anthropic.com/engineering/advanced-tool-use
138. X. Wang, Y. Chen, L. Yuan, Y. Zhang, Y. Li, H. Peng, H. Ji,
     "Executable Code Actions Elicit Better LLM Agents", ICML 2024.
     https://arxiv.org/abs/2402.01030
139. H. Yang, Q. Yu, T. Desell, "When Does Restricting a Coding
     Agent to execute_code Help? A Regime × Agent-Design Ablation",
     12 July 2026.
     https://arxiv.org/abs/2607.10569
140. H. Yu, "Evaluating Prompting and Execution-Based Methods for
     Deterministic Computation in LLMs", version of 7 May 2026.
     https://arxiv.org/abs/2605.03227
141. Anthropic, "Demystifying evals for AI agents", 9 January 2026.
     https://anthropic.com/engineering/demystifying-evals-for-ai-agents
142. Forge of Thought, the forge's own project: "Testing the
     behaviour of a prompt framework", 3 October 2026,
     `research/2026-10-03-testing-the-behaviour-of-a-prompt-framework.md`.
     https://github.com/pche-broken-artist/forge/blob/main/research/2026-10-03-testing-the-behaviour-of-a-prompt-framework.md
143. Anthropic, "Test plugins with evals", Claude Code
     documentation, read 3 October 2026.
     https://code.claude.com/docs/en/plugin-evals.md
144. Anthropic, "Run Claude Code programmatically", Claude Code
     documentation, read 3 October 2026.
     https://code.claude.com/docs/en/headless.md
145. GitHub Spec Kit, `CONTRIBUTING.md`, read 3 October 2026.
     https://github.com/github/spec-kit/blob/main/CONTRIBUTING.md
146. Superpowers, `docs/testing.md`, read 3 October 2026.
     https://github.com/obra/superpowers/blob/main/docs/testing.md
147. OpenAI, "Testing Agent Skills Systematically with Evals", read
     3 October 2026.
     https://developers.openai.com/blog/eval-skills
148. Anthropic, "Model configuration", Claude Code documentation,
     read 28 November 2026.
     https://code.claude.com/docs/en/model-config
149. P. Khatri, "Do Context Files Help Coding Agents? A Two-Agent
     Ablation Study on Real Repositories", Proceedings of the REALM
     2026 workshop, Association for Computational Linguistics,
     October 2026.
     https://aclanthology.org/2026.realm-1.5/
150. S. Wineburg, S. McGrew, "Lateral Reading and the Nature of
     Expertise: Reading Less and Learning More When Evaluating
     Digital Information", Teachers College Record 121(11), 2019;
     first a working paper of the Stanford History Education Group,
     2017. Not opened by us; known through accounts of it, as [107]
     says.
151. W. H. Walters, E. I. Wilder, "Fabrication and errors in the
     bibliographic citations generated by ChatGPT", Scientific
     Reports 13:14045, 7 September 2023.
     https://pmc.ncbi.nlm.nih.gov/articles/PMC10484980/
152. K. Jaźwińska, A. Chandrasekar, "AI Search Has a Citation
     Problem", Tow Center for Digital Journalism, Columbia
     Journalism Review, 6 March 2025.
     https://www.cjr.org/tow_center/we-compared-eight-ai-search-engines-theyre-all-bad-at-citing-news.php
153. D. Rao, E. Wong, C. Callison-Burch, "Detecting and Correcting
     Reference Hallucinations in Commercial LLMs and Deep Research
     Agents", 3 April 2026.
     https://arxiv.org/abs/2604.03173
154. Onweller, Lumer, Huber, Ramchandani, Subbiah, Feld, "Cited but
     Not Verified: Parsing and Evaluating Source Attribution in LLM
     Deep Research Agents", 7 May 2026; read as an abstract.
     https://arxiv.org/abs/2605.06635
155. "Rethinking Multi-Agent Collaboration: When More Is Less"
     (SAIGE), version of 18 September 2026; the authors were not
     recorded in our note.
     https://arxiv.org/html/2609.19759v2
156. M. Sharma et al., "ResearchRubrics", ICLR 2026, 10 November
     2025.
     https://arxiv.org/html/2511.07685v1
