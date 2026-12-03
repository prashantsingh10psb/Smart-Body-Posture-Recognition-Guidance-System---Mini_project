"""
Text-to-Speech Engine for Kiosk Audio Prompts
Smart Body Posture Recognition & Guidance System
"""

import threading
import queue
import time
from typing import Optional

try:
    import pyttsx3
    PYTTSX3_AVAILABLE = True
except ImportError:
    PYTTSX3_AVAILABLE = False

from config.settings import TTS_ENABLED, TTS_RATE, TTS_VOLUME


class TTSEngine:
    """Non-blocking background Text-To-Speech worker for local audio prompts."""

    def __init__(self, enabled: bool = TTS_ENABLED, rate: int = TTS_RATE, volume: float = TTS_VOLUME):
        self.enabled = enabled and PYTTSX3_AVAILABLE
        self.rate = rate
        self.volume = volume
        self.queue: queue.Queue = queue.Queue()
        self.worker_thread: Optional[threading.Thread] = None
        self.running: bool = False

        if self.enabled:
            self._start_worker()

    def _start_worker(self) -> None:
        self.running = True
        self.worker_thread = threading.Thread(target=self._worker_loop, daemon=True)
        self.worker_thread.start()

    def _worker_loop(self) -> None:
        engine = None
        try:
            engine = pyttsx3.init()
            engine.setProperty("rate", self.rate)
            engine.setProperty("volume", self.volume)
        except Exception as e:
            print(f"[TTSEngine] Init warning: {e}")
            self.enabled = False
            return

        while self.running:
            try:
                text = self.queue.get(timeout=0.5)
                if text is None:
                    break
                try:
                    engine.say(text)
                    engine.runAndWait()
                except Exception as ex:
                    print(f"[TTSEngine] Speech error: {ex}")
                finally:
                    self.queue.task_done()
            except queue.Empty:
                continue

    def speak(self, text: str) -> None:
        """Enqueues a spoken guidance prompt asynchronously."""
        if not self.enabled or not text:
            return
        # Avoid queuing too many messages
        if self.queue.qsize() < 3:
            self.queue.put(text)

    def stop(self) -> None:
        """Stops the speech worker thread."""
        self.running = False
        if self.enabled:
            self.queue.put(None)
            if self.worker_thread and self.worker_thread.is_alive():
                self.worker_thread.join(timeout=1.0)
