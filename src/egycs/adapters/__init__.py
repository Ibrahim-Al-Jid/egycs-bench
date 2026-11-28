"""ASR adapters. Each adapter exposes name, settings (dict) and transcribe(wav_path) -> str.
Heavy dependencies are imported lazily inside the adapter, so the core package stays standard-library only."""
from typing import Callable, Dict


class MockAdapter:
    """SIMULATION ONLY. Returns canned text keyed by clip file name. Used to test the harness, never to report model quality."""
    simulation = True

    def __init__(self, table: Dict[str, str], name: str = "mock-simulation"):
        self.name, self.table = name, table
        self.settings = {"kind": "SIMULATION"}

    def transcribe(self, wav_path: str) -> str:
        import os
        return self.table.get(os.path.basename(wav_path), "")


class WhisperAdapter:
    """openai-whisper-compatible via the `transformers` pipeline. Not run in this repo yet (no audio, no model weights here)."""
    simulation = False

    def __init__(self, model_id: str, revision: str, language: str = "ar", num_beams: int = 1):
        self.name = model_id
        self.settings = {"model_id": model_id, "revision": revision, "language": language,
                         "num_beams": num_beams, "task": "transcribe"}
        self._pipe = None

    def transcribe(self, wav_path: str) -> str:
        if self._pipe is None:
            from transformers import pipeline  # lazy
            self._pipe = pipeline("automatic-speech-recognition", model=self.name,
                                  revision=self.settings["revision"])
        out = self._pipe(wav_path, generate_kwargs={"language": self.settings["language"],
                         "task": "transcribe", "num_beams": self.settings["num_beams"]})
        return out["text"]


class FasterWhisperAdapter:
    """faster-whisper (CTranslate2), CPU int8, greedy decoding, no VAD, temperature 0, no previous-text conditioning.
    Free path: weights download from Hugging Face without an account."""
    simulation = False

    def __init__(self, model_id: str, revision: str, language: str = "ar"):
        self.name = model_id
        self.settings = {"model_id": model_id, "revision": revision, "language": language, "beam_size": 1,
                         "temperature": 0.0, "vad_filter": False, "condition_on_previous_text": False,
                         "compute_type": "int8", "device": "cpu", "cpu_threads": 1}
        self._m = None

    def load(self):
        if self._m is None:
            import faster_whisper
            self.settings["faster_whisper_version"] = faster_whisper.__version__
            self._m = faster_whisper.WhisperModel(self.name, device="cpu", compute_type="int8",
                                                  cpu_threads=1, revision=self.settings["revision"])

    def transcribe(self, wav_path: str) -> str:
        self.load()
        segs, _ = self._m.transcribe(wav_path, language=self.settings["language"], beam_size=1,
                                     temperature=0.0, vad_filter=False, condition_on_previous_text=False)
        return " ".join(s.text.strip() for s in segs)


REGISTRY: Dict[str, Callable] = {"whisper": WhisperAdapter, "faster-whisper": FasterWhisperAdapter}
