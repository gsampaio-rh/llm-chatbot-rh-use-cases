# 🧬 Personalization Tab Tutorial

## Overview

The Personalization Tab provides tools for understanding and customizing chatbot responses based on user profiles and conversation history. It uses tone detection through embeddings and cosine similarity to infer user preferences and automatically adjust response style.

## Key Features

- **User Profile Inspection**: View complete user profile data
- **Conversation History**: Review recent messages and context
- **Tone Detection**: Automatic inference of communication style preferences
- **Embedding Generation**: Create vector representations of user characteristics
- **Tone Override**: Manual control over response tone
- **System Prompt Preview**: See how tone affects system prompts

## Understanding Personalization

### What is Tone Detection?

Tone detection analyzes:
- User profile information (name, preferences, company)
- Recent conversation history
- Communication patterns and style

It then infers the user's preferred communication tone and adjusts chatbot responses accordingly.

### Available Tones

The system recognizes these tone styles:

1. **Friendly**: Warm, approachable, polite
2. **Empathetic**: Acknowledges feelings, provides emotional support
3. **Formal**: Professional, structured, clear language
4. **Concise**: Short, direct, minimal detail
5. **Cheerful**: Positive, enthusiastic, may include emojis
6. **Direct**: Straightforward, skips pleasantries
7. **Neutral**: Clear and neutral tone

## Getting Started

### 1. Accessing the Personalization Tab

1. Launch the application: `streamlit run app.py`
2. Navigate to the **"🧬 Personalization"** tab (fifth tab)
3. **Important**: You must be logged in to use this tab
   - Guest users won't have profile or memory data
   - Log in through the sidebar first

### 2. Viewing Your Profile

**User Profile Section**
- Displays complete profile JSON
- Includes: name, email, company, preferences
- Shows current tone preference setting

**Understanding Profile Data:**
- Profile is loaded from `user_data/<username>.json`
- Preferences include tone and memory settings
- Profile influences tone detection

### 3. Reviewing Conversation History

**Recent Conversation Section**
- Shows last 6 messages from your latest session
- Displays both user and assistant messages
- Provides context for tone inference

**If No History:**
- Message: "No conversation history available"
- Generate some conversation in Chat Tab first
- History is required for accurate tone detection

## Tone Detection Process

### Step 1: Embedding Input

**Text for Embedding Generation**
- Combines user profile and conversation history
- Creates a comprehensive text representation
- This text is used to generate embeddings

**What's Included:**
- User profile information
- Recent conversation messages
- Context and preferences

### Step 2: Generate Embedding

1. Click **"🔁 Recompute Embedding"** button
2. System generates vector embedding from combined text
3. Embedding is stored in session state
4. If generation fails, error message appears

**When to Recompute:**
- After updating profile
- After new conversations
- When tone seems incorrect
- To refresh detection

### Step 3: Tone Inference

**Automatic Detection:**
- Compares user embedding to tone centroids
- Calculates cosine similarity scores
- Selects tone with highest similarity (threshold: 0.55)

**Visualization:**
- Bar chart showing similarity to each tone
- Dominant tone highlighted
- Scores help understand confidence

**Inferred Tone Display:**
- Success message shows detected tone
- Example: "**Inferred Tone:** `friendly`"
- This tone will be used in system prompts

## Understanding Tone Scores

### Cosine Similarity

**How It Works:**
- Measures angle between user embedding and tone vectors
- Range: -1 to 1 (higher = more similar)
- Threshold: 0.55 for tone selection

**Interpreting Scores:**
- **> 0.7**: Strong match to tone
- **0.55 - 0.7**: Moderate match
- **< 0.55**: Weak match (may default to neutral)

### Bar Chart Visualization

**What It Shows:**
- Similarity score for each tone
- Visual comparison of all tones
- Helps understand why a tone was selected

**Reading the Chart:**
- Taller bars = higher similarity
- Dominant tone has highest bar
- Multiple high bars = ambiguous detection

## Manual Tone Override

### Override Options

**Dropdown Menu:**
- **"auto"**: Use detected tone (default)
- **"friendly"**: Force friendly tone
- **"empathetic"**: Force empathetic tone
- **"formal"**: Force formal tone
- **"concise"**: Force concise tone
- **"cheerful"**: Force cheerful tone
- **"direct"**: Force direct tone
- **"neutral"**: Force neutral tone

### When to Override

**Use Cases:**
- Tone detection seems incorrect
- Want to test different tones
- Specific use case requires certain tone
- User explicitly requests tone change

**Effect:**
- Override replaces automatic detection
- System prompt uses selected tone
- Applies to all subsequent conversations

