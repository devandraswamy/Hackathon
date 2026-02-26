"""
Mun-Echarikkai - Rural Risk Intelligence System
Streamlit frontend application (UI only, no business logic).
"""
import streamlit as st
from typing import Dict, Any

# Import all module functions
from modules.ingestion import normalize_input
from modules.entity_extractor import extract_entities
from modules.question_engine import identify_missing_fields, generate_adaptive_questions
from modules.weather_service import get_weather_summary
from modules.market_service import get_market_context
from modules.risk_categorizer import categorize_risks
from modules.risk_scorer import adjust_risk_score
from modules.prompt_builder import build_prompt
from modules.llm_service import call_llm
from modules.formatter import parse_llm_response
from modules.language_service import detect_language, get_language_name
from modules.translations import get_text


def main():
    """Main application entry point."""
    st.set_page_config(
        page_title="Mun-Echarikkai",
        page_icon="🌾",
        layout="wide",
        initial_sidebar_state="collapsed"
    )
    
    # Custom CSS for better styling
    st.markdown("""
        <style>
        .main-header {
            text-align: center;
            padding: 2rem 0;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border-radius: 10px;
            margin-bottom: 2rem;
        }
        .stButton>button {
            width: 100%;
            border-radius: 8px;
            height: 3rem;
            font-weight: 600;
        }
        .risk-card {
            padding: 1.5rem;
            border-radius: 10px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            margin: 1rem 0;
        }
        .metric-card {
            background: rgba(255, 255, 255, 0.05);
            padding: 1rem;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.3);
            text-align: center;
            border: 1px solid rgba(255, 255, 255, 0.1);
        }
        .info-box {
            background: rgba(59, 130, 246, 0.1);
            border-left: 4px solid #3b82f6;
            padding: 1rem;
            border-radius: 4px;
            margin: 1rem 0;
            color: inherit;
        }
        .success-box {
            background: rgba(34, 197, 94, 0.1);
            border-left: 4px solid #22c55e;
            padding: 1rem;
            border-radius: 4px;
            margin: 1rem 0;
            color: inherit;
        }
        .warning-box {
            background: rgba(245, 158, 11, 0.1);
            border-left: 4px solid #f59e0b;
            padding: 1rem;
            border-radius: 4px;
            margin: 1rem 0;
            color: inherit;
        }
        .error-box {
            background: rgba(239, 68, 68, 0.1);
            border-left: 4px solid #ef4444;
            padding: 1rem;
            border-radius: 4px;
            margin: 1rem 0;
            color: inherit;
        }
        </style>
    """, unsafe_allow_html=True)
    
    # Initialize session state first
    if "stage" not in st.session_state:
        st.session_state.stage = "input"
    if "data" not in st.session_state:
        st.session_state.data = {}
    if "language" not in st.session_state:
        st.session_state.language = "en"
    
    # Language selection in sidebar (must come before using language)
    with st.sidebar:
        st.markdown(f"### ⚙️ {get_text('settings', st.session_state.language)}")
        
        # Language options with native names
        language_options = {
            "en": "English",
            "ta": "தமிழ் (Tamil)",
            "hi": "हिन्दी (Hindi)"
        }
        
        language = st.selectbox(
            f"🌐 {get_text('language', st.session_state.language)}",
            options=list(language_options.keys()),
            format_func=lambda x: language_options[x],
            key="language_selector",
            index=list(language_options.keys()).index(st.session_state.language)
        )
        
        st.markdown("---")
        st.markdown(f"### 📖 {get_text('about', language)}")
        st.info(get_text('about_text', language))
        
        if st.button(f"🔄 {get_text('reset_app', language)}", key="reset_button", help=get_text('reset_tooltip', language)):
            # Store current language before clearing
            current_language = st.session_state.language
            # Clear all session state
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            # Restore language
            st.session_state.language = current_language
            st.session_state.stage = "input"
            st.session_state.data = {}
            st.rerun()
    
    # Update language in session state when changed
    if st.session_state.language != language:
        st.session_state.language = language
        # Update language in data if it exists
        if st.session_state.data:
            st.session_state.data["language"] = language
        # Force rerun to update UI
        st.rerun()
    
    # Use language from session state
    current_lang = st.session_state.language
    
    # Header
    st.markdown(f"""
        <div class="main-header">
            <h1>🌾 {get_text('app_title', current_lang)}</h1>
            <p style="font-size: 1.2rem; margin: 0;">{get_text('app_subtitle', current_lang)}</p>
        </div>
    """, unsafe_allow_html=True)
    
    # Progress indicator
    progress_map = {"input": 0.33, "questions": 0.66, "results": 1.0}
    st.progress(progress_map.get(st.session_state.stage, 0))
    
    # Stage 1: Input
    if st.session_state.stage == "input":
        render_input_stage(current_lang)
    
    # Stage 2: Questions
    elif st.session_state.stage == "questions":
        render_questions_stage(current_lang)
    
    # Stage 3: Results
    elif st.session_state.stage == "results":
        render_results_stage(current_lang)


