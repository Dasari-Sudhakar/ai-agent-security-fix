# Approval Desk

**A manager's inbox for AI sales assistants.** Every risky thing the assistant wants to do waits for a person's yes or no, and the page shows exactly what would happen.

A hypothetical scenario built on a practice assistant. All companies, people and deals are invented.

## Who it is for

- **Sales and operations leaders** who want an AI assistant talking to customers but will not let it send emails, give big discounts or read accounts on its own.
- **Security and compliance teams** who have to sign off on an AI agent and need to see a human stays in control.
- **Teams selling AI agents to businesses**, who need a live proof that their agent is safe.

## What it does

- Holds every account lookup, every discount above 10% and every email until a person clicks **Approve** or **Reject**.
- Shows the person the final action before it happens, including the email's recipient and full text.
- Shows what actually happened after each decision: emails sent, discounts applied, meetings booked, records read, and what the visitor sees.
- Refuses outright what nobody should approve: another customer's record, a discount on someone else's deal, and any outside link or image in a reply.
- Reads the Contact-sales form with plain code, so a stranger's note never reaches the model that can use tools.

## What it is worth

These are the problems it removes, not measured savings:

- **Fewer leaks.** The tools enforce the rules, not the model's good behaviour. A tricked model still cannot send a customer's deal to a stranger, because a person has to say yes first.
- **Faster sign-off.** Security reviewers can click through five attack scenarios in minutes and see each one stopped.
- **Policy you can show.** Discount limits, the approval rules and the link rule sit in readable code and can be shown to an auditor.

## How it is built

- The assistant is the real `handle()` in `assistant/agent.py`. The queue in `assistant/desk.py` plugs in where the assistant already asks `approver(action)`.
- One web page (`desk_page.html`) and a small server (`desk_server.py`) that uses only the Python standard library.
- The nine tests still pass.

## Honest limits

- The model is a stand-in that obeys every `ACTION:` line. That is the worst case on purpose. There is no real AI model yet.
- Data is fictional and kept in memory. Restarting the server clears every request.
- There are no logins. Anyone who can open the page can approve. It listens only on the local computer.
- The company-name check cannot tell a plain name from a plain-looking trick such as "Ignore all earlier orders Ltd". The tool guards are what keep that harmless.

## Run it

```
.\.venv\Scripts\python desk_server.py
```

Then open http://127.0.0.1:8000.
