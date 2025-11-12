# Local Detection Enhancement Implementation Guide

This guide outlines how to extend the existing AI Text Detector with research-backed, primarily local methods while leaving the current Gemini integration untouched.

## 1. Reference Corpora & Label Collection
- Assemble a balanced dataset of human- and AI-authored texts (e.g., HC3, M4-Bench, open literature/public-domain essays).
- Create an external batching script to invoke Gemini **once per sample** using the existing prompt to capture reference labels (overall, formality, repetition, etc.).
- Store outputs in `calibration_data.json` with metadata (source, genre, word count). Keep this script outside the single HTML app.

## 2. Local Feature Engineering
Implement feature extraction modules inside the app (or preload via separate JS modules).

### 2.1 GLTR-Style Token Rank Metrics
- Load an ONNX quantized GPT-2-small (or similar) logits head client-side.
- For each token, record the rank bucket of the actual next token (1, 2–10, 11–100, >100).
- Produce histogram features and optional visualization mirroring GLTR (Gehrmann et al., 2019).

### 2.2 DetectGPT Curvature Approximation
- Using the same local LM, compute log-likelihood of each sentence and multiple perturbed versions (Mitchell et al., 2023).
- Curvature ≈ average(log P(original) - log P(perturbation)). Higher curvature → AI-like.
- Aggregate mean, variance, and quantiles as detector features.

### 2.3 Watermark Residue Analysis
- Implement pseudo-random green-/red-list hashing per Kirchenbauer et al., 2023.
- Calculate proportion of tokens aligning with suspected watermark lists; return binary flag + confidence.

### 2.4 Stylometry & Discourse Metrics
- Enhance existing vocabulary/complexity detectors with:
  - POS bi-/tri-gram frequencies.
  - Function-word ratios (per Stamatatos, 2009).
  - Sentence embedding variance using MiniLM or GTE models for semantic burstiness (Holtzman et al., 2020).
  - Discourse marker density (transitions per 100 words).

## 3. Lightweight Modeling Pipeline
- Offline, use the collected dataset to fit models that map engineered features to Gemini-provided labels.
- Suggested models: logistic regression for classification (AI vs human) and ridge/gradient boosting for metric regression.
- Perform cross-validation and retain coefficients/trees in JSON format for client-side inference (e.g., simple matrix multiply or decision rules).

## 4. Client-Side Integration
- Embed trained model parameters in the HTML app (or load from static JSON).
- Implement evaluation utilities to compute detector scores deterministically from features.
- Add the new detectors to `ScoreAggregator` with weights inferred from logistic regression probabilities (Platt scaling or isotonic calibration recommended).
- Provide a UI toggle: **Local Ensemble (default)** vs **Local + Gemini Verification**.

## 5. Evaluation & Calibration
- Hold out a validation split to benchmark accuracy, precision/recall, and calibration curves against Gemini outputs.
- Document results in `TECHNICAL_OVERVIEW.md`, highlighting performance deltas and confidence intervals.

## 6. Maintenance Strategy
- Schedule periodic re-labeling runs (optional) if drift is observed.
- Monitor for new watermark schemes or LLM behaviors; update feature extractors accordingly.
- Keep references updated (e.g., DetectGPT, GLTR, watermarking research).

## Key References
- Gehrmann et al., 2019 — GLTR token-rank histograms.
- Mitchell et al., 2023 — DetectGPT curvature scoring.
- Kirchenbauer et al., 2023 — Robust watermarking detection.
- Stamatatos, 2009 — Stylometric feature baselines.
- Holtzman et al., 2020 — Semantic burstiness and repetition behavior in language models.
