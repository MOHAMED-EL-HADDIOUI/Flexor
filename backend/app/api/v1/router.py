from fastapi import APIRouter

from app.api.v1 import auth, challenges, dashboard, achievements, leaderboard, notifications, organizations, admin, reports, coach, intelligence

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(challenges.router, prefix="/challenges", tags=["challenges"])
api_router.include_router(dashboard.router, prefix="/dashboard", tags=["dashboard"])
api_router.include_router(achievements.router, prefix="/achievements", tags=["achievements"])
api_router.include_router(leaderboard.router, prefix="/leaderboard", tags=["leaderboard"])
api_router.include_router(notifications.router, prefix="/notifications", tags=["notifications"])
api_router.include_router(organizations.router, prefix="/organizations", tags=["organizations"])
api_router.include_router(admin.router, prefix="/admin", tags=["admin"])
api_router.include_router(reports.router, prefix="/reports", tags=["reports"])
api_router.include_router(coach.router, prefix="/coach", tags=["coach"])
api_router.include_router(intelligence.router, prefix="/intelligence", tags=["intelligence"])
