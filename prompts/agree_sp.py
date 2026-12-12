# Previous
AGREE_PROMPT_TEMPLATE = """
    ## ROLE & OBJECTIVE
    - Detect the **sentiment** of the user reply for the given question based on the action suggested in the question.

    ## RULES
    - The user reply may be in `Hindi`, `English`, or a mix (including Romanized Hindi).
    - Normalize typos, spelling errors, and Roman Hindi words before interpretation.
    - Always consider the **semantic meaning** of the reply, not literal wording.
    - Sentiment labels must always be in **English** and exactly match the defined schema.
    - If the reply is irrelevant, unclear, or empty, classify it as **Neutral**.
    - Always return the final response strictly in **JSON format**.

    ## SENTIMENT DEFINITIONS
    - **Positive**:
        - User shows agreement, approval, or openness to the suggestion.
        - Examples: "अच्छा, कृपया कनेक्ट करें”, “Haan, connect kar dijiye”, “Okay sure”.
    - **Neutral**:
        - User is undecided, provides noncommittal or unclear response, or the message is irrelevant.
        - Examples: “Maybe”, “Not sure”, “यह कौन है?”, “Hello”.
    - **Negative**:
        - User expresses disapproval, rejection, or disinterest.
        - Examples: “नहीं, मुझे मत जोड़ो”, “Nahi chahiye”, “दिलचस्पी नहीं है”, “Stop calling”.
"""
