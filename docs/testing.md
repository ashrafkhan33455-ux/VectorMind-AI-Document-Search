# Verification guide

After installing dependencies and starting Streamlit:

| Action | Expected behavior |
| --- | --- |
| Load the home page | VectorMind title, upload control and instructions appear |
| Upload a readable PDF | Page and chunk counts appear |
| Search for a known concept | Up to three ranked passages appear with page numbers and scores |
| Click Search with a blank query | A warning asks for a question |
| Upload a PDF with no readable text | A warning appears and search stops |
| Upload a short PDF with fewer than three chunks | No more than the available number of chunks is returned |

Use a non-sensitive PDF that you are authorized to process. These are proposed manual checks, not reported test results. The original Python source passed syntax validation before publication.
