# AI Text Detector - Quick Reference Guide

## Overview
This document provides a quick summary of the AI Text Detector project - a single-page website that analyzes text to determine the likelihood it was AI-generated using Google Gemini API and multiple detection techniques.

---

## The 6 Detection Methods at a Glance

| Method | Formula | What It Detects | AI Indicator |
|--------|---------|-----------------|--------------|
| **Gemini API** | Prompt-based semantic analysis | Overly formal language, generic patterns, lack of perspective | High complexity, low creativity |
| **Entropy** | $H = -\sum p_i \log_2(p_i)$ | Predictability of word sequences | Low entropy = predictable = AI |
| **Perplexity** | $PP = 2^{-\frac{1}{N}\sum \log P(w_i)}$ | How "surprised" a language model would be | Low perplexity = expected = AI |
| **Vocabulary** | $TTR = \frac{\text{unique words}}{\text{total words}}$ | Word diversity and repetition | Low TTR = repetitive = AI |
| **Complexity** | $CV = \frac{\sigma}{\mu} \times 100$ | Variation in sentence structure | Low variation = formulaic = AI |
| **Patterns** | Statistical n-gram analysis | Suspicious phrase/word frequencies | High transition words, repeated phrases = AI |

---

## Quick Score Interpretation

```
0-10%    ████░░░░░░░░░░░░░░░ Very Unlikely AI
11-40%   ██████░░░░░░░░░░░░░░ Unlikely AI
41-60%   ██████████░░░░░░░░░░ Unclear / Mixed
61-85%   ███████████████░░░░░░ Possibly AI
86-100%  ████████████████████ Likely AI
```

---

## Key Mathematical Concepts Simplified

### Shannon Entropy (Measures Predictability)
- **Low entropy** → Words are predictable → More likely AI
- **High entropy** → Words are varied → More likely human
- Think: "The the the" has very low entropy (boring)

### Perplexity (Measures Surprise Factor)
- **Low perplexity** → Model predicts text well → Likely AI
- **High perplexity** → Model surprised by text → Likely human
- Think: AI generates text a model also generates → Low surprise

### Type-Token Ratio (Measures Diversity)
- **Low ratio** (0.2) → Uses same words repeatedly → AI tendency
- **High ratio** (0.5+) → Uses varied vocabulary → Human tendency
- Calculate: unique_words ÷ total_words

### Sentence Variation (Measures Structure)
- **Low variation** → All sentences similar length → AI tendency
- **High variation** → Mixed sentence lengths → Human tendency
- Humans write short AND long sentences naturally

---

## Detection Weights (Importance)

```
Gemini API:              ████████████ 30%
Entropy Analysis:        ████████     20%
Perplexity Scoring:      ████████     20%
Vocabulary Richness:     ██████       15%
Sentence Complexity:     ████         10%
Pattern Detection:       ██           5%
                        ───────────────────
TOTAL:                  100%
```

---

## Human vs AI Probability Calculation

If AI likelihood = 75%:
- **P(AI)** = 0.75 = 75% likely AI
- **P(Human)** = 0.25 = 25% likely human
- **Ratio** = 0.25 ÷ 0.75 = **1:3** (AI is 3x more likely)

---

## When Text is Likely AI-Generated

✅ **Suspicious Characteristics**:
- Overly polished, formal language
- Excessive use of transition words ("Furthermore", "Moreover")
- Repetitive sentence structures
- Generic observations with no unique insight
- Perfect grammar and flow (too smooth)
- Vague statements that could apply to anything
- Lack of personal voice or opinion

---

## When Text is Likely Human-Written

✅ **Human Characteristics**:
- Varied sentence lengths and structures
- Casual language or contractions
- Occasional grammar quirks or typos
- Personal anecdotes or specific examples
- Strong voice and personality
- More "personality" in word choices
- Imperfect but natural flow

---

## Implementation Checklist

### Phase 1: Foundation
- [ ] Create HTML page structure
- [ ] Set up Gemini API authentication
- [ ] Build text input/output components
- [ ] Style with CSS (responsive design)

### Phase 2: Core Detectors
- [ ] Implement text tokenizer
- [ ] Build entropy calculator
- [ ] Build perplexity scorer
- [ ] Build vocabulary analyzer
- [ ] Build complexity analyzer
- [ ] Build pattern detector

### Phase 3: Integration
- [ ] Connect Gemini API
- [ ] Create score aggregator
- [ ] Implement verdict logic
- [ ] Build results display dashboard

### Phase 4: Polish
- [ ] Add loading states
- [ ] Add error handling
- [ ] Add sample texts
- [ ] Responsive mobile design
- [ ] Add visual indicators

