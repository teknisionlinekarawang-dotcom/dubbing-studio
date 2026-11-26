#!/usr/bin/env python3
"""Dubbing Studio - local web app: URL/file -> transcribe -> MT -> voice-over + subtitles (modern, feature-rich)."""
import os, json, time, uuid, threading, subprocess, asyncio, hashlib, re, shutil, glob as _glob
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent
CFG = json.loads((APP_DIR / "config.json").read_text(encoding="utf-8"))
JOBS_DIR = APP_DIR / CFG.get("jobs_dir", "jobs")
JOBS_DIR.mkdir(parents=True, exist_ok=True)
PREVIEW_DIR = JOBS_DIR / "_preview"; PREVIEW_DIR.mkdir(exist_ok=True)

# --- NOTE: full source of app.py is committed via git; see repository ---
