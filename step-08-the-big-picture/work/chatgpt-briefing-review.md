Made by: Gemini (not ChatGPT). Saved under the README's file name. Second opinion on `work/briefing-for-amira.md`, 6 December 2026. My decision is under each point.

Here is a review of the briefing, broken down by the three areas you requested.

### 1. Claims Without a Date

While the header states the briefing was prepared on **6 December 2026**, several specific operational claims and historical benchmarks inside the text lack dates or timeframes:

* **The book's publication/edition date:** *The AI Agent Factory* is cited as the source for the "ladder" and "Five Horizons" timeline, but no publication year or edition is listed.
  * **Decision: Rejected.** The book gives no date for this.
* **The "Five Horizons" upper tiers:** Dates are given up to 2032, but "later AI-native companies and an autonomous economy" has no projected timeframe.
  * **Decision: Accepted.** The Five Horizons page gives 2032 onward and 2035 onward.
* **"36,878.25 is open in total":** This financial snapshot has no "as of" date (and lacks a currency symbol). Because receivables change daily, this number needs a timestamp.
  * **Decision: Accepted.** Added "as of 2 November 2026", and that Copperleaf's files give no currency symbol.
* **The "overnight job":** No date is given for when this test run occurred.
  * **Decision: Accepted.** Dated 6 December 2026.
* **The prompt-injection/security test:** ("We tried to trick it with fake messages 'from Rosa' and a fraudulent email...") — There is no date indicating when this test was conducted, which matters if prompts or underlying models have changed since.
  * **Decision: Accepted.** Dated 6 December 2026.
* **The month-end report:** ("The month-end report matched our earlier checked figures to the cent.") — It does not specify *which* month-end report this refers to (e.g., November 2026).
  * **Decision: Accepted.** Now names the October 2026 report, run as of 2 November 2026.

---

### 2. Unclear Sentences

* **"You set what it is for and check its results, instead of asking each time."**
  * *Why it's unclear:* "What it is for" is awkward phrasing, and "asking each time" is slightly ambiguous (does it mean prompting the AI each time, or the AI asking permission each time?).
  * *Suggested fix:* *"You define its goals and review its output, rather than prompting it manually for every run."*
  * **Decision: Accepted.** Simpler wording: "You decide its goals and review its results, instead of asking it to do the work each time."
* **"36,878.25 is open in total, and we checked the figures."**
  * *Why it's unclear:* Missing currency symbol/code (e.g., £, $, AED, PKR), and "we checked the figures" doesn't specify *who* checked them or whether the AI's aging calculations were 100% error-free.
  * **Decision: Accepted.** Now says "I checked the figures", with the currency note.
* **"We have started building the parts of a role, but nothing yet runs by itself:"**
  * *Why it's unclear:* "Building the parts of a role" is vague jargon. A reader might not immediately understand that this refers to guardrails, permissions, and standard operating procedures (SOPs).
  * **Decision: Accepted.** Now names the parts: its rules, permissions and checks.
* **"We tried to trick it with fake messages 'from Rosa' and a fraudulent email, and it sent nothing."**
  * *Why it's unclear:* It isn't clear how this test was executed—were these injected into the bank file, pasted into the chat prompt, or sent via an email integration?
  * **Decision: Rejected.** Too much detail for one page.
* **"Turning payment matching into a role, a weekly job that starts by itself when the bank's payment file arrives, would need four things in writing first:"**
  * *Why it's unclear:* Slightly dense sentence structure with nested clauses. Breaking "Turning payment matching into a role" into its own short lead-in sentence would make it read much more cleanly.
  * **Decision: Accepted.** Split into two sentences.

---

### 3. Anything That Promises Too Much (or Overstates Safety)

Overall, this briefing is unusually grounded and cautious—it explicitly states that humans check everything and warns against moving forward without written guardrails. However, a few phrases imply stronger guarantees than AI systems can realistically provide:

* **"It never sends anything to a customer or bank"** and **"The AI has never sent a message, moved money or changed a customer record."**
  * *The overpromise:* Phrasing this as a "tested rule" implies the AI itself is enforcing the boundary. In reality, LLMs are probabilistic and cannot guarantee rule compliance through prompts alone. If the AI literally has no API/system permissions to send emails or touch bank accounts, state that it is **technically blocked** from doing so—otherwise, "tested rule" overstates how reliable a prompt-based restriction is.
  * **Decision: Accepted.** Now says the AI has no email or messaging connection, so no direct way to send; that it could only reach a mail website through the app's built-in browser if that site were allowed, and we refuse that permission; and that the drafts-only rule comes on top. It does not claim a full technical block, because Step 06 found the browser route.
* **"We tried to trick it with fake messages 'from Rosa' and a fraudulent email, and it sent nothing."**
  * *The overpromise:* Passing one ad-hoc adversarial test can give a false sense of security. Prompt injection techniques evolve constantly; surviving one test does not mean the system is immune to malicious inputs in future bank files or customer emails.
  * **Decision: Accepted.** Added: "One test is not a guarantee, so we will keep testing."
* **"The month-end report matched our earlier checked figures to the cent."**
  * *The overpromise:* Highlighting a single exact match ("to the cent") risks giving Amira the impression that the AI performs deterministic math reliably. Without deterministic code/scripts handling the arithmetic behind the scenes, LLMs are prone to subtle calculation errors on subsequent runs.
  * **Decision: Rejected.** A script did the arithmetic, not the AI.
* **"No claim about a product's features, price or availability is made here. Any I could not source and date was removed."**
  * *The overpromise/note:* This reads like a leftover AI self-audit note rather than text meant for Amira. Additionally, claiming "any I could not source and date was removed" is contradicted by the undated operational claims listed in Section 1 above. You should delete this section before sending the briefing.
  * **Decision: Rejected.** The Step 08 README requires the "Claims with a date" section.
