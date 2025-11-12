# AI Text Detector - Technical Overview

## Architecture Overview

The AI Text Detector is a **single-page application (SPA)** that runs entirely in the browser. It uses Google's Gemini API as the primary AI detection engine and combines it with statistical and linguistic analysis methods to provide comprehensive AI detection metrics.

```
┌─────────────────────────────────────────────────────┐
│              Browser / Single HTML Page             │
├─────────────────────────────────────────────────────┤
│                                                     │
│  ┌──────────────────┐      ┌──────────────────┐  │
│  │   Input Layer    │      │   Output Layer   │  │
│  │  - Text Input    │      │  - Results UI    │  │
│  │  - Validation    │      │  - Visualizations│  │
│  └────────┬─────────┘      └────────▲─────────┘  │
│           │                         │             │
│           ▼                         │             │
│  ┌─────────────────────────────────┴──────┐      │
│  │     Core Analysis Engine               │      │
│  │  ┌─────────────────────────────────┐  │      │
│  │  │  Text Processor & Tokenizer     │  │      │
│  │  │  - Sentence splitting           │  │      │
│  │  │  - Word tokenization            │  │      │
│  │  │  - Preprocessing                │  │      │
│  │  └─────────────────────────────────┘  │      │
│  │                                       │      │
│  │  ┌─────────────────────────────────┐  │      │
│  │  │  Detection Methods (6 parallel) │  │      │
│  │  │  1. Gemini Semantic Analysis    │  │      │
│  │  │  2. Entropy Analysis            │  │      │
│  │  │  3. Perplexity Scoring          │  │      │
│  │  │  4. Vocabulary Richness         │  │      │
│  │  │  5. Sentence Complexity         │  │      │
│  │  │  6. Statistical Pattern Det.    │  │      │
│  │  └─────────────────────────────────┘  │      │
│  │                                       │      │
│  │  ┌─────────────────────────────────┐  │      │
│  │  │  Score Aggregator & Weighting   │  │      │
│  │  │  - Combine all scores           │  │      │
│  │  │  - Calculate confidence         │  │      │
│  │  │  - Generate verdict             │  │      │
│  │  └─────────────────────────────────┘  │      │
│  └──────────────────────────────────────┘      │
│           │                                    │
│           ▼                                    │
│  ┌─────────────────────────────────────────┐  │
│  │  Google Gemini API (Cloud)              │  │
│  │  - Primary AI semantic analysis         │  │
│  │  - AI-specific characteristic detection │  │
│  └─────────────────────────────────────────┘  │
│                                                │
└─────────────────────────────────────────────────┘
```

---

## Detection Methods & Mathematical Models

### 1. Gemini Semantic Analysis (Weight: 30%)

**Purpose**: Leverage Google's Gemini API to detect AI-specific language patterns and characteristics.

**Implementation**:
```
Prompt Template:
"Analyze this text for AI-generation characteristics. 
Rate on a scale of 0-100 based on:
- Overly formal or structured language
- Repetitive patterns or phrases
- Lack of unique perspective
- Predictable transitions
- Generic word choices
[TEXT]

Provide a JSON response with:
{
  'ai_score': <0-100>,
  'reasoning': '<explanation>',
  'confidence': <0-100>
}"
```

**Score Calculation**:
$$\text{Gemini Score} = \frac{\text{API Response AI Score}}{100}$$

---

### 2. Entropy Analysis (Weight: 20%)

**Purpose**: Measure information density and predictability of word sequences.

**Mathematical Formula**:
$$H = -\sum_{i=1}^{n} p_i \log_2(p_i)$$

Where:
- $H$ = Shannon entropy
- $p_i$ = probability of word $i$ in the text
- Lower entropy → More predictable → Likely AI-generated

**Implementation Steps**:
1. Tokenize text into words
2. Calculate frequency of each word
3. Convert frequencies to probabilities: $p_i = \frac{f_i}{N}$
4. Apply Shannon entropy formula
5. Normalize to 0-100 scale

**Interpretation**:
- Entropy < 4.0 → Likely AI (80-100%)
- Entropy 4.0-5.5 → Possibly AI (40-80%)
- Entropy > 5.5 → Likely Human (0-40%)

---

### 3. Perplexity Scoring (Weight: 20%)