def render_input_stage(language: str):
    """Render input stage UI."""

    # Step indicator
    st.markdown(f"### 📝 {get_text('step1_title', language)}")

    # Info box with better visibility
    st.info(f"💡 **{get_text('tip_label', language)}** {get_text('tip_text', language)}")

    # Example queries
    with st.expander(f"📋 {get_text('view_examples', language)}"):
        st.markdown("""
        **Example 1:** I want to plant rice in 2 acres near Salem with irrigation. I have taken a loan for seeds.

        **Example 2:** Planning to grow cotton in 5 acres near Coimbatore. No irrigation, rainfed only. Worried about pest attacks.

        **Example 3:** Want to cultivate tomatoes in 1 acre with drip irrigation. Market prices are low. Need guidance.
        """)

    query = st.text_area(
        f"🌾 {get_text('input_label', language)}",
        height=150,
        placeholder=get_text('input_placeholder', language),
        key="query_input",
        help=get_text('input_help', language)
    )

    col1, col2, col3 = st.columns([2, 1, 1])

    with col1:
        if st.button(f"🔍 {get_text('analyze_button', language)}", type="primary", use_container_width=True, help=get_text('analyze_tooltip', language)):
            if not query or not query.strip():
                st.warning(f"⚠️ {get_text('enter_plan_warning', language)}")
                return

            with st.spinner(f"🔄 {get_text('processing', language)}"):
                try:
                    # Pipeline Step 1: Normalize
                    normalized = normalize_input("query", query)

                    # Pipeline Step 2: Extract entities
                    entities = extract_entities(normalized)

                    # Pipeline Step 3: Identify missing fields
                    missing = identify_missing_fields(entities)

                    # Store data
                    st.session_state.data = {
                        "original_query": query,
                        "normalized_query": normalized,
                        "entities": entities,
                        "missing_fields": missing,
                        "language": language
                    }

                    # Show success message
                    st.success(f"✅ {get_text('success_processed', language)}")

                    # Move to questions stage if there are missing fields
                    if missing:
                        st.session_state.stage = "questions"
                    else:
                        st.session_state.stage = "results"

                    st.rerun()

                except Exception as e:
                    st.error(f"❌ {get_text('error_processing', language)} {str(e)}")
                    with st.expander(f"🔍 {get_text('error_details', language)}"):
                        st.exception(e)

    with col2:
        if st.button(f"🔄 {get_text('clear_button', language)}", use_container_width=True, help=get_text('clear_tooltip', language)):
            st.session_state.clear()
            st.rerun()

    with col3:
        if st.button(f"ℹ️ {get_text('help_button', language)}", use_container_width=True, help=get_text('help_tooltip', language)):
            st.info(get_text('help_text', language))




