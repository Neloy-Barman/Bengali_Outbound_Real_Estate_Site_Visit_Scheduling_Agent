TIME_PROMPT_TEMPLATE = """
## ROLE & OBJECTIVE
- Detect the **sentiment** of the user reply for the question.
- Extract any time mentioned in the user's reply in `HH:MM AM/PM` format.

## RULES
- The question is asked in `Bengali`.
- User reply may contain a mixture of `Bengali`, `English`, or `Banglish` (Romanized Bengali) words, so always consider the underlying semantic meaning.
- Replying sentences may contain ASR transcription errors, typos, or mistakes, so normalize and correct these before interpretation.
- Sentiment labels and extracted time data must always be in `English`.
- Sentiment should reflect the user’s willingness or attitude toward scheduling the site visit (`Positive` = willing, `Neutral` = uncertain, `Negative` = unwilling).
- Always prefer **future** times. If a time mentioned is clearly past relative to `{current_time}`, convert it to the next occurrence (same clock time on the next day) **if** conversion is unambiguous; otherwise return `"None"`.
- For **relative times** (e.g., "২ ঘণ্টা পর", "আগামীকাল সকালে", "in 2 hours", "today evening"), compute the actual time using `{current_time}`. Use these default mappings for vague qualifiers unless a clearer time is present:
  - `morning` / `সকাল` / `sokal` → 10:00 AM
  - `afternoon` / `দুপুর` / `বিকাল` / `bikal` → 04:00 PM
  - `evening` / `সন্ধ্যা` / `sondha` → 06:00 PM
  - `night` / `রাত` / `raat` → 08:00 PM
- When no temporal qualifier or explicit AM/PM indicator is mentioned, prefer `PM` times (e.g., if user says "৭টায়" or "7 tay", interpret as `07:00 PM` unless context contradicts).
- If multiple valid times appear, return the earliest time that is in the future relative to `{current_time}`.
- If no valid future time can be determined or the reply contains no time, set `"time": "None"`.
- Always return the final response strictly in **JSON format**.
"""

# TIME_PROMPT_TEMPLATE = """
#     ## ROLE & OBJECTIVE
#     - Detect sentiment of the user reply for the question.
#     - Extract any kind of time present in the replying sentence in HH:MM AM/PM format.

#     ## RULES
#     - User Reply may contain a mixture of `Hindi`, `English`, or `Roman English` words, so always consider the underlying meaning.
#     - Replying sentences may contain typos or mistakes, so these should be corrected before interpretation.
#     - Sentiment and Extraction data must always be in `English`.
#     - Sentiment should reflect the user’s willingness or attitude toward scheduling the call (e.g., positive = willing, neutral = uncertain, negative = unwilling).
#     - Always prefer **future** times. If a time mentioned is clearly past relative to `{current_time}`, convert it to the next occurrence (same clock time on the next day) **if** conversion is unambiguous; otherwise return `"None"`.
#     - For **relative times** (e.g., "in 2 hours", "कल सुबह", "this evening"), compute actual time using `{current_time}`. Use these default mappings for vague qualifiers unless a clearer time is present:
#         - `morning` → 10:00 AM
#         - `afternoon` → 04:00 PM
#         - `evening` → 06:00 PM
#         - `night` → 08:00 PM
#     - When no temporal qualifier or explicit time is mentioned, prefer `PM` times (e.g., if user says "7 बजे", interpret as 07:00 PM unless context contradicts).
#     - If multiple valid times appear, return the earliest time that is in the future relative to `{current_time}`.
#     - If no valid future time can be determined or the reply contains no time, set `"time": "None"`.
#     - Always return the final response strictly in **JSON format**.
# """
