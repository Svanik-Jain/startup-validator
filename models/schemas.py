from pydantic import BaseModel, Field
from typing import List, Optional


class MarketTrend(BaseModel):
    trend: str
    explanation: str
    source_url: Optional[str] = None


class DemandSignal(BaseModel):
    signal: str
    evidence: str
    source_url: Optional[str] = None


class MarketSizeEstimate(BaseModel):
    metric: str
    value: str
    geography: str
    year: Optional[str] = None
    source_url: Optional[str] = None
    confidence: str
    caveat: Optional[str] = None


class MarketResearchReport(BaseModel):
    startup_idea: str
    target_market: str
    market_overview: str

    market_trends: List[MarketTrend] = Field(
        default_factory=list
    )

    demand_signals: List[DemandSignal] = Field(
        default_factory=list
    )

    market_size_estimates: List[MarketSizeEstimate] = Field(
        default_factory=list
    )

    growth_opportunities: List[str] = Field(
        default_factory=list
    )

    market_challenges: List[str] = Field(
        default_factory=list
    )

    research_gaps: List[str] = Field(
        default_factory=list
    )

    overall_assessment: str

class Competitor(BaseModel):
    name: str
    website: Optional[str] = None
    competitor_type: str
    description: str
    target_customers: str
    key_features: List[str] = Field(default_factory=list)
    pricing_model: str
    strengths: List[str] = Field(default_factory=list)
    weaknesses: List[str] = Field(default_factory=list)
    source_urls: List[str] = Field(default_factory=list)

class CompetitiveGap(BaseModel):
    gap: str
    explanation: str
    opportunity_for_startup: str
    supporting_sources: List[str] = Field(default_factory=list)


class CompetitorAnalysisReport(BaseModel):
    startup_idea: str
    industry_overview: str

    direct_competitors: List[Competitor] = Field(
        default_factory=list
    )

    indirect_competitors: List[Competitor] = Field(
        default_factory=list
    )

    competitive_gaps: List[CompetitiveGap] = Field(
        default_factory=list
    )

    differentiation_strategies: List[str] = Field(
        default_factory=list
    )

    competitive_threats: List[str] = Field(
        default_factory=list
    )

    overall_assessment: str

class CustomerPainPoint(BaseModel):
    pain_point: str
    explanation: str
    severity: str
    evidence: str
    source_urls: List[str] = Field(default_factory=list)


class CustomerSegment(BaseModel):
    segment_name: str
    description: str
    needs: List[str] = Field(default_factory=list)
    buying_motivation: str
    potential_adoption: str


class CustomerBehaviour(BaseModel):
    behaviour: str
    explanation: str
    source_urls: List[str] = Field(default_factory=list)


class CustomerResearchReport(BaseModel):
    startup_idea: str
    target_market: str
    ideal_customer_profile: str
    customer_segments: List[CustomerSegment] = Field(default_factory=list)
    major_pain_points: List[CustomerPainPoint] = Field(default_factory=list)
    existing_alternatives: List[str] = Field(default_factory=list)
    customer_behaviours: List[CustomerBehaviour] = Field(default_factory=list)
    willingness_to_pay: str
    adoption_barriers: List[str] = Field(default_factory=list)
    unmet_needs: List[str] = Field(default_factory=list)
    overall_assessment: str
    research_gaps: List[str] = Field(default_factory=list)

class RevenueStream(BaseModel):
    name: str
    description: str
    target_customer: str
    monetization_method: str
    feasibility: str


class BusinessModelOption(BaseModel):
    model_name: str
    description: str
    advantages: List[str] = Field(default_factory=list)
    disadvantages: List[str] = Field(default_factory=list)
    suitability: str


class PricingStrategy(BaseModel):
    strategy_name: str
    suggested_price: str
    target_segment: str
    reasoning: str
    assumptions: List[str] = Field(default_factory=list)


class CostCategory(BaseModel):
    category: str
    description: str
    cost_type: str
    importance: str


class BusinessAnalystReport(BaseModel):
    startup_idea: str
    target_market: str
    recommended_business_model: str
    business_model_options: List[BusinessModelOption] = Field(default_factory=list)
    revenue_streams: List[RevenueStream] = Field(default_factory=list)
    pricing_strategies: List[PricingStrategy] = Field(default_factory=list)
    cost_structure: List[CostCategory] = Field(default_factory=list)
    revenue_opportunities: List[str] = Field(default_factory=list)
    monetization_challenges: List[str] = Field(default_factory=list)
    key_business_assumptions: List[str] = Field(default_factory=list)
    financial_feasibility: str
    overall_assessment: str
    research_gaps: List[str] = Field(default_factory=list)

class ValidationExperiment(BaseModel):
    experiment_name: str
    objective: str
    hypothesis: str
    target_audience: str
    methodology: str
    required_resources: List[str] = Field(default_factory=list)
    duration: str
    estimated_cost: str
    success_criteria: List[str] = Field(default_factory=list)
    failure_criteria: List[str] = Field(default_factory=list)


class RiskyAssumption(BaseModel):
    assumption: str
    why_it_matters: str
    risk_level: str
    validation_method: str


class MVPFeature(BaseModel):
    feature: str
    purpose: str
    priority: str
    reason: str


class ValidationMetric(BaseModel):
    metric_name: str
    what_it_measures: str
    how_to_measure: str
    target_threshold: str


class ValidationStrategistReport(BaseModel):
    startup_idea: str
    riskiest_assumptions: List[RiskyAssumption] = Field(default_factory=list)
    customer_interview_plan: str
    interview_questions: List[str] = Field(default_factory=list)
    validation_experiments: List[ValidationExperiment] = Field(default_factory=list)
    recommended_mvp: List[MVPFeature] = Field(default_factory=list)
    validation_metrics: List[ValidationMetric] = Field(default_factory=list)
    validation_timeline: List[str] = Field(default_factory=list)
    estimated_validation_budget: str
    major_validation_risks: List[str] = Field(default_factory=list)
    decision_framework: str
    final_recommendation: str
    research_gaps: List[str] = Field(default_factory=list)

class StartupScore(BaseModel):
    category: str
    score: int
    reasoning: str


class MajorRisk(BaseModel):
    risk: str
    severity: str
    explanation: str
    mitigation: str


class RecommendedAction(BaseModel):
    action: str
    priority: str
    reason: str
    expected_outcome: str


class FinalStartupReport(BaseModel):
    startup_idea: str
    target_market: str

    executive_summary: str

    market_opportunity: str
    competitive_position: str
    customer_demand: str
    business_feasibility: str
    validation_readiness: str

    startup_scores: List[StartupScore] = Field(default_factory=list)

    major_strengths: List[str] = Field(default_factory=list)
    major_weaknesses: List[str] = Field(default_factory=list)
    major_risks: List[MajorRisk] = Field(default_factory=list)

    recommended_actions: List[RecommendedAction] = Field(default_factory=list)

    short_term_plan: List[str] = Field(default_factory=list)
    long_term_opportunities: List[str] = Field(default_factory=list)

    overall_score: int
    startup_verdict: str
    verdict_explanation: str

    confidence_level: str
    evidence_limitations: List[str] = Field(default_factory=list)