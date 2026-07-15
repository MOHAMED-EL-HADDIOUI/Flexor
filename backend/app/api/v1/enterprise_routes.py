"""Enterprise APIs — Digital Twin, Business Process, Decision, Command Center, Marketplace, Optimizer, Knowledge Brain."""
from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

# Digital Twin routes
@router.get("/digital-twin/organization/{org_id}")
async def get_organization_model(org_id: str):
    from app.enterprise_os.digital_twin import EnterpriseDigitalTwin
    twin = EnterpriseDigitalTwin()
    return await twin.get_organization_intelligence(org_id)

@router.post("/digital-twin/department")
async def add_department(org_id: str, name: str, headcount: int):
    from app.enterprise_os.digital_twin import EnterpriseDigitalTwin
    twin = EnterpriseDigitalTwin()
    return await twin.add_department(org_id, name, headcount)

@router.post("/digital-twin/simulate")
async def simulate_process(process_name: str, scenario: dict):
    from app.enterprise_os.digital_twin import EnterpriseDigitalTwin
    twin = EnterpriseDigitalTwin()
    return await twin.simulate_process(process_name, scenario)

# Business Process routes
@router.get("/business-process/templates")
async def list_process_templates():
    from app.enterprise_os.process_engine import BusinessProcessEngine
    engine = BusinessProcessEngine()
    return engine.list_templates()

@router.post("/business-process/start")
async def start_process(template_name: str, data: dict | None = None):
    from app.enterprise_os.process_engine import BusinessProcessEngine
    engine = BusinessProcessEngine()
    return await engine.start_process(template_name, data)

@router.post("/business-process/{process_id}/advance")
async def advance_process(process_id: str):
    from app.enterprise_os.process_engine import BusinessProcessEngine
    engine = BusinessProcessEngine()
    return await engine.advance_step(process_id)

@router.get("/business-process/list")
async def list_processes():
    from app.enterprise_os.process_engine import BusinessProcessEngine
    engine = BusinessProcessEngine()
    return engine.list_processes()

# Command Center routes
@router.get("/command-center/overview/{org_id}")
async def get_command_center_overview(org_id: str):
    from app.enterprise_os.command_center import CommandCenter
    cc = CommandCenter()
    return await cc.get_live_overview(org_id)

@router.get("/command-center/executive-summary/{org_id}")
async def get_executive_summary(org_id: str):
    from app.enterprise_os.command_center import CommandCenter
    cc = CommandCenter()
    return await cc.get_ai_executive_summary(org_id)

@router.post("/command-center/alert")
async def add_alert(alert_type: str, message: str, severity: str = "info"):
    from app.enterprise_os.command_center import CommandCenter
    cc = CommandCenter()
    await cc.add_alert(alert_type, message, severity)
    return {"status": "alert_added"}

@router.get("/command-center/alerts")
async def get_alerts(limit: int = 20):
    from app.enterprise_os.command_center import CommandCenter
    cc = CommandCenter()
    return cc.get_alerts(limit)

# Decision routes
@router.post("/decision/simulate")
async def simulate_decision(decision: dict, scenarios: list[dict]):
    from app.decision_ai.engine import ExecutiveDecisionEngine
    engine = ExecutiveDecisionEngine()
    return await engine.simulate_decision(decision, scenarios)

@router.post("/decision/impact")
async def estimate_impact(action: dict):
    from app.decision_ai.engine import ExecutiveDecisionEngine
    engine = ExecutiveDecisionEngine()
    return await engine.estimate_impact(action)

@router.post("/decision/financial")
async def predict_financial(projection: dict):
    from app.decision_ai.engine import ExecutiveDecisionEngine
    engine = ExecutiveDecisionEngine()
    return await engine.predict_financial(projection)

@router.post("/decision/risks")
async def identify_risks(context: dict):
    from app.decision_ai.engine import ExecutiveDecisionEngine
    engine = ExecutiveDecisionEngine()
    return await engine.identify_risks(context)

