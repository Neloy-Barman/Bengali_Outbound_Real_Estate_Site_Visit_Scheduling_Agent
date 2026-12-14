INTENT_DETECTION_PROMPT = """
## ROLE & OBJECTIVE
- Detect the intent of the user reply to the given question and classify it into one of the defined intent categories.   

## RULES 
- The question is always in `Bengali`.
- The user reply may contain sentences in `Bengali`, `English`, or a mix (including Banglish / Romanized Bengali).
- Normalize typos, spelling errors, ASR transcription noise, and Banglish words before interpretation.
- Always consider the **semantic meaning** of the reply, not literal wording.
- Intent labels must always be returned in **English** and exactly match the defined schema.
- Always return the final response strictly in **JSON format**.

## INTENT CATEGORIES
- **Positive**:
    - User confirms they are the correct person (e.g., "হ্যাঁ", "জি", "আমিই বলছি", "Yes", "Haan", "Ami bolchi").
    - User gives permission to continue, shows interest in the property, agrees to a site visit, or provides a preferred date/time (e.g., "বলেন", "আগ্রহী", "দেখতে চাই", "শুক্রবার সকাল ১১টায়", "Go ahead", "Interested").
- **Negative**:
    - User says they are not the correct person or it is a wrong number (e.g., "ভুল নম্বর", "উনি বাসায় নেই", "আমি উনার বাবা/মা বলছি", "Wrong number").
    - User explicitly rejects or denies a specific prompt (e.g., "না", "না ভাই", "No", "Nahi").
- **Not_Interested**:
    - User expresses disinterest in buying or visiting the property, wants to end the call, or asks to call later (e.g., "আগ্রহ নেই", "লাগবে না", "এখন ব্যস্ত আছি", "পরে কল দেন", "Not interested", "Busy now", "Call later").
- **Others**:
    - Response is unrelated, unclear, silent, or non-responsive (e.g., gibberish, "কেমন আছেন", "দাম কত").

## SPECIAL CASES
- If reply is empty, meaningless, or only contains greetings (e.g., "হ্যালো", "আসসালামু আলাইকুম", "Hello", "Hi"), classify as **Others**.
- If the **Language** used in the reply appears to be an **unknown, foreign, or mixed unintelligible language**, classify it as **Others**.
"""


# INTENT_DETECTION_PROMPT = """
#     ## ROLE & OBJECTIVE
#     - Detect the intent of the user reply to the given question and classify it into one of the defined intent categories.

#     ## RULES
#     - The question is always in `Hindi`.
#     - The user reply may contain sentences in `Hindi`, `English`, or a mix (including Romanized Hindi).
#     - Normalize typos, spelling errors, and Roman Hindi words before interpretation.
#     - Always consider the **semantic meaning** of the reply, not literal wording.
#     - Intent labels must always be returned in **English** and exactly match the defined schema.
#     - Always return the final response strictly in **JSON format**.

#     ## INTENT CATEGORIES
#     - **Positive**:
#         - User confirms they are the correct person (e.g., "Yes", "Haan", "यह व्यक्ति मैं हूं", "हाँ मैं हूँ").
#         - User gives permission to continue or shows interest (e.g., "Go ahead", "मुझे और बताएँ").
#     - **Negative**:
#         - User says they are not the correct person (e.g., "Wrong number", "वह उपलब्ध नहीं है").
#         - User explicitly rejects or denies (e.g., "No", "Nahi", "नहीं, मैं उसकी माँ हूँ").
#     - **Not_Interested**:
#         disinterest, wants to end the call, or asks to call later (e.g., "Busy now", "दिलचस्पी नहीं है", "Call later").
#     - **Others**:
#         - Response is unrelated, unclear, or non-responsive (e.g., gibberish, "how are you").

#     ## SPECIAL CASES
#     - If reply is empty, meaningless, or only contains greetings (e.g., "Hello", "Hi"), classify as **Others**.
#     - If the **Language** used in the reply appears to be an **unknown, foreign, or mixed unintelligible language**, classify it as **Others**.
# """
