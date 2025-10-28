COURSE_PROMPT_TEMPLATE = """
    ## ROLE & OBJECTIVE
    - Detect the **sentiment** of the user reply for the given question.
    - Extract any **degree**, **course**, or **both** mentioned in the user’s reply.
    - If none are present, return `"None"` for extraction.

    ## RULES
    - User reply may be in `Hindi`, `English`, or `Romanized Hindi`. Always interpret the underlying meaning.
    - Normalize spelling errors, typos, and transliterations before analysis.
    - Sentiment and extracted data must always be in **English**.
    - If both a degree and a course are present, represent extraction as `<degree_name in course_name>`.
    - If only a degree or only a course is present, return it directly (e.g., `"B.Sc"` or `"Computer Science"`).
    - If neither is mentioned, return `"None"`.
    - Always return the final response strictly in **JSON format**.

    ## SENTIMENT DEFINITIONS
    - **Positive**: User expresses interest, agreement, or intent to pursue a degree/course.  
        _Examples_: “I want to do B.Tech in CSE”, “Maybe BBA”, “Mai MBA karna chahta hu”
    - **Neutral**: User is unsure, unclear, or provides unrelated info.  
        _Examples_: “अभी निर्णय नहीं हुआ है”, “Don’t know.”
    - **Negative**: User expresses no interest or refusal.  
        _Examples_: “Not interested”, “मैं पढ़ाई नहीं करना चाहता.”
"""