**Purpose**: Measure how "surprising" or "expected" the text is from an language model perspective.

**Mathematical Formula**:
$$PP(W) = 2^{-\frac{1}{N}\sum_{i=1}^{N}\log_2 P(w_i)}$$

Where:
- $PP(W)$ = Perplexity of word sequence
- $N$ = Number of words
- $P(w_i)$ = Probability of word $i$ given context
- Lower perplexity → More predictable → Likely AI

**Simplified Client-Side Approach**:
```
1. Calculate bigram (2-word sequence) frequencies
2. For each word, calculate: -log₂(P(word|previous_word))
3. Average these scores across all words
4. Convert to perplexity: 2^(average)
5. Map perplexity to AI likelihood (0-100%)
```

**Mapping**:
- PP < 30 → 80-100% AI
- PP 30-100 → 40-80% AI
- PP > 100 → 0-40% AI (More human-like)

---

### 4. Vocabulary Richness / Lexical Diversity (Weight: 15%)

**Purpose**: Detect monotonous or repetitive word usage patterns common in AI text.

**Formula 1 - Type-Token Ratio (TTR)**:
$$TTR = \frac{V}{N}$$

Where:
- $V$ = Number of unique (types) words
- $N$ = Total number (tokens) of words

**Formula 2 - Standardized Type-Token Ratio (STTR)**:
$$STTR = \frac{V}{\sqrt{2N}}$$
(Corrects for text length bias)

**Formula 3 - Vocabulary Richness Index**:
$$VRI = \frac{\log V}{\log N}$$
(Logarithmic correction for very long texts)

**Score Calculation**:
```
normalized_ttr = min(1, ttr / expected_ttr_for_human_text)
ai_likelihood = 100 × (1 - normalized_ttr)
```

**Interpretation**:
- TTR < 0.3 → 70-100% AI (Low diversity, repetitive)
- TTR 0.3-0.45 → 30-70% AI (Medium diversity)
- TTR > 0.45 → 0-30% AI (High diversity, human-like)

---

### 5. Sentence Complexity Analysis (Weight: 10%)

**Purpose**: Analyze sentence structure variation, which differs between AI and human writing.

**Metrics**:

**A. Average Sentence Length Consistency**:
$$CV = \frac{\sigma}{\mu} \times 100$$

Where:
- $\mu$ = Mean sentence length (words)
- $\sigma$ = Standard deviation of sentence lengths
- Low CV → Inconsistent structure → Likely AI

**B. Sentence Length Distribution**:
```
Calculate percentage of sentences in each length category:
- Very Short (< 10 words)
- Short (10-15 words)
- Medium (15-25 words)
- Long (25-35 words)
- Very Long (> 35 words)

Natural writing: Multi-modal distribution
AI writing: Concentrated in medium range
```

**C. Punctuation Diversity Score**:
$$PDS = \frac{\text{count(unique punctuation types)}}{\text{count(all punctuation)}}$$

**Score Calculation**:
```
If CV < 0.3: ai_likelihood += 20% (Too consistent)
If distribution skewed toward medium: ai_likelihood += 15%
If PDS < 0.1: ai_likelihood += 10% (Limited punctuation variety)
```

---

### 6. Statistical Pattern Detection (Weight: 5%)

**Purpose**: Identify n-gram patterns that are unusually common, suggesting AI generation.

**Bigram Analysis**:
1. Extract all 2-word sequences (bigrams)
2. Calculate frequency distribution
3. Identify "top bigrams" (most common)

**Pattern Detection**:
```javascript
// Suspicious patterns common in AI text
const suspiciousPatterns = [
  /in conclusion|in summary|to summarize/gi,
  /it is important|it should be noted/gi,
  /furthermore|moreover|additionally/gi,  // Excessive transitional words
  /\b\w+ly\s+\w+ly\b/g,  // Multiple adverbs in sequence
];

// Count occurrences
suspiciousCount = countPatternOccurrences(text);
aiLikelihood += (suspiciousCount / wordCount) × 100;
```

**Analysis Techniques**:

- **Repetition Index**: Count repeated phrases/sentences
  $$RI = \frac{\text{Repeated n-grams (n≥3)}}{\text{Total n-grams}}$$

