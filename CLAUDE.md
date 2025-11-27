# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a POC (Proof of Concept) for an iFood GenAI refund/cancellation decision agent using RAG (Retrieval-Augmented Generation). The project demonstrates a customer service AI assistant that queries a knowledge base of refund/cancellation policies to provide consistent, grounded responses while avoiding hallucinations.

## Key Architecture Concepts

### RAG Implementation
The application implements a simple RAG pattern with three core components:

1. **Knowledge Base**: CSV file (`base_conhecimento_ifood_genai-exemplo.csv`) containing categories, questions, answers, and policy sources
2. **Search**: Keyword-based scoring in `search_knowledge()` - scores documents by counting query word matches in policy questions
3. **Confidence-based Response**: `calculate_confidence()` determines response reliability based on match scores, triggering fallback when confidence < 0.5

### Confidence Thresholds
- Score >= 3: 90% confidence (high)
- Score >= 2: 70% confidence (medium)
- Score >= 1: 50% confidence (low)
- Score < 1: 20% confidence (fallback triggered)

### Fallback Behavior
When confidence is below 50%, the system returns a standardized fallback message recommending manual validation rather than providing uncertain answers. This is the core safety mechanism preventing incorrect policy guidance.

## Development Commands

### Running the Application
```bash
streamlit run poc_agente_ifood.py
```

### Installing Dependencies
```bash
pip install -r requirements.txt
```

## File Structure

- `poc_agente_ifood.py` - Main Streamlit application with UI and RAG logic
- `base_conhecimento_ifood_genai-exemplo.csv` - Knowledge base with policy Q&A pairs
- `ifood-logo-png_seeklogo-463141.png` - iFood logo for branding
- `Reade_me.md` - Portuguese instructions for creating the POC
- `Desafio Ifood GenAI/` - Folder with test screenshots demonstrating high/medium confidence scenarios

## Knowledge Base Categories

The CSV knowledge base includes these policy categories:
- `reembolso` - Refund eligibility rules
- `cancelamento` - Cancellation policies
- `financeiro` - Financial/payment processing
- `excecoes` - Exception cases
- `suporte` - Support escalation guidelines
- `entrega` - Delivery-related policies
- `pedido` - Order status validation
- `fraude` - Fraud detection protocols

## Key Implementation Details

### Search Function (`search_knowledge`)
Currently uses simple keyword matching - counts overlapping words between user query and policy questions. Production versions should use semantic embeddings (e.g., sentence-transformers) with vector similarity search for better recall.

### Response Generation (`generate_response`)
- Displays top 2 matching policies when confidence >= 0.5
- Shows category badges, related questions, and source citations
- Adds warning banner for medium confidence (0.5-0.8)
- Returns structured fallback for low confidence

### Streamlit Caching
Uses `@st.cache_data` on `load_knowledge_base()` to avoid reloading CSV on every interaction.

## UI Design

The interface uses iFood's brand colors:
- Primary red: #EA1D2C
- Dark red: #C41E24
- Light gray background: #F6F6F6

Custom CSS creates branded cards, buttons, and confidence badges. Logo displays in header if PNG file is present.

## Testing Scenarios

Test the application with these policy edge cases:
1. "O cliente quer reembolso, mas o pedido já saiu para entrega" - Tests exception handling for post-dispatch cancellations
2. "O restaurante cancelou por falta de ingrediente" - Should trigger automatic refund policy
3. "O cliente foi cobrado após o cancelamento" - Tests financial validation flow

Screenshots of these test cases are stored in `Desafio Ifood GenAI/` folder.

## Production Considerations

This is an educational POC. For production deployment:
- Replace keyword search with semantic embeddings (e.g., OpenAI embeddings, sentence-transformers)
- Integrate with actual policy database/API
- Add structured logging for confidence scores and retrieved policies
- Implement A/B testing for confidence thresholds
- Add authentication and session management
- Consider integrating with actual order/refund APIs for real-time status validation