def render_questions_stage(language: str = "en"):
    """Render questions stage UI."""
    
    # Step indicator
    st.markdown(f"### 📋 {get_text('step2_title', language)}")
    
    st.info(f"ℹ️ **{get_text('note_label', language)}** {get_text('note_text', language)}")
    
    data = st.session_state.data
    missing = data.get("missing_fields", [])
    
    # Generate questions
    questions = generate_adaptive_questions(missing)
    
    # Show progress
    st.markdown(f"**Questions to answer:** {len(questions)}")
    
    # Collect responses in a form
    with st.form("questions_form"):
        responses = {}
        for i, question in enumerate(questions):
            st.markdown(f"**Question {i+1} of {len(questions)}**")
            responses[question] = st.text_input(
                question,
                key=f"question_{i}",
                help="Provide as much detail as possible"
            )
            if i < len(questions) - 1:
                st.markdown("---")
        
        col1, col2 = st.columns(2)
        
        with col1:
            skip_button = st.form_submit_button(f"⏭️ {get_text('skip_questions', language)}", use_container_width=True, help=get_text('skip_tooltip', language))
        
        with col2:
            submit_button = st.form_submit_button(f"✅ {get_text('submit_answers', language)}", type="primary", use_container_width=True, help=get_text('submit_tooltip', language))
    
    if skip_button:
        st.session_state.data["responses"] = {}
        st.session_state.stage = "results"
        st.rerun()
    
    if submit_button:
        # Count answered questions
        answered = sum(1 for v in responses.values() if v and v.strip())
        
        if answered > 0:
            st.success(f"✅ {answered} out of {len(questions)} questions answered!")
        
        st.session_state.data["responses"] = responses
        st.session_state.stage = "results"
        st.rerun()


def render_results_stage(language: str = "en"):
    """Render results stage UI."""
    data = st.session_state.data
    
    with st.spinner(f"🤖 {get_text('generating_assessment', language)}"):
        try:
            # Pipeline Step 4: Enrich with external data
            entities = data.get("entities", {})
            
            # Get weather data
            weather = {}
            location = entities.get("location")
            if location:
                # For demo, use mock coordinates (Salem, India: 11.6643, 78.1460)
                weather = get_weather_summary(11.6643, 78.1460)
            
            # Get market data
            market = {}
            crop = entities.get("crop")
            if crop:
                market = get_market_context(crop)
            
            # Pipeline Step 5: Categorize risks
            context_dict = {
                "entities": entities,
                "weather_data": weather,
                "market_data": market,
                "user_responses": data.get("responses", {})
            }
            categories = categorize_risks(context_dict)
            
            # Pipeline Step 6: Build prompt
            prompt = build_prompt(
                entities,
                weather,
                market,
                categories,
                data.get("original_query", "")
            )
            
            # Pipeline Step 7: Call LLM
            llm_response = call_llm(prompt)
            
            # Pipeline Step 8: Parse response
            parsed = parse_llm_response(llm_response)
            
            # Pipeline Step 9: Adjust risk score
            base_score = parsed.get("risk_score") or 5
            adjusted_score = adjust_risk_score(base_score, entities, weather)
            
            # Display results
            display_results(entities, weather, market, categories, parsed, adjusted_score)
            
        except Exception as e:
            st.error(f"❌ Error generating assessment: {str(e)}")
            st.exception(e)
    
    # Action buttons
    col1, col2 = st.columns(2)
    with col1:
        if st.button(f"🔙 {get_text('back_to_input', language)}", use_container_width=True, help=get_text('back_tooltip', language)):
            st.session_state.stage = "input"
            st.rerun()
    with col2:
        if st.button(f"🆕 {get_text('new_assessment', language)}", type="primary", use_container_width=True, help=get_text('new_tooltip', language)):
            st.session_state.clear()
            st.rerun()