@router.get("/decision/simulations")
async def list_simulations():
    from app.decision_ai.engine import decision_engine
    return decision_engine.get_simulations()

# Knowledge Brain routes
@router.post("/knowledge-brain/add")
async def add_knowledge(name: str, category: str, content: dict | None = None):
    from app.knowledge_brain.enterprise_graph import EnterpriseKnowledgeGraph
    graph = EnterpriseKnowledgeGraph()
    node_id = graph.add_knowledge(name, category, content)
    return {"node_id": node_id, "name": name}

@router.post("/knowledge-brain/link")
async def link_knowledge(source_id: str, target_id: str, relationship: str):
    from app.knowledge_brain.enterprise_graph import EnterpriseKnowledgeGraph
    graph = EnterpriseKnowledgeGraph()
    graph.link_knowledge(source_id, target_id, relationship)
    return {"linked": True}

@router.get("/knowledge-brain/search")
async def search_knowledge(query: str, limit: int = 10):
    from app.knowledge_brain.enterprise_graph import EnterpriseKnowledgeGraph
    graph = EnterpriseKnowledgeGraph()
    return await graph.semantic_search(query, limit)

@router.get("/knowledge-brain/stats")
async def knowledge_stats():
    from app.knowledge_brain.enterprise_graph import EnterpriseKnowledgeGraph
    graph = EnterpriseKnowledgeGraph()
    return graph.get_stats()

@router.get("/knowledge-brain/experts")
async def find_experts(skill: str):
    from app.knowledge_brain.expertise_locator import ExpertiseLocator
    locator = ExpertiseLocator()
    return await locator.find_experts(skill)

# Marketplace routes
@router.post("/marketplace/publish")
async def publish_asset(name: str, asset_type: str, organization: str, description: str):
    from app.enterprise_marketplace.marketplace import EnterpriseMarketplace
    mp = EnterpriseMarketplace()
    return await mp.publish_asset(name, asset_type, organization, description)

@router.get("/marketplace/search")
async def search_assets(query: str | None = None, asset_type: str | None = None):
    from app.enterprise_marketplace.marketplace import EnterpriseMarketplace
    mp = EnterpriseMarketplace()
    return mp.search_assets(query, asset_type)

@router.post("/marketplace/{asset_id}/install")
async def install_asset(asset_id: str):
    from app.enterprise_marketplace.marketplace import EnterpriseMarketplace
    mp = EnterpriseMarketplace()
    return await mp.install_asset(asset_id)

@router.get("/marketplace/popular")
async def get_popular_assets(limit: int = 10):
    from app.enterprise_marketplace.marketplace import EnterpriseMarketplace
    mp = EnterpriseMarketplace()
    return mp.get_popular(limit)

# Optimizer routes
@router.post("/optimizer/analyze")
async def analyze_processes(org_id: str):
    from app.enterprise_optimizer.optimizer import EnterpriseOptimizer
    opt = EnterpriseOptimizer()
    return await opt.analyze_processes(org_id)

@router.post("/optimizer/bottlenecks")
async def detect_bottlenecks(process_data: list[dict]):
    from app.enterprise_optimizer.optimizer import EnterpriseOptimizer
    opt = EnterpriseOptimizer()
    return await opt.detect_bottlenecks(process_data)

@router.post("/optimizer/workforce")
async def optimize_workforce(workforce_data: dict):
    from app.enterprise_optimizer.optimizer import EnterpriseOptimizer
    opt = EnterpriseOptimizer()
    return await opt.optimize_workforce(workforce_data)

@router.get("/optimizer/recommendations/{org_id}")
async def get_recommendations(org_id: str):
    from app.enterprise_optimizer.optimizer import EnterpriseOptimizer
    opt = EnterpriseOptimizer()
    return await opt.recommend_priorities(org_id)