## System Prompt Preview

### Tone Guidance

Each tone has specific guidance that gets injected into system prompts:

**Friendly:**
- "Use a warm, friendly, human tone. Be polite and approachable."

**Empathetic:**
- "Acknowledge customer feelings. Respond with care and emotional support."

**Formal:**
- "Be professional and use clear, structured language. Avoid emojis or slang."

**Concise:**
- "Give short and direct answers. Avoid unnecessary detail."

**Cheerful:**
- "Use positive, enthusiastic tone. Add emojis if suitable."

**Direct:**
- "Skip pleasantries. Go straight to the point in a neutral tone."

**Neutral:**
- "Use a clear and neutral tone."

### Preview Section

**System Prompt Preview:**
- Shows the exact tone guidance that will be used
- Updates when tone changes
- Helps understand what will be injected

**How It's Used:**
- This guidance is added to system prompts in Chat Tab
- Influences model behavior and response style
- Works with other prompt components

## Developer Debug Section

### Raw Similarity Scores

**DataFrame Display:**
- Shows exact cosine similarity scores
- All tones with their scores
- Helps debug detection issues

**Use Cases:**
- Understanding why a tone was selected
- Identifying ambiguous cases
- Debugging detection problems

### User Embedding Vector

**Truncated Display:**
- Shows first 20 dimensions of embedding
- Rounded to 4 decimal places
- Full vector is much longer (typically 384 or 768 dimensions)

**Technical Details:**
- Embeddings are high-dimensional vectors
- Captures semantic meaning of user profile/history
- Used for similarity calculations

## Best Practices

### For Accurate Tone Detection

**Provide Rich Profile Data:**
- Complete user profile information
- Realistic preferences
- Meaningful conversation history

**Generate Sufficient Conversation:**
- At least a few message exchanges
- Varied conversation topics
- Natural communication patterns

**Regular Updates:**
- Recompute embeddings after profile changes
- Update after significant conversations
- Refresh when tone seems off

### For Testing

**Test Different Tones:**
- Use override to test each tone
- Compare responses in Chat Tab
- Understand tone differences

**Validate Detection:**
- Check if detected tone matches expectations
- Review similarity scores
- Adjust profile/history if needed

### For Production

**Monitor Detection:**
- Regularly check tone detection accuracy
- Gather user feedback
- Adjust thresholds if needed

**Handle Edge Cases:**
- Provide fallback to neutral tone
- Allow manual override
- Document tone selection logic

## Troubleshooting

**"No conversation history available"**
- Solution: Generate conversation in Chat Tab first
- Ensure you're logged in
- Check that memory is enabled

**"Failed to generate embedding"**
- Check: Is embedding service available?
- Verify: Profile and history data exist
- Solution: Try recomputing embedding

**Tone Detection Seems Incorrect**
- Review similarity scores in debug section
- Check profile and conversation data
- Try manual override to test
- Consider adjusting threshold

**Low Similarity Scores**
- Profile/history may not match any tone well
- Solution: Add more conversation context
- Or use manual override

**Embedding Not Updating**
- Click "Recompute Embedding" button
- Check for error messages
- Verify data has changed

## Integration with Chat Tab

### How Personalization Works

**In Chat Tab:**
1. User profile and memory are loaded
2. Tone is detected (or overridden)
3. Tone guidance is added to system prompt
4. Model generates personalized response

**Tone Influence:**
- Affects response style and wording
- Doesn't change factual content
- Makes responses more appropriate for user

### Testing Personalization

**Workflow:**
1. Set up profile in Personalization Tab
2. Generate conversation in Chat Tab
3. Return to Personalization Tab
4. Recompute embedding and check tone
5. Go back to Chat Tab and observe responses

## Advanced Usage

### Custom Tone Vectors

Tone vectors are computed from example texts:
- Located in `core/tone_vectors.py`
- Can be modified for custom tones
- Requires recomputing vectors

### Embedding Model

Current implementation uses:
- Embedding generation in `core/embedding.py`
- Can be swapped for different models
- Affects detection accuracy

### Threshold Tuning

Tone selection threshold (0.55) can be adjusted:
- Lower threshold = more permissive
- Higher threshold = stricter matching
- Modify in `core/embedding.py`

## Related Tutorials

- [Chat Tab](./tutorial-chat-tab.md) - See personalization in action
- [Compare Models Tab](./tutorial-comparison-tab.md) - Compare tone effects
- [Evaluation Tab](./tutorial-evaluation-tab.md) - Evaluate tone appropriateness

## Additional Resources

- Embedding models documentation
- Cosine similarity explanation
- Tone and style in conversational AI
- User profiling best practices
