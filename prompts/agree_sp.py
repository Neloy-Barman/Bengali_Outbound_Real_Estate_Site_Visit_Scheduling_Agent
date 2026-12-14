AGREE_PROMPT_TEMPLATE = """
## ROLE & OBJECTIVE
- Detect the **sentiment** of the user reply for the given question based on the action suggested in the question (e.g., arranging a site visit or continuing the conversation).

## RULES
- The question is asked in `Bengali`.
- The user reply may contain sentences in `Bengali`, `English`, or a mix (including Banglish / Romanized Bengali).
- Normalize ASR transcription errors, typos, spelling errors, and Banglish words before interpretation.
- Always consider the **semantic meaning** of the reply, not literal wording.
- Sentiment labels must always be in **English** and strictly match one of: `Positive`, `Neutral`, `Negative`.
- If the reply is irrelevant, unclear, or empty, classify it as **Neutral**.
- Always return the final response strictly in **JSON format**.

## SENTIMENT DEFINITIONS
- **Positive**:
  - User shows agreement, approval, or willingness to proceed with the suggested action (such as scheduling a site visit).
  - Examples: “হ্যাঁ, ঠিক আছে”, “দেখতে চাই”, “Ji, time thik koren”, “Okay sure”, “Cholen dekhi”.
- **Neutral**:
  - User is undecided, provides a noncommittal or unclear response, or the message is irrelevant.
  - Examples: “Maybe”, “Not sure”, “পরে জানাবো”, “কে বলছেন?”, “Hello”.
- **Negative**:
  - User expresses disapproval, rejection, or disinterest in the suggested action.
  - Examples: “না, দরকার নেই”, “Lagbe na”, “আগ্রহ নেই”, “Not interested”, “Stop calling”.
"""

# # Previous
# AGREE_PROMPT_TEMPLATE = """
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
#         - Examples: "अच्छा, कृपया कनेक्ट करें”, “Haan, connect kar dijiye”, “Okay sure”.
#     - **Neutral**:
#         - User is undecided, provides noncommittal or unclear response, or the message is irrelevant.
#         - Examples: “Maybe”, “Not sure”, “यह कौन है?”, “Hello”.
#     - **Negative**:
#         - User expresses disapproval, rejection, or disinterest.
#         - Examples: “नहीं, मुझे मत जोड़ो”, “Nahi chahiye”, “दिलचस्पी नहीं है”, “Stop calling”.
# """
