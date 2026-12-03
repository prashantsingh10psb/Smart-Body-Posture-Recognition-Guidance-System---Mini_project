"""
Feedback Controller (Visual Overlay & Audio Guidance)
Smart Body Posture Recognition & Guidance System
"""

import time
from typing import Dict, List, Optional, Tuple, Any


class FeedbackController:
    """
    Manages real-time visual prompts and debounced audio guidance.
    Enforces the acceptance criterion: audio prompts are triggered after an error
    persists for >= 2.0 seconds, with appropriate anti-spam cooldowns.
    """

    def __init__(
        self,
        audio_delay_seconds: float = 2.0,
        audio_cooldown_seconds: float = 6.0,
    ):
        self.audio_delay_seconds = audio_delay_seconds
        self.audio_cooldown_seconds = audio_cooldown_seconds

        # Error tracking: error_id -> first_seen_time
        self.error_start_times: Dict[str, float] = {}
        # Cooldown tracking: error_id -> last_spoken_time
        self.last_spoken_times: Dict[str, float] = {}

        self.last_audio_prompt: Optional[str] = None
        self.last_visual_message: Optional[str] = None

    def process_errors(
        self,
        errors: List[Dict[str, Any]],
        person_present: bool = True,
    ) -> Dict[str, Any]:
        """
        Evaluates current errors and produces feedback directives.
        Returns:
        {
            "visualMessage": str,
            "audioPrompt": Optional[str],
            "shouldSpeak": bool,
            "highlightJoints": List[str],
            "activeErrors": List[Dict]
        }
        """
        now = time.time()

        if not person_present:
            self.error_start_times.clear()
            return {
                "visualMessage": "Welcome! Please sit or stand in front of the kiosk to begin.",
                "audioPrompt": None,
                "shouldSpeak": False,
                "highlightJoints": [],
                "activeErrors": [],
            }

        if not errors:
            self.error_start_times.clear()
            return {
                "visualMessage": "Great posture! Hold steady to start measurement.",
                "audioPrompt": None,
                "shouldSpeak": False,
                "highlightJoints": [],
                "activeErrors": [],
            }

        current_error_ids = set()
        audio_to_speak: Optional[str] = None
        highlight_joints: List[str] = []

        # Find primary visual error and candidates for audio prompt
        for err in errors:
            rule_id = err.get("ruleId", "UNKNOWN")
            current_error_ids.add(rule_id)

            # Record onset time
            if rule_id not in self.error_start_times:
                self.error_start_times[rule_id] = now

            duration = now - self.error_start_times[rule_id]
            last_spoken = self.last_spoken_times.get(rule_id, 0.0)

            for j in err.get("highlightJoints", []):
                if j not in highlight_joints:
                    highlight_joints.append(j)

            # Check persistence threshold (>= 2s) and cooldown
            if (duration >= self.audio_delay_seconds) and (now - last_spoken >= self.audio_cooldown_seconds):
                if audio_to_speak is None:  # Speak the highest priority pending error
                    audio_to_speak = err.get("audioPrompt", err.get("visualMessage"))
                    self.last_spoken_times[rule_id] = now

        # Prune cleared errors
        cleared_ids = set(self.error_start_times.keys()) - current_error_ids
        for cid in cleared_ids:
            del self.error_start_times[cid]

        visual_message = errors[0].get("visualMessage", "Please adjust your posture")
        self.last_visual_message = visual_message
        if audio_to_speak:
            self.last_audio_prompt = audio_to_speak

        return {
            "visualMessage": visual_message,
            "audioPrompt": audio_to_speak,
            "shouldSpeak": audio_to_speak is not None,
            "highlightJoints": highlight_joints,
            "activeErrors": errors,
        }

    def reset(self) -> None:
        """Resets feedback state and timers."""
        self.error_start_times.clear()
        self.last_spoken_times.clear()
        self.last_audio_prompt = None
        self.last_visual_message = None
