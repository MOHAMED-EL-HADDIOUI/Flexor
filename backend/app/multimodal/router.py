"""Multimodal Router — Route requests to appropriate analyzer."""
from app.multimodal.vision import VisionAnalyzer
from app.multimodal.voice import VoiceAnalyzer
from app.multimodal.document_ai import DocumentIntelligence


class MultimodalRouter:
    def __init__(self):
        self.vision = VisionAnalyzer()
        self.voice = VoiceAnalyzer()
        self.document = DocumentIntelligence()

    async def route(self, modality: str, user_id: str, data: dict) -> dict:
        if modality == "vision":
            return await self.vision.analyze_interaction(user_id, data)
        elif modality == "voice":
            return await self.voice.analyze_speech(user_id, data)
        elif modality == "document":
            return await self.document.analyze_document(data.get("document_id", ""), data.get("content", ""), data.get("type", "text"))
        else:
            return {"error": f"Unknown modality: {modality}"}

    async def get_user_profile(self, user_id: str) -> dict:
        vision_patterns = self.vision.get_patterns(user_id)
        voice_signals = await self.voice.get_cognitive_signals(user_id)

        return {
            "visual_patterns": vision_patterns,
            "voice_signals": voice_signals,
            "modalities_used": ["vision", "voice"] if vision_patterns and voice_signals.get("confidence", 0) > 0.5 else [],
        }
