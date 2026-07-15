import asyncio
from datetime import datetime, timezone, timedelta
import random

from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy import select

from app.core.config import get_settings
from app.core.database import Base
from app.core.security import hash_password
from app.models.user import User, CognitiveLevel
from app.models.challenge import (
    Challenge, ChallengeCategory, Difficulty, AnswerType,
    ChallengeAttempt, AttemptStatus,
)

settings = get_settings()
engine = create_async_engine(settings.DATABASE_URL, echo=False)
async_session = async_sessionmaker(engine, class_=AsyncSession)


CHALLENGES = [
    {
        "title": "Rewrite This Email",
        "description": "Rewrite a poorly written email to be clear and professional.",
        "category": ChallengeCategory.writing,
        "difficulty": Difficulty.easy,
        "time_limit_seconds": 300,
        "prompt": (
            'Rewrite the following email to be professional and clear:\n\n'
            '"hey can u send me that report by tomorrow i need it for the meeting '
            'with the client also can u fix the numbers on page 3 they look wrong '
            'to me thx"'
        ),
        "expected_answer_type": AnswerType.text,
        "sample_solution": (
            "Subject: Report Request for Tomorrow's Client Meeting\n\n"
            "Hi [Name],\n\n"
            "Could you please send me the report by tomorrow? I need it for the "
            "client meeting. Also, could you review and correct the figures on "
            "page 3? They appear to contain some errors.\n\n"
            "Thank you for your help.\n\nBest regards,"
        ),
        "evaluation_criteria": {"clarity": 30, "professionalism": 30, "completeness": 20, "grammar": 20},
    },
    {
        "title": "Fix the SQL Query",
        "description": "Write a SQL query to solve a data problem.",
        "category": ChallengeCategory.coding,
        "difficulty": Difficulty.medium,
        "time_limit_seconds": 300,
        "prompt": (
            "Write a SQL query to find all users who signed up in the last 7 days "
            "and have completed at least 3 challenges.\n\n"
            "Tables:\n"
            "- users (id, email, name, created_at)\n"
            "- challenge_attempts (id, user_id, challenge_id, status, evaluated_at)\n\n"
            "Return: user email, name, and total challenges completed.\n"
            "Order by challenges completed descending."
        ),
        "expected_answer_type": AnswerType.code,
        "sample_solution": (
            "SELECT u.email, u.name, COUNT(ca.id) as challenges_completed\n"
            "FROM users u\n"
            "JOIN challenge_attempts ca ON ca.user_id = u.id\n"
            "WHERE u.created_at >= NOW() - INTERVAL '7 days'\n"
            "  AND ca.status = 'evaluated'\n"
            "GROUP BY u.id, u.email, u.name\n"
            "HAVING COUNT(ca.id) >= 3\n"
            "ORDER BY challenges_completed DESC;"
        ),
        "evaluation_criteria": {"correctness": 40, "efficiency": 20, "readability": 20, "edge_cases": 20},
    },
    {
        "title": "Critical Thinking: Analyze This Claim",
        "description": "Evaluate a claim critically and provide your analysis.",
        "category": ChallengeCategory.critical_thinking,
        "difficulty": Difficulty.hard,
        "time_limit_seconds": 300,
        "prompt": (
            'Analyze this claim: "AI will replace all programmers within 5 years."\n\n'
            "Consider:\n"
            "1. What assumptions does this claim make?\n"
            "2. What evidence supports or contradicts it?\n"
            "3. What are the nuances being missed?\n"
            "4. What would need to be true for this to happen?"
        ),
        "expected_answer_type": AnswerType.text,
        "evaluation_criteria": {"depth": 30, "balance": 25, "evidence": 25, "nuance": 20},
    },
    {
        "title": "Decision Making: Prioritize Features",
        "description": "Make a product decision with limited information.",
        "category": ChallengeCategory.decision,
        "difficulty": Difficulty.medium,
        "time_limit_seconds": 300,
        "prompt": (
            "You have 3 features to choose from for your next sprint. You can only pick one.\n\n"
            "Feature A: Will increase retention by estimated 15% (high confidence)\n"
            "Feature B: Will attract new users (medium confidence, could be 10-50% increase)\n"
            "Feature C: Will reduce support tickets by 30% (high confidence)\n\n"
            "Constraints:\n"
            "- Team capacity is limited\n"
            "- Next quarters goal is user growth\n"
            "- Support costs are eating into margins\n\n"
            "Which feature do you choose and why?"
        ),
        "expected_answer_type": AnswerType.text,
        "evaluation_criteria": {"reasoning": 35, "strategic_alignment": 30, "risk_awareness": 20, "clarity": 15},
    },
    {
        "title": "Memory: Recall and Reconstruct",
        "description": "Test your memory by reconstructing information from a brief study period.",
        "category": ChallengeCategory.memory,
        "difficulty": Difficulty.easy,
        "time_limit_seconds": 180,
        "prompt": (
            "Study these facts for 30 seconds, then answer without looking:\n\n"
            "Company: TechNova Inc.\n"
            "Founded: March 2019\n"
            "CEO: Sarah Chen\n"
            "Revenue 2024: $4.2M\n"
            "Employees: 47\n"
            "HQ: Austin, TX\n"
            "Key Product: DataPilot (analytics platform)\n"
            "Main Competitor: AnalyticsPro\n"
            "Funding: Series B, $12M (2022)\n"
            "Next Goal: IPO in 2026\n\n"
            "Questions:\n"
            "1. Who is the CEO?\n"
            "2. What year was the company founded?\n"
            "3. What is their main product?\n"
            "4. How much funding did they raise in Series B?\n"
            "5. What is their next goal?"
        ),
        "expected_answer_type": AnswerType.text,
        "sample_solution": "1. Sarah Chen, 2. 2019, 3. DataPilot, 4. $12M, 5. IPO in 2026",
    },
    {
        "title": "System Design: Scale a Chat System",
        "description": "Design a scalable chat system architecture.",
        "category": ChallengeCategory.system_design,
        "difficulty": Difficulty.expert,
        "time_limit_seconds": 300,
        "prompt": (
            "Design a real-time chat system that supports:\n"
            "- 10 million concurrent users\n"
            "- Group chats up to 500 members\n"
            "- Message history (last 30 days)\n"
            "- File sharing (up to 100MB)\n"
            "- Read receipts and typing indicators\n\n"
            "Provide:\n"
            "1. High-level architecture\n"
            "2. Key technology choices\n"
            "3. How you would handle message ordering\n"
            "4. How you would scale the system"
        ),
        "expected_answer_type": AnswerType.text,
        "evaluation_criteria": {"architecture": 30, "scalability": 25, "tradeoffs": 25, "completeness": 20},
    },
    {
        "title": "Bug Fix: Find the Issue",
        "description": "Identify and fix a bug in the code.",
        "category": ChallengeCategory.bug_fixing,
        "difficulty": Difficulty.medium,
        "time_limit_seconds": 300,
        "prompt": (
            "Find and fix the bug in this code:\n\n"
            "def merge_sorted_lists(list1, list2):\n"
            "    result = []\n"
            "    i = j = 0\n"
            "    while i < len(list1) and j < len(list2):\n"
            "        if list1[i] <= list2[j]:\n"
            "            result.append(list1[i])\n"
            "            i += 1\n"
            "        else:\n"
            "            result.append(list2[j])\n"
            "            j += 1\n"
            "    result.extend(list1[i:])\n"
            "    return result\n\n"
            "What is wrong? Fix it and explain."
        ),
        "expected_answer_type": AnswerType.code,
        "sample_solution": (
            "The bug is that list2[j:] is not appended after the while loop. "
            "The code only extends with list1[i:] but misses remaining elements "
            "from list2. Fix: add result.extend(list2[j:]) after "
            "result.extend(list1[i:])."
        ),
    },
    {
        "title": "Product Design: Improve Onboarding",
        "description": "Design a better onboarding experience.",
        "category": ChallengeCategory.product_design,
        "difficulty": Difficulty.hard,
        "time_limit_seconds": 300,
        "prompt": (
            "Your app has a 40% drop-off during onboarding (Step 3 of 5).\n\n"
            "Current flow:\n"
            "Step 1: Sign up (email) - 95% complete\n"
            "Step 2: Profile setup (name, avatar) - 88% complete\n"
            "Step 3: Connect integrations (Google, Slack, GitHub) - 55% complete\n"
            "Step 4: Preferences - 90% complete (of those who reach it)\n"
            "Step 5: Tutorial - 85% complete (of those who reach it)\n\n"
            "Design a solution to reduce the drop-off at Step 3. Consider user "
            "psychology, UX patterns, and data."
        ),
        "expected_answer_type": AnswerType.text,
        "evaluation_criteria": {"user_empathy": 30, "creativity": 25, "feasibility": 25, "data_awareness": 20},
    },
    {
        "title": "Math: Probability Puzzle",
        "description": "Solve a probability problem.",
        "category": ChallengeCategory.math,
        "difficulty": Difficulty.hard,
        "time_limit_seconds": 300,
        "prompt": (
            "You have a bag with 5 red balls and 3 blue balls. You draw 3 balls "
            "without replacement.\n\n"
            "What is the probability that:\n"
            "1. All 3 are red?\n"
            "2. Exactly 2 are red and 1 is blue?\n"
            "3. At least 1 is blue?\n\n"
            "Show your work."
        ),
        "expected_answer_type": AnswerType.text,
        "sample_solution": (
            "1. P(all red) = (5/8)(4/7)(3/6) = 60/336 = 5/28 ~ 17.9%\n"
            "2. P(2 red, 1 blue) = 3 x (5/8)(4/7)(3/6) = 180/336 = 15/28 ~ 53.6%\n"
            "3. P(at least 1 blue) = 1 - P(all red) = 1 - 5/28 = 23/28 ~ 82.1%"
        ),
    },
    {
        "title": "Communication: Explain Complex Topic",
        "description": "Explain a technical concept to a non-technical audience.",
        "category": ChallengeCategory.communication,
        "difficulty": Difficulty.medium,
        "time_limit_seconds": 300,
        "prompt": (
            'Explain "blockchain" to a 10-year-old in 3-4 sentences. '
            "Use an analogy they would understand. Avoid any technical jargon."
        ),
        "expected_answer_type": AnswerType.text,
        "evaluation_criteria": {"simplicity": 35, "accuracy": 30, "engagement": 20, "completeness": 15},
    },
    {
        "title": "Interview: Behavioral Question",
        "description": "Answer a behavioral interview question.",
        "category": ChallengeCategory.interview,
        "difficulty": Difficulty.medium,
        "time_limit_seconds": 300,
        "prompt": (
            "Tell me about a time when you had to make a difficult technical "
            "decision with incomplete information. What was the situation, "
            "what did you decide, and what was the outcome?\n\n"
            "Use the STAR method (Situation, Task, Action, Result)."
        ),
        "expected_answer_type": AnswerType.text,
        "evaluation_criteria": {"structure": 25, "specificity": 25, "reflection": 25, "impact": 25},
    },
    {
        "title": "Presentation: Structure a Talk",
        "description": "Create an outline for a technical presentation.",
        "category": ChallengeCategory.presentation,
        "difficulty": Difficulty.easy,
        "time_limit_seconds": 300,
        "prompt": (
            'Create a 10-minute presentation outline on "Why Every Developer '
            'Should Understand Database Indexing."\n\n'
            "Include:\n"
            "- Title\n"
            "- 3-5 key points\n"
            "- A compelling opening\n"
            "- A strong close"
        ),
        "expected_answer_type": AnswerType.text,
        "evaluation_criteria": {"structure": 30, "content_depth": 25, "engagement": 25, "clarity": 20},
    },
]