### Phase 5: Testing
- [ ] Test with AI-generated samples
- [ ] Test with human-written samples
- [ ] Cross-browser testing
- [ ] Performance optimization

---

## File Structure (Single HTML Page)

```
index.html
├── Header / Title
├── Input Section
│   ├── Textarea for text input
│   ├── Character counter
│   ├── Analyze button
│   └── Sample text buttons
├── Results Section
│   ├── Main AI likelihood score (circular)
│   ├── Verdict banner
│   ├── Human vs AI ratio
│   ├── Method breakdown cards
│   └── Statistics panel
└── Scripts (Embedded or External)
    ├── app.js (main logic)
    ├── detectors.js (all 6 methods)
    └── utils.js (helpers)
```

---

## Common Detection Patterns

### AI-Generation Red Flags in Statistics

```
Low Entropy              < 4.0 bits
High Perplexity         < 30
Low Vocabulary Diversity < 0.3 TTR
High Transition Words   > 12% of text
Sentence Length CV      < 0.3 (too uniform)
Repetitive Bigrams      > 15% repeated
```

### Human-Writing Green Lights

```
Entropy                  > 5.5 bits
Perplexity              > 100
Vocabulary Diversity    > 0.45 TTR
Transition Words        5-8% of text
Sentence Length CV      > 0.5 (varied)
Rare/Unique Words       > 40% of unique words
```

---

## Setup: Getting Gemini API Key

1. Visit: https://ai.google.dev/
2. Click "Get API Key"
3. Create/select a Google Cloud project
4. Enable Generative Language API
5. Create API key
6. Add to your HTML:
   ```html
   <script>
     const GEMINI_API_KEY = "your-key-here";
   </script>
   ```

---

## Expected Detection Accuracy

Based on research and the referenced ActiveState article:

| Scenario | Expected Accuracy |
|----------|-------------------|
| Clear AI text | 85-95% |
| Clear human text | 80-90% |
| Mixed/Edited text | 60-75% |
| Very short text (<200 chars) | 50-70% |
| Very long text (>5000 chars) | 90%+ |

**Note**: No detector is 100% accurate. Combine multiple methods for best results.

---

## Example Text Analysis

### Sample AI-Generated Text
```
"Artificial intelligence has revolutionized numerous industries through 
advanced technological implementations. Furthermore, machine learning 
algorithms have demonstrated considerable efficacy in data processing. 
In conclusion, the future trajectory of AI development appears 
exceptionally promising."

Expected Results:
- Entropy: 3.8 (Low - predictable words)
- Vocabulary TTR: 0.28 (Low - repetitive)
- Perplexity: 25 (Very Low - expected words)
- Gemini Score: 85% (Formal, generic language)
→ LIKELY AI-GENERATED (78-85% likelihood)
```

### Sample Human-Written Text
```
"AI is pretty wild, right? I mean, it's everywhere now - you can use it 
to write essays, but honestly, that feels kinda lazy. I've seen some 
impressive stuff it can do, but also some really dumb mistakes. Anyway, 
it's definitely changing things, for better or worse."

Expected Results:
- Entropy: 5.8 (High - varied words)
- Vocabulary TTR: 0.52 (High - diverse)
- Perplexity: 180 (High - unexpected)
- Gemini Score: 15% (Casual, personal, varied)
→ VERY UNLIKELY AI-GENERATED (8-15% likelihood)
```

---

## Performance Goals

- Page load time: < 2 seconds
- Text analysis: < 5 seconds (with Gemini API)
- Local analysis only: < 1 second
- Support text up to 10,000 characters
- Mobile responsive: Works on all devices

---

## Next Steps

1. **Read**: Review `PROJECT_PLAN.md` for timeline
2. **Review**: Check `TECHNICAL_OVERVIEW.md` for detailed architecture
3. **Setup**: Get Gemini API credentials
4. **Start Coding**: Begin with HTML structure and styling
5. **Implement**: Add detection methods in parallel
6. **Test**: Validate accuracy with sample texts
7. **Deploy**: Push to GitHub Pages, Vercel, or Netlify

---

## Quick Links

- **Google Gemini API**: https://ai.google.dev/
- **Reference Article**: https://www.activestate.com/blog/ai-generated-text-detector/
- **GLTR Project**: http://gltr.io/
- **Hugging Face**: https://huggingface.co/

---

**Last Updated**: November 2025  
**Difficulty Level**: Intermediate (JavaScript + Math)  
**Estimated Time to Complete**: 2-3 weeks