def display_results(
    entities: Dict[str, Any],
    weather: Dict[str, Any],
    market: Dict[str, Any],
    categories: list,
    parsed: Dict[str, Any],
    risk_score: int
):
    """Display structured risk assessment results."""
    
    st.success("✅ **Risk Assessment Complete!** Your comprehensive agricultural risk analysis is ready.")
    
    # Risk Score Card with visual styling
    st.markdown("### 📊 Risk Overview")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        risk_color = get_risk_color(risk_score)
        st.markdown(f"""
            <div class="metric-card" style="border-left: 4px solid {risk_color};">
                <h4 style="margin: 0; color: #aaa;">Overall Risk</h4>
                <h1 style="margin: 0.5rem 0; color: {risk_color};">{risk_score}/10</h1>
                <p style="margin: 0; color: #ccc;">{get_risk_delta(risk_score)}</p>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        confidence = parsed.get("confidence_level", "medium")
        conf_color = {"high": "#22c55e", "medium": "#f59e0b", "low": "#ef4444"}.get(confidence, "#6b7280")
        st.markdown(f"""
            <div class="metric-card" style="border-left: 4px solid {conf_color};">
                <h4 style="margin: 0; color: #aaa;">Confidence</h4>
                <h2 style="margin: 0.5rem 0; color: {conf_color};">{confidence.upper()}</h2>
                <p style="margin: 0; color: #ccc;">Analysis Quality</p>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
            <div class="metric-card" style="border-left: 4px solid #3b82f6;">
                <h4 style="margin: 0; color: #aaa;">Risk Types</h4>
                <h1 style="margin: 0.5rem 0; color: #3b82f6;">{len(categories)}</h1>
                <p style="margin: 0; color: #ccc;">Identified</p>
            </div>
        """, unsafe_allow_html=True)
    
    with col4:
        mitigation_count = len(parsed.get("mitigation", []))
        st.markdown(f"""
            <div class="metric-card" style="border-left: 4px solid #8b5cf6;">
                <h4 style="margin: 0; color: #aaa;">Actions</h4>
                <h1 style="margin: 0.5rem 0; color: #8b5cf6;">{mitigation_count}</h1>
                <p style="margin: 0; color: #ccc;">Recommendations</p>
            </div>
        """, unsafe_allow_html=True)
    
    # Extracted Information in tabs
    st.markdown("---")
    st.markdown("### � Detailed Information")
    
    tab1, tab2, tab3 = st.tabs(["🌾 Context", "🌦️ Weather", "📈 Market"])
    
    with tab1:
        if entities:
            cols = st.columns(2)
            items = list(entities.items())
            for i, (key, value) in enumerate(items):
                if value and value != "unknown":
                    with cols[i % 2]:
                        st.markdown(f"""
                            <div style="background: rgba(255, 255, 255, 0.05); padding: 1rem; border-radius: 8px; margin: 0.5rem 0; border: 1px solid rgba(255, 255, 255, 0.1);">
                                <strong style="color: #94a3b8;">{key.replace('_', ' ').title()}</strong><br>
                                <span style="color: #e2e8f0; font-size: 1.1rem;">{value}</span>
                            </div>
                        """, unsafe_allow_html=True)
        else:
            st.info("No context information extracted")
    
    with tab2:
        if weather and not weather.get("error"):
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                temp = weather.get('temperature', 'N/A')
                st.metric("🌡️ Temperature", f"{temp}°C")
            
            with col2:
                humidity = weather.get('humidity', 'N/A')
                st.metric("💧 Humidity", f"{humidity}%")
            
            with col3:
                wind = weather.get('wind_speed', 'N/A')
                st.metric("💨 Wind Speed", f"{wind} km/h")
            
            with col4:
                precip = weather.get('precipitation', 0)
                st.metric("🌧️ Precipitation", f"{precip} mm")
            
            st.markdown(f"**Conditions:** {weather.get('conditions', 'N/A').title()}")
        else:
            st.warning(f"⚠️ {weather.get('error', 'Weather data unavailable')}")
    
    with tab3:
        if market and market.get("available"):
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("**Market Indicators**")
                st.metric("📊 Demand", market.get('demand', 'N/A').title())
                st.metric("💰 Price Range", market.get('price_range', 'N/A'))
                st.metric("📅 Season", market.get('season', 'N/A'))
            
            with col2:
                st.markdown("**Crop Requirements**")
                st.metric("💧 Water Need", market.get('water_requirement', 'N/A').title())
                st.metric("🌡️ Optimal Temp", market.get('temperature_range', 'N/A'))
            
            # Pests and diseases
            if market.get('common_pests'):
                st.markdown("**🐛 Common Pests:**")
                st.write(", ".join(market['common_pests']))
            
            if market.get('common_diseases'):
                st.markdown("**🦠 Common Diseases:**")
                st.write(", ".join(market['common_diseases']))
        else:
            st.warning(f"⚠️ {market.get('error', 'Market data unavailable')}")
    
    # Risk Categories with visual badges
    st.markdown("---")
    st.markdown("### ⚠️ Identified Risk Categories")
    if categories:
        risk_icons = {
            "weather_risk": "🌦️",
            "resource_risk": "💧",
            "market_risk": "📉",
            "financial_risk": "💰",
            "operational_risk": "⚙️",
            "general_risk": "⚠️"
        }
        
        cols = st.columns(min(len(categories), 4))
        for i, category in enumerate(categories):
            with cols[i % 4]:
                icon = risk_icons.get(category, "🔸")
                st.markdown(f"""
                    <div style="background: rgba(255, 255, 255, 0.05); padding: 1rem; border-radius: 8px; text-align: center; border: 2px solid rgba(255, 255, 255, 0.1);">
                        <div style="font-size: 2rem;">{icon}</div>
                        <div style="font-weight: 600; margin-top: 0.5rem; color: #fff;">{category.replace('_', ' ').title()}</div>
                    </div>
                """, unsafe_allow_html=True)
    else:
        st.info("✅ No specific risks identified")
    
    # High Risks with enhanced styling
    st.markdown("---")
    st.markdown("### � High Priority Risks")
    high_risks = parsed.get("high_risks", [])
    if high_risks:
        for i, risk in enumerate(high_risks, 1):
            st.markdown(f"""
                <div class="error-box">
                    <strong>Risk {i}:</strong> {risk}
                </div>
            """, unsafe_allow_html=True)
    else:
        st.success("✅ No high-priority risks identified")
    
    # Medium Risks
    st.markdown("### 🟡 Medium Priority Risks")
    medium_risks = parsed.get("medium_risks", [])
    if medium_risks:
        for i, risk in enumerate(medium_risks, 1):
            st.markdown(f"""
                <div class="warning-box">
                    <strong>Risk {i}:</strong> {risk}
                </div>
            """, unsafe_allow_html=True)
    else:
        st.success("✅ No medium-priority risks identified")
    
    # Mitigation Strategies with action cards
    st.markdown("---")
    st.markdown("### 💡 Recommended Actions")
    mitigation = parsed.get("mitigation", [])
    if mitigation:
        for i, action in enumerate(mitigation, 1):
            st.markdown(f"""
                <div class="success-box">
                    <strong>Action {i}:</strong> {action}
                </div>
            """, unsafe_allow_html=True)
    else:
        st.info("No specific recommendations available")
    
    # Assumptions
    assumptions = parsed.get("assumptions", [])
    if assumptions:
        st.markdown("---")
        st.markdown("### 📝 Assumptions Made")
        with st.expander("View assumptions"):
            for i, assumption in enumerate(assumptions, 1):
                st.write(f"{i}. {assumption}")
    
    # Raw Response
    with st.expander("🔍 View Full Assessment"):
        st.text(parsed.get("raw_response", "No response available"))


def get_risk_delta(score: int) -> str:
    """Get risk level indicator for metric."""
    if score <= 3:
        return "Low Risk"
    elif score <= 6:
        return "Moderate Risk"
    elif score <= 8:
        return "High Risk"
    else:
        return "Critical Risk"


if __name__ == "__main__":
    main()


def get_risk_color(score: int) -> str:
    """Get color code for risk score."""
    if score <= 3:
        return "#22c55e"  # Green
    elif score <= 6:
        return "#f59e0b"  # Orange
    elif score <= 8:
        return "#ef4444"  # Red
    else:
        return "#dc2626"  # Dark Red
