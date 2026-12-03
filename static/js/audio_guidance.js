/**
 * Audio Guidance Prompts and Synthesizer Module
 * Smart Body Posture Recognition & Guidance System
 */

class AudioGuidanceService {
  constructor() {
    this.enabled = true;
    this.synth = window.speechSynthesis;
    this.currentVoice = null;
    this.lastSpokenText = "";
    this.lastSpokenTime = 0;
    this.speechRate = 1.0;
    this.audioCtx = null;

    this.initVoices();
    if (speechSynthesis.onvoiceschanged !== undefined) {
      speechSynthesis.onvoiceschanged = () => this.initVoices();
    }
  }

  initVoices() {
    if (!this.synth) return;
    const voices = this.synth.getVoices();
    // Prefer crisp English voices
    this.currentVoice = voices.find(v => v.lang.startsWith("en") && (v.name.includes("Natural") || v.name.includes("Google") || v.name.includes("Samantha"))) || voices[0];
  }

  getAudioContext() {
    if (!this.audioCtx) {
      const AudioContext = window.AudioContext || window.webkitAudioContext;
      if (AudioContext) {
        this.audioCtx = new AudioContext();
      }
    }
    if (this.audioCtx && this.audioCtx.state === "suspended") {
      this.audioCtx.resume();
    }
    return this.audioCtx;
  }

  toggle(enabled) {
    this.enabled = (enabled !== undefined) ? enabled : !this.enabled;
    if (!this.enabled && this.synth) {
      this.synth.cancel();
    }
    return this.enabled;
  }

  speak(text, priority = false) {
    if (!this.enabled || !this.synth || !text) return;

    const now = Date.now();
    // Debounce exact duplicate prompts within 5 seconds unless priority
    if (!priority && text === this.lastSpokenText && (now - this.lastSpokenTime < 5000)) {
      return;
    }

    this.lastSpokenText = text;
    this.lastSpokenTime = now;

    // Cancel currently speaking non-priority queue
    if (this.synth.speaking) {
      this.synth.cancel();
    }

    const utterThis = new SpeechSynthesisUtterance(text);
    if (this.currentVoice) {
      utterThis.voice = this.currentVoice;
    }
    utterThis.rate = this.speechRate;
    utterThis.pitch = 1.0;
    utterThis.volume = 0.95;

    this.synth.speak(utterThis);
  }

  playSuccessChime() {
    if (!this.enabled) return;
    try {
      const ctx = this.getAudioContext();
      if (!ctx) return;

      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.connect(gain);
      gain.connect(ctx.destination);

      osc.type = "sine";
      const now = ctx.currentTime;

      // Two-tone rising chime (C5 -> G5)
      osc.frequency.setValueAtTime(523.25, now);
      osc.frequency.exponentialRampToValueAtTime(783.99, now + 0.15);

      gain.gain.setValueAtTime(0.3, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + 0.45);

      osc.start(now);
      osc.stop(now + 0.45);
    } catch (e) {
      console.warn("Audio chime error:", e);
    }
  }

  playWarningBeep() {
    if (!this.enabled) return;
    try {
      const ctx = this.getAudioContext();
      if (!ctx) return;

      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.connect(gain);
      gain.connect(ctx.destination);

      osc.type = "triangle";
      const now = ctx.currentTime;

      osc.frequency.setValueAtTime(320.0, now);
      gain.gain.setValueAtTime(0.2, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + 0.2);

      osc.start(now);
      osc.stop(now + 0.2);
    } catch (e) {
      console.warn("Audio warning beep error:", e);
    }
  }
}

window.AudioGuidanceService = AudioGuidanceService;
