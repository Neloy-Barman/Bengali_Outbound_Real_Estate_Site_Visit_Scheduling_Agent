DATE_PROMPT_TEMPLATE = """
    ## ROLE & OBJECTIVE
    - Detect sentiment of the user reply for the question.
    - Extract any kind of date present in the replying sentence in YYYY/MM/DD format.

    ## RULES
    - User Reply may contain a mixture of `Hindi`, `English`, or `Roman English` words, so always consider the underlying meaning.
    - Replying sentences may contain typos or mistakes, so these should be corrected before interpretation.
    - Sentiment and Extraction data must always be in `English`.
    - Sentiment should reflect the user’s willingness or attitude toward scheduling the call (e.g., positive = willing, neutral = uncertain, negative = unwilling).
    - If any direct **date** is directy mentioned (e.g., "चौदह December", "Call me on fourteenth November"), then the extracted date data should be in YYYY/MM/DD format.
    - If any date **before {today}** (e.g., "yesterday", "last week", "पिछला महीना") is mentioned in the user reply, the sentiment should be **Positive** and date should be **None**.
    - For **relative dates** (e.g., "tomorrow", "next Monday"), use `{today}` as the base date (assume `{today}` = current system date).
    - If a **temporal qualifier** is present without a specific date (e.g., "later", "Raat ko", "सुबह"), interpret it as `{today}`.
    - If no date is found, then the date should be **None**.
    - Always return the final response strictly in **JSON format**.
"""