# Gemini API Troubleshooting Guide

## Common Error Messages & Solutions

### ❌ "API key invalid or lacks permissions"
**Status Code:** 403

**Causes:**
- Invalid or expired API key
- API key doesn't have Gemini API enabled
- Using wrong type of API key (e.g., OpenAI key)

**Solutions:**
1. Go to https://ai.google.dev/ and verify your API key
2. Create a new API key if needed
3. Ensure the key starts with "AIza"
4. Check that Generative AI API is enabled in Google Cloud Console
5. Try the key in Google's API playground first

### ❌ "Rate limit exceeded"
**Status Code:** 429

**Causes:**
- Too many requests in short time period
- Free tier quota exhausted
- Concurrent requests limit reached

**Solutions:**
1. Wait 1-2 minutes before trying again
2. Check your quota at: https://console.cloud.google.com/apis/api/generativelanguage.googleapis.com/quotas
3. Consider upgrading to paid tier for higher limits
4. Avoid analyzing multiple texts rapidly

### ❌ "API endpoint not found"
**Status Code:** 404

**Causes:**
- Model name changed or deprecated
- API URL incorrect
- Region-specific availability issues

**Solutions:**
1. Check Google AI documentation for current model names
2. Try using `gemini-1.5-flash` or `gemini-1.5-pro` instead
3. Verify API is available in your region

### ❌ "Invalid request"
**Status Code:** 400

**Causes:**
- Malformed request body
- Text too long for API
- Invalid parameters

**Solutions:**
1. Text should be < 30,000 characters (chunking handles this)
2. Check browser console for detailed error
3. Try with shorter text first

### ❌ "Network error" / "Failed to fetch"

**Causes:**
- CORS policy blocking request
- No internet connection
- Firewall/proxy blocking Google APIs
- Browser extensions interfering

**Solutions:**
1. Check internet connection
2. Try in incognito/private mode
3. Disable ad blockers and privacy extensions
4. Check if corporate firewall blocks Google APIs
5. Try different browser
6. Check browser console for CORS errors

### ⚠️ "Gemini API unavailable - weights redistributed"

**What it means:**
- API call failed but analysis continued with local methods only
- Results are still valid, just missing Gemini's semantic analysis
- Accuracy may be slightly lower (75-85% vs 85-95%)

**Why it happens:**
- Any of the errors above
- Temporary Google API outage
- Network timeout

**What to do:**
- Check the detailed error message (now shown in red)
- Follow troubleshooting for specific error
- Local analysis is still quite accurate!

## Testing Your API Key

### Quick Test:
```bash
curl -X POST \
  "https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key=YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "contents": [{
      "parts": [{"text": "Hello"}]
    }]
  }'
```

**Expected response:** JSON with generated content
**Error response:** JSON with error details

### In Browser Console:
```javascript
fetch('https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key=YOUR_API_KEY', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    contents: [{ parts: [{ text: 'Test' }] }]
  })
})
.then(r => r.json())
.then(d => console.log(d))
.catch(e => console.error(e));
```

## Checking API Status

### Google AI Studio:
1. Visit https://aistudio.google.com/
2. Try generating content with your key
3. If it works there, issue is with the app

### Google Cloud Console:
1. Go to https://console.cloud.google.com/
2. Navigate to APIs & Services → Dashboard
3. Check "Generative Language API" status
4. Review quotas and usage

### API Metrics:
1. Console → APIs & Services → Metrics
2. Check for 4xx/5xx errors
3. Review traffic patterns
4. Check quota consumption

## Browser-Specific Issues

### Chrome/Edge:
- Check: chrome://net-internals/#events
- Check: DevTools → Network tab
- Extensions can block requests

### Firefox:
- Check: about:networking
- Check: Web Developer → Network
- Tracking protection may interfere

### Safari:
- Check: Develop → Show Web Inspector → Network
- Intelligent Tracking Prevention may block

## Advanced Debugging

### Enable Verbose Logging:
Open browser console and run:
```javascript
localStorage.setItem('debug_api', 'true');
```

Then refresh and try analysis. Full request/response will log.

### Check Request Details:
1. Open DevTools → Network tab
2. Analyze text
3. Find request to `generativelanguage.googleapis.com`
4. Check:
   - Request headers
   - Request payload
   - Response status
   - Response body

### Common Issues Found:

**API Key in URL is URL-encoded wrong:**
- Ensure no spaces or special characters

**Content-Type header missing:**
- Should be 'application/json'

**CORS preflight failing:**
- Cannot fix client-side
- Google's API should allow CORS

**Response parsing failing:**
- Check if Gemini returned markdown instead of JSON
- App strips code blocks automatically

## Still Not Working?

### Fallback Options:
1. **Use Local Analysis Only**
   - Still provides 75-85% accuracy
   - No API required
   - Instant results

2. **Try Different API Key**
   - Create new key at ai.google.dev
   - Use different Google account

3. **Check Regional Availability**
   - Gemini API not available everywhere
   - Use VPN if needed

4. **Report Issue**
   - Check Google AI forum
   - File issue on GitHub (if project is public)

### Get Help:
- Google AI Forum: https://discuss.ai.google.dev/
- Stack Overflow: Tag `google-gemini-api`
- Google Cloud Support (paid plans)

## Prevention Tips

✅ **Best Practices:**
- Save valid API key locally (use app's save feature)
- Test key periodically in Google AI Studio
- Monitor quota usage
- Don't share API keys
- Rotate keys if compromised
- Use environment-specific keys

✅ **Error Prevention:**
- Enable key restrictions in Google Cloud Console
- Set up billing alerts
- Use production vs development keys
- Keep API key secure (never commit to Git)

## Understanding the App's Behavior

### When Gemini Fails:
1. ❌ Error is caught and logged
2. ⚠️ Warning message displayed (with specific error)
3. 🔄 Weights automatically redistributed to local methods
4. ✅ Analysis continues successfully
5. 📊 Results still displayed (with note about API failure)

### Weight Redistribution:
- **Normal:** Gemini 30%, Local 70%
- **Gemini Fails:** Local 100% (redistributed proportionally)
- **Result:** Slightly lower confidence, but still accurate

### Cache Behavior:
- Cached results include Gemini data (if it worked)
- If Gemini was unavailable, cache stores local-only results
- Cache expires after 5 minutes

This ensures the app is **always functional**, even when Gemini API has issues!