- **Transition Word Frequency**: 
  $$TF = \frac{\text{Count of transition words}}{Total words}$$
  - Human text: 5-8%
  - AI text: 12-20%

- **Rare Word Proportion**:
  $$RWP = \frac{\text{Words appearing only once}}{\text{Total unique words}}$$
  - High RWP suggests more diverse, human-like writing

---

## Confidence Score Calculation

### Weighted Aggregation

Individual scores from all 6 methods are combined using weights:

$$\text{Final AI Score} = \sum_{i=1}^{6} w_i \times s_i$$

Where:
- $w_i$ = Weight for method $i$ (sum of all weights = 1)
- $s_i$ = Normalized score (0-1) for method $i$

**Weights**:
- Gemini Semantic Analysis: 0.30 (30%)
- Entropy Analysis: 0.20 (20%)
- Perplexity Scoring: 0.20 (20%)
- Vocabulary Richness: 0.15 (15%)
- Sentence Complexity: 0.10 (10%)
- Pattern Detection: 0.05 (5%)

### Verdict Categories

```
Final AI Score (0-100)   → Verdict
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
0-10%                    → Very Unlikely to be AI-Generated
11-40%                   → Unlikely to be AI-Generated
41-60%                   → Unclear (Could be Either)
61-85%                   → Possibly AI-Generated
86-100%                  → Likely AI-Generated
```

### Human vs AI Probability

Given the AI likelihood score, calculate probabilities:

$$P(\text{AI} | \text{text}) = \frac{\text{AI Score}}{100}$$

$$P(\text{Human} | \text{text}) = 1 - P(\text{AI} | \text{text})$$

**Ratio Calculation**:
$$\text{Human:AI Ratio} = \frac{P(\text{Human})}{P(\text{AI})}$$

**Example**:
- If AI Score = 75%
- P(AI) = 0.75, P(Human) = 0.25
- Ratio = 0.25 / 0.75 = 1:3 (3x more likely to be AI)

---

## Implementation Details

### Core JavaScript Structure

```javascript
// Text Processor - Handles text analysis preparation
class TextProcessor {
  tokenizeWords(text) { /* ... */ }
  sentenceSplit(text) { /* ... */ }
  getNGrams(tokens, n) { /* ... */ }
  calculateFrequencies(tokens) { /* ... */ }
}

// Individual Detectors
class GeminiDetector {
  async detect(text) { /* Call Gemini API */ }
}

class EntropyDetector {
  detect(text) { /* Shannon entropy calculation */ }
}

class PerplexityDetector {
  detect(text) { /* Bigram-based perplexity */ }
}

class VocabularyDetector {
  detect(text) { /* TTR and diversity metrics */ }
}

class ComplexityDetector {
  detect(text) { /* Sentence structure analysis */ }
}

class PatternDetector {
  detect(text) { /* Statistical pattern detection */ }
}

// Score Aggregator - Combines all results
class ScoreAggregator {
  aggregate(scores) {
    return {
      aiLikelihood: 0-100,
      humanLikelihood: 0-100,
      ratio: "X:Y",
      verdict: "string",
      details: { /* method-by-method breakdown */ }
    }
  }
}

// Main Application Controller
class AITextDetector {
  async analyzeText(text) {
    // Run all detectors in parallel
    // Aggregate results
    // Return comprehensive report
  }
}
```

### API Integration with Gemini

```javascript
// Configuration
const GEMINI_API_KEY = "your-api-key";
const GEMINI_ENDPOINT = "https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent";

async function callGeminiAPI(text) {
  const payload = {
    "contents": [{
      "parts": [{
        "text": `Analyze this text for AI-generation characteristics...
[TEXT]`
      }]
    }]
  };
  
  const response = await fetch(
    `${GEMINI_ENDPOINT}?key=${GEMINI_API_KEY}`,
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    }
  );
  
  const data = await response.json();
  return parseGeminiResponse(data);
}
```

---

## User Interface Components

### Input Section
- Large textarea for text input
- Character counter
- Minimum character warning (100 chars)
- Maximum character limit (10,000 chars)
- "Clear" button
- "Analyze" button with loading state