async def seed():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)

    async with async_session() as db:
        demo_user = User(
            email="demo@flexor.ai",
            name="Demo User",
            password_hash=hash_password("demo1234"),
            cognitive_score=72.5,
            xp=2400,
            level=CognitiveLevel.thinker,
            streak_days=14,
            ai_dependence_score=35.0,
        )
        db.add(demo_user)
        await db.flush()

        admin_user = User(
            email="admin@flexor.ai",
            name="Admin User",
            password_hash=hash_password("admin1234"),
            is_admin=True,
            cognitive_score=88.0,
            xp=8500,
            level=CognitiveLevel.strategist,
            streak_days=30,
            ai_dependence_score=15.0,
        )
        db.add(admin_user)
        await db.flush()

        for challenge_data in CHALLENGES:
            challenge = Challenge(**challenge_data)
            db.add(challenge)

        await db.flush()

        now = datetime.now(timezone.utc)
        result = await db.execute(select(Challenge))
        challenges = result.scalars().all()

        for _ in range(20):
            challenge = random.choice(challenges)
            days_ago = random.randint(0, 29)
            attempt = ChallengeAttempt(
                user_id=demo_user.id,
                challenge_id=challenge.id,
                answer="Sample answer for demo purposes.",
                time_taken_seconds=random.randint(60, 280),
                accuracy_score=random.uniform(50, 95),
                originality_score=random.uniform(40, 90),
                reasoning_score=random.uniform(45, 95),
                speed_score=random.uniform(50, 100),
                confidence_score=random.uniform(50, 95),
                overall_score=random.uniform(50, 95),
                status=AttemptStatus.evaluated,
                used_ai_hint=random.choice([True, False]),
                started_at=now - timedelta(days=days_ago),
                submitted_at=now - timedelta(days=days_ago, minutes=-5),
                evaluated_at=now - timedelta(days=days_ago, minutes=-4),
            )
            db.add(attempt)

        await db.commit()
        print("Seed data created successfully!")


if __name__ == "__main__":
    asyncio.run(seed())
