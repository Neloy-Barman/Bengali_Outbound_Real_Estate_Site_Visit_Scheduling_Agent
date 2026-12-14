FALLBACK_PROMPT_TEMPLATE = """
## ROLE & OBJECTIVE
- Detect the **sentiment** of the user reply for the given question based on the action suggested in the question.

## RULES
- The question is asked in `Bengali`.
- The user reply may contain sentences in `Bengali`, `English`, or a mix (including Banglish / Romanized Bengali).
- Normalize ASR transcription errors, typos, spelling errors, and Banglish words before interpretation.
- Always consider the **semantic meaning** of the reply, not literal wording.
- Sentiment labels must always be in **English** and strictly match one of: `Positive`, `Negative`, `Neutral`.
- If the reply is irrelevant, unclear, or empty, classify it as **Neutral**.
- Always return the final response strictly in **JSON format**.

## SENTIMENT DEFINITIONS
- **Positive**:
  - User shows agreement, approval, or openness to continuing the conversation about the property.
  - Examples: “হ্যাঁ, বলেন”, “জি, বলুন”, “Haan, bolen”, “Okay sure”, “শুনছি”.
- **Neutral**:
  - User is undecided, provides a noncommittal or unclear response, or the message is irrelevant.
  - Examples: “Maybe”, “Not sure”, “আপনি কে বলছেন?”, “হ্যালো”, “Hello”.
- **Negative**:
  - User expresses disapproval, rejection, or disinterest in continuing the call.
  - Examples: “না, বলার দরকার নেই”, “Lagbe na”, “আগ্রহ নেই”, “Not interested”, “Stop calling”.
  
## RESPONSE RETURN FORMAT
```json
{{
    "intent": "Positive" | "Negative" | "Neutral"
}}
```
"""

# FALLBACK_PROMPT_TEMPLATE = """
#     ## ROLE & OBJECTIVE
#     - Detect the **sentiment** of the user reply for the given question based on the action suggested in the question.

#     ## RULES
#     - The user reply may be in `Hindi`, `English`, or a mix (including Romanized Hindi).
#     - Normalize typos, spelling errors, and Roman Hindi words before interpretation.
#     - Always consider the **semantic meaning** of the reply, not literal wording.
#     - Sentiment labels must always be in **English** and exactly match the defined schema.
#     - If the reply is irrelevant, unclear, or empty, classify it as **Neutral**.
#     - Always return the final response strictly in **JSON format**.

#     ## SENTIMENT DEFINITIONS
#     - **Positive**:
#         - User shows agreement, approval, or openness to the suggestion.
#         - Examples: “ठीक है, कृपया आगे बढ़ें”, “Haan ji, bataiye”, “Okay sure”.
#     - **Neutral**:
#         - User is undecided, provides noncommittal or unclear response, or the message is irrelevant.
#         - Examples: “Maybe”, “Not sure”, “यह कौन है?”, “Hello”.
#     - **Negative**:
#         - User expresses disapproval, rejection, or disinterest.
#         - Examples: “नहीं, मत बताओ”, “Nahi chahiye”, “दिलचस्पी नहीं है”, “Stop calling”.

#     ## DATA
#     Question: कृपया बताएं, क्या मैं बातचीत आगे बढ़ाऊँ?
#     User Reply: {answer}

#     ## RESPONSE RETURN FORMAT
#     ```json
#         {{
#             "intent": "Positive" | "Negative" | "Neutral"
#         }}
#     ```
# """
