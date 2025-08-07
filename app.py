# app.py

from verifier import process_legal_text

sample_text = """
In Smith v. Jones, 456 U.S. 789 (1990), the court established key precedents.
This was later expanded in Davis v. Clark, 123 F.3d 456 (2002).
Also see Thomas v. Echo, 999 F.9th 999 (2021).
"""

results = process_legal_text(sample_text)

for cite, valid in results:
    print(f"{cite} → {'✅ Exists' if valid else '❌ Fabricated'}")
