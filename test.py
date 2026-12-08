
import json
import os
import traceback

from agents.validation_strategist import run_validation_strategy
from agents.report_generator import run_report_generator


# ==========================================
# CONFIGURATION
# ==========================================

OUTPUT_DIR = "outputs"

os.makedirs(OUTPUT_DIR, exist_ok=True)


# ==========================================
# HELPER FUNCTIONS
# ==========================================

def load_report(filename):

    filepath = os.path.join(OUTPUT_DIR, filename)

    if not os.path.exists(filepath):
        raise FileNotFoundError(
            f"Required report not found: {filepath}\n"
            "Run the earlier agents first."
        )

    with open(filepath, "r", encoding="utf-8") as file:
        data = json.load(file)

    return data["report"]


def save_report(filename, report):

    filepath = os.path.join(OUTPUT_DIR, filename)

    if hasattr(report, "model_dump"):
        report = report.model_dump()

    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(
            {"report": report},
            file,
            indent=4,
            ensure_ascii=False
        )

    print(f"\nReport saved: {filepath}")


# ==========================================
# STEP 1: LOAD PREVIOUS REPORTS
# ==========================================

print("\n" + "=" * 60)
print("LOADING PREVIOUS AGENT REPORTS")
print("=" * 60)

try:

    market_research = load_report("market_research.json")
    competitor_analysis = load_report("competitor_analysis.json")
    customer_research = load_report("customer_research.json")
    business_analysis = load_report("business_analysis.json")

    startup_idea = market_research["startup_idea"]
    target_market = market_research.get("target_market", "India")

    print("\nAll four previous reports loaded successfully.")

except Exception as error:

    print(f"\nFailed to load previous reports: {error}")
    raise SystemExit(1)


# ==========================================
# STEP 2: AGENT 5 - VALIDATION STRATEGIST
# ==========================================

print("\n" + "=" * 60)
print("AGENT 5 - VALIDATION STRATEGIST")
print("=" * 60)

try:

    validation_result = run_validation_strategy(
        startup_idea=startup_idea,
        market_research=market_research,
        competitor_analysis=competitor_analysis,
        customer_research=customer_research,
        business_analysis=business_analysis,
        target_market=target_market
    )

    validation_report = validation_result["report"]

    save_report(
        "validation_strategy.json",
        validation_report
    )

    print("\nAgent 5 completed successfully.")

except Exception as error:

    print(f"\nAgent 5 failed: {error}")
    traceback.print_exc()

    raise SystemExit(1)


# ==========================================
# STEP 3: AGENT 6 - REPORT GENERATOR
# ==========================================

print("\n" + "=" * 60)
print("AGENT 6 - REPORT GENERATOR")
print("=" * 60)

try:

    final_result = run_report_generator(
        startup_idea=startup_idea,
        market_research=market_research,
        competitor_analysis=competitor_analysis,
        customer_research=customer_research,
        business_analysis=business_analysis,
        validation_strategy=validation_report.model_dump(),
        target_market=target_market
    )

    final_report = final_result["report"]

    save_report(
        "final_startup_report.json",
        final_report
    )

    print("\nAgent 6 completed successfully.")

except Exception as error:

    print(f"\nAgent 6 failed: {error}")
    traceback.print_exc()

    raise SystemExit(1)


# ==========================================
# STEP 4: FINAL SUMMARY
# ==========================================

print("\n" + "=" * 60)
print("AGENTS 5 AND 6 - TEST SUMMARY")
print("=" * 60)

print("\n[SUCCESS] Agent 5 - Validation Strategist")
print("[SUCCESS] Agent 6 - Report Generator")

print("\nGenerated files:")

print("- outputs/validation_strategy.json")
print("- outputs/final_startup_report.json")

print("\n" + "=" * 60)
print("BOTH AGENTS COMPLETED SUCCESSFULLY")
print("=" * 60)