### Results Section
- **Main Score Display**: Large circular progress indicator showing AI likelihood (0-100%)
- **Verdict Banner**: Color-coded verdict message
- **Human vs AI Ratio**: Display as "X:Y" ratio with interpretation
- **Method Breakdown**: Table or cards showing individual detector results
  - Each method shows: score, percentage, confidence level
  - Expandable details with methodology explanation

### Visual Elements
- Color scheme: 
  - Green (0-40% AI) = Human-likely
  - Yellow (40-60% AI) = Unclear
  - Red (60-100% AI) = AI-likely
- Progress bars for each method
- Icons indicating verdict severity
- Responsive design for mobile

### Statistics Panel
- Word count
- Sentence count
- Average sentence length
- Unique word count
- Type-Token Ratio
- Entropy value
- Readability metrics

---

## Error Handling & Edge Cases

### Input Validation
- Minimum text length: 100 characters
- Maximum text length: 10,000 characters
- Whitespace stripping
- Empty input detection

### API Error Handling
```javascript
// Rate limiting
if (response.status === 429) {
  // Show rate limit warning
  // Implement backoff strategy
}

// API errors
if (!response.ok) {
  // Show user-friendly error message
  // Fall back to local-only analysis (no Gemini)
}
```

### Graceful Degradation
- If Gemini API fails: Run all other detectors locally
- Adjust weights to exclude unavailable methods
- Inform user which methods are unavailable

---

## Performance Optimization

### Caching
- Cache API responses for identical texts
- Use localStorage for recent results
- Implement 5-minute cache expiration

### Lazy Loading
- Load detector modules on demand
- Defer heavy calculations until needed

### Parallel Processing
- Run all local detectors simultaneously
- Don't wait for Gemini if other methods complete

### Text Truncation
- Limit analysis to first 10,000 characters
- Show warning if text is truncated
- Analyze samples if very large

---

## Testing Strategy

### Unit Tests (Detector Methods)
- Test entropy calculation with known values
- Test TTR on standard samples
- Test pattern detection accuracy

### Integration Tests
- Test with 50+ AI-generated samples
- Test with 50+ human-written samples
- Calculate accuracy metrics

### Sample Texts
```
AI Sample: "The innovation of artificial intelligence has revolutionized 
numerous industries. Furthermore, the implementation of machine learning 
algorithms has proven beneficial. In conclusion, the future of AI is 
undoubtedly promising."

Human Sample: "I found the experience really interesting, though honestly 
some parts were confusing. I think they could've explained it better. 
Anyway, it worked out in the end."
```

### Success Metrics
- True Positive Rate (AI detected as AI): > 85%
- True Negative Rate (Human detected as Human): > 80%
- False Positive Rate: < 20%
- False Negative Rate: < 15%

---

## Deployment Considerations

### Environment Variables
```env
VITE_GEMINI_API_KEY=your-key-here
VITE_GEMINI_MODEL=gemini-pro
VITE_MAX_TEXT_LENGTH=10000
VITE_CACHE_DURATION=300000
```

### Hosting Options
- **GitHub Pages**: Static deployment, free
- **Vercel**: Serverless option, free tier
- **Netlify**: Static/serverless hybrid, free tier
- **Firebase Hosting**: Google-backed, free tier

### Security
- Never commit API keys to repository
- Use environment variables
- Implement rate limiting on client side
- No server-side logging of analyzed text

---

## Future Enhancements

1. **Multi-Model Support**
   - Add Claude API analysis
   - Add OpenAI GPT-4 analysis
   - Allow model comparison

2. **Language Support**
   - Extend to multiple languages
   - Language-specific patterns

3. **Advanced Features**
   - Batch text upload (CSV/TXT)
   - Detailed report generation (PDF export)
   - Plagiarism detection integration
   - Writing improvement suggestions

4. **Monitoring & Analytics**
   - Track detection accuracy over time
   - User feedback collection
   - Pattern learning from results

---

## References & Research

Key papers and resources:
- Shannon Entropy in NLP: https://en.wikipedia.org/wiki/Entropy_(information_theory)
- GLTR Method: http://gltr.io/
- Google Gemini API: https://ai.google.dev/
- Perplexity in Language Models: https://arxiv.org/abs/2303.11156
- AI Text Detection Research: https://github.com/HendrikStrobelt/detecting-fake-text

---

**Document Version**: 1.0  
**Last Updated**: November 2025  
**Status**: Technical Specification Complete
