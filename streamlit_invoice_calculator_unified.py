import streamlit as st
import pandas as pd
from datetime import datetime

def main():
    st.set_page_config(
        page_title="Unified Invoice Calculator",
        page_icon="🧮",
        layout="wide",
        initial_sidebar_state="auto"
    )
    
    # Initialize session state
    initialize_session_state()
    
    # Header with mode selector
    col_title, col_mode = st.columns([3, 1])
    
    with col_title:
        st.title("🧮 Project Invoice Calculator")
        st.markdown("*Quick setup → Manual control → Professional quotes*")
    
    with col_mode:
        mode = st.selectbox(
            "Mode",
            ["🚀 Quick Setup", "🔧 Manual Control", "📊 Review & Export"],
            index=st.session_state.current_mode,
            key="mode_selector"
        )
        
        # Update current mode
        mode_map = {
            "🚀 Quick Setup": 0,
            "🔧 Manual Control": 1, 
            "📊 Review & Export": 2
        }
        st.session_state.current_mode = mode_map[mode]
    
    # Progress indicator
    progress_cols = st.columns(3)
    for i, (step, label) in enumerate([("🚀", "Quick Setup"), ("🔧", "Manual Control"), ("📊", "Review & Export")]):
        with progress_cols[i]:
            if i == st.session_state.current_mode:
                st.markdown(f"**{step} {label}**")
            elif i < st.session_state.current_mode:
                st.markdown(f"✅ {label}")
            else:
                st.markdown(f"⭕ {label}")
    
    st.markdown("---")
    
    # Route to appropriate interface
    if st.session_state.current_mode == 0:
        show_quick_setup()
    elif st.session_state.current_mode == 1:
        show_manual_control()
    else:
        show_review_export()

def initialize_session_state():
    """Initialize all session state variables"""
    defaults = {
        'current_mode': 0,
        'sprints': [],
        'base_rate': 2000,
        'minimum_contract': 1000,
        'project_info': {
            'name': '',
            'client': '',
            'budget': 6250,
            'urgency': 'Standard'
        },
        'advanced_settings': {
            'strategy_mult': 1.0,
            'build_mult': 1.25,
            'launch_mult': 0.75,
            'discovery_mult': 1.1,
            'maintenance_mult': 0.6
        }
    }
    
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

def show_quick_setup():
    """Quick setup mode - simple form-based approach"""
    st.header("🚀 Quick Setup")
    st.markdown("*Get started fast with smart defaults - refine later if needed*")
    
    # Quick setup form
    with st.form("quick_setup_form", clear_on_submit=False):
        # Project basics
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📋 Project Info")
            project_name = st.text_input(
                "Project Name", 
                value=st.session_state.project_info['name'],
                placeholder="e.g., E-commerce Website"
            )
            budget = st.number_input(
                "Budget ($)", 
                min_value=500.0, 
                max_value=100000.0, 
                value=float(st.session_state.project_info['budget']), 
                step=250.0
            )
        
        with col2:
            st.subheader("⚡ Timeline")
            client_name = st.text_input(
                "Client Name", 
                value=st.session_state.project_info['client'],
                placeholder="e.g., ABC Company"
            )
            urgency = st.selectbox(
                "Timeline",
                ["Standard", "Urgent (+25%)", "Rush (+50%)"],
                index=["Standard", "Urgent (+25%)", "Rush (+50%)"].index(st.session_state.project_info['urgency'])
            )
        
        # Smart project type detection
        st.subheader("🎯 Project Type")
        
        if budget <= 1100:
            project_type = "Sprint 0"
            st.info("💡 **Sprint 0 Recommended** - Perfect for focused, single deliverable")
        elif budget <= 5000:
            project_type = "Small Project"
            st.info("🚀 **Small Project** - Great for MVPs and quick implementations")
        elif budget <= 15000:
            project_type = "Medium Project"
            st.info("🏗️ **Medium Project** - Full-featured applications")
        else:
            project_type = "Large Project"
            st.info("🏢 **Large Project** - Enterprise-level solutions")
        
        # Project type customization
        col_type1, col_type2 = st.columns(2)
        
        with col_type1:
            if project_type == "Sprint 0":
                num_sprints = 1
                st.markdown("**1 Sprint** - Focused delivery")
            else:
                num_sprints = st.selectbox(
                    "Number of Sprints",
                    [2, 3, 4, 5],
                    index=1,  # Default to 3
                    help="How many phases for your project?"
                )
        
        with col_type2:
            complexity_level = st.selectbox(
                "Overall Complexity",
                ["Simple", "Standard", "Complex", "Very Complex"],
                index=1,
                help="General complexity of the entire project"
            )
        
        # Submit button
        submitted = st.form_submit_button(
            "⚡ Generate Project Structure", 
            type="primary",
            use_container_width=True
        )
        
        if submitted:
            # Generate project structure
            generate_smart_project_structure(
                project_name, client_name, budget, urgency, 
                num_sprints, complexity_level
            )
            st.success("✅ Project structure generated! Review in Manual Control mode.")
    
    # Show current structure if exists
    if st.session_state.sprints:
        st.markdown("---")
        st.subheader("📊 Current Project Structure")
        
        total_price = sum(sprint['price'] for sprint in st.session_state.sprints)
        
        col_summary1, col_summary2, col_summary3 = st.columns(3)
        with col_summary1:
            st.metric("Sprints", len(st.session_state.sprints))
        with col_summary2:
            st.metric("Budget", f"${st.session_state.project_info['budget']:,}")
        with col_summary3:
            st.metric("Total Price", f"${total_price:,.0f}")
        
        # Quick sprint overview
        for i, sprint in enumerate(st.session_state.sprints, 1):
            st.markdown(f"**{i}.** {sprint['description']} - *${sprint['price']:,.0f}*")
        
        # Quick action buttons
        col_btn1, col_btn2, col_btn3 = st.columns(3)
        with col_btn1:
            if st.button("🔧 Customize Details", use_container_width=True):
                st.session_state.current_mode = 1
                st.rerun()
        with col_btn2:
            if st.button("📊 Get Quote", use_container_width=True):
                st.session_state.current_mode = 2
                st.rerun()
        with col_btn3:
            if st.button("🔄 Start Over", use_container_width=True):
                reset_project()
                st.rerun()

def show_manual_control():
    """Manual control mode - full technical control"""
    st.header("🔧 Manual Control")
    st.markdown("*Fine-tune every aspect of your pricing*")
    
    # Sidebar for advanced settings
    with st.sidebar:
        st.header("⚙️ Advanced Settings")
        
        # Base settings
        st.subheader("💰 Base Pricing")
        st.session_state.base_rate = st.number_input(
            "Base Sprint Rate ($)", 
            min_value=100.0, 
            max_value=20000.0, 
            value=float(st.session_state.base_rate), 
            step=100.0
        )
        
        st.session_state.minimum_contract = st.number_input(
            "Minimum Contract ($)", 
            min_value=100.0, 
            max_value=10000.0, 
            value=float(st.session_state.minimum_contract), 
            step=100.0
        )
        
        # Sprint type multipliers
        st.subheader("📋 Sprint Multipliers")
        with st.expander("Why Different Multipliers?"):
            st.markdown("""
            **Sprint types have different rates based on:**
            - **Strategy (1.0x)**: Planning, research
            - **Build (1.25x)**: Development, implementation
            - **Launch (0.75x)**: Deployment, support
            - **Discovery (1.1x)**: Research, exploration
            - **Maintenance (0.6x)**: Updates, fixes
            """)
        
        st.session_state.advanced_settings['strategy_mult'] = st.slider(
            "Strategy", 0.5, 2.0, float(st.session_state.advanced_settings['strategy_mult']), 0.05
        )
        st.session_state.advanced_settings['build_mult'] = st.slider(
            "Build", 0.5, 2.0, float(st.session_state.advanced_settings['build_mult']), 0.05
        )
        st.session_state.advanced_settings['launch_mult'] = st.slider(
            "Launch", 0.5, 2.0, float(st.session_state.advanced_settings['launch_mult']), 0.05
        )
        st.session_state.advanced_settings['discovery_mult'] = st.slider(
            "Discovery", 0.5, 2.0, float(st.session_state.advanced_settings['discovery_mult']), 0.05
        )
        st.session_state.advanced_settings['maintenance_mult'] = st.slider(
            "Maintenance", 0.5, 2.0, float(st.session_state.advanced_settings['maintenance_mult']), 0.05
        )
        
        # Budget calculator
        st.markdown("---")
        st.subheader("💰 Budget Calculator")
        target_budget = st.number_input(
            "Target Budget ($)", 
            min_value=1000.0, 
            max_value=100000.0, 
            value=float(st.session_state.project_info['budget']), 
            step=250.0
        )
        
        if st.button("🎯 Auto-Configure from Budget"):
            auto_configure_from_budget(target_budget)
            st.rerun()
    
    # Main sprint management area
    col_main, col_summary = st.columns([2, 1])
    
    with col_main:
        st.subheader("🎯 Sprint Configuration")
        
        # Add new sprint
        with st.expander("➕ Add New Sprint", expanded=not st.session_state.sprints):
            col_type, col_complexity, col_desc = st.columns([1, 1, 2])
            
            with col_type:
                new_sprint_type = st.selectbox(
                    "Type",
                    ["Strategy", "Build", "Launch", "Discovery", "Maintenance"],
                    key="new_sprint_type"
                )
            
            with col_complexity:
                new_complexity = st.selectbox(
                    "Complexity",
                    [("Very Simple", 0.5), ("Simple", 0.75), ("Standard", 1.0), 
                     ("Slightly Complex", 1.1), ("Complex", 1.25), 
                     ("Very Complex", 1.5), ("Extremely Complex", 2.0)],
                    format_func=lambda x: f"{x[0]} ({x[1]}x)",
                    index=2,
                    key="new_complexity"
                )
            
            with col_desc:
                new_description = st.text_input(
                    "Description",
                    placeholder="What will this sprint deliver?",
                    key="new_description"
                )
            
            if st.button("➕ Add Sprint", type="secondary"):
                if new_description:
                    add_sprint_manual(new_sprint_type, new_complexity[1], new_description)
                    st.rerun()
                else:
                    st.error("Please add a description")
        
        # Edit existing sprints
        if st.session_state.sprints:
            st.subheader("📝 Edit Sprints")
            
            for idx, sprint in enumerate(st.session_state.sprints):
                with st.expander(f"**Sprint {idx+1}: {sprint['description']}** - ${sprint['price']:,.0f}", expanded=True):
                    col_info, col_complexity, col_price, col_remove = st.columns([2, 1, 1, 0.5])
                    
                    with col_info:
                        # Editable description
                        new_desc = st.text_input(
                            "Description",
                            value=sprint['description'],
                            key=f"desc_edit_{idx}"
                        )
                        
                        if new_desc != sprint['description']:
                            st.session_state.sprints[idx]['description'] = new_desc
                        
                        st.caption(f"Type: {sprint['type']} (×{sprint['type_multiplier']})")
                    
                    with col_complexity:
                        # Editable complexity
                        complexity_options = [0.5, 0.75, 1.0, 1.1, 1.25, 1.5, 2.0]
                        try:
                            current_idx = complexity_options.index(sprint['complexity_multiplier'])
                        except ValueError:
                            current_idx = 2  # Default to Standard
                        
                        new_complexity = st.selectbox(
                            "Complexity",
                            complexity_options,
                            index=current_idx,
                            format_func=lambda x: f"{get_complexity_label(x)} ({x}x)",
                            key=f"complexity_edit_{idx}"
                        )
                        
                        if new_complexity != sprint['complexity_multiplier']:
                            recalculate_sprint_price(idx, new_complexity)
                            st.rerun()
                    
                    with col_price:
                        st.metric("Price", f"${sprint['price']:,.0f}")
                    
                    with col_remove:
                        if st.button("🗑️", key=f"remove_{idx}", help="Remove sprint"):
                            st.session_state.sprints.pop(idx)
                            st.rerun()
                    
                    # Complexity notes
                    if sprint['complexity_multiplier'] != 1.0:
                        notes = st.text_area(
                            "Complexity Notes",
                            value=sprint.get('complexity_notes', ''),
                            placeholder="Why is this sprint more/less complex?",
                            key=f"notes_{idx}",
                            height=75
                        )
                        
                        if notes != sprint.get('complexity_notes', ''):
                            st.session_state.sprints[idx]['complexity_notes'] = notes
    
    with col_summary:
        st.subheader("💰 Pricing Summary")
        
        if st.session_state.sprints:
            # Calculate totals
            subtotal = sum(sprint['price'] for sprint in st.session_state.sprints)
            total_price = max(subtotal, st.session_state.minimum_contract)
            minimum_applied = total_price > subtotal
            
            # Metrics
            st.metric("Sprints", len(st.session_state.sprints))
            st.metric("Base Rate", f"${st.session_state.base_rate:,}")
            st.metric("Subtotal", f"${subtotal:,.0f}")
            
            if minimum_applied:
                st.warning(f"Minimum ${st.session_state.minimum_contract:,} applied")
            
            st.metric("**Total**", f"**${total_price:,.0f}**")
            
            # Formula breakdown
            st.markdown("---")
            st.markdown("**Formula:**")
            st.latex(r"P_T = \sum_{i=1}^{n} (R_b \times M_t \times M_c)")
            
            # Navigation buttons
            st.markdown("---")
            if st.button("📊 Review & Export", type="primary", use_container_width=True):
                st.session_state.current_mode = 2
                st.rerun()
            
            if st.button("🚀 Back to Quick Setup", use_container_width=True):
                st.session_state.current_mode = 0
                st.rerun()
        else:
            st.info("Add sprints to see pricing")

def show_review_export():
    """Review and export mode - professional quote generation"""
    st.header("📊 Review & Export")
    st.markdown("*Professional quotes ready for clients*")
    
    if not st.session_state.sprints:
        st.warning("No sprints configured. Please set up your project first.")
        if st.button("🚀 Go to Quick Setup"):
            st.session_state.current_mode = 0
            st.rerun()
        return
    
    # Project summary
    total_price = sum(sprint['price'] for sprint in st.session_state.sprints)
    minimum_applied = total_price < st.session_state.minimum_contract
    final_price = max(total_price, st.session_state.minimum_contract)
    
    # Professional summary card
    with st.container():
        st.markdown("### 💼 Project Summary")
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Client", st.session_state.project_info['client'] or "Not specified")
        with col2:
            st.metric("Project", st.session_state.project_info['name'] or "Unnamed Project")
        with col3:
            st.metric("Sprints", len(st.session_state.sprints))
        with col4:
            st.metric("**Total Price**", f"**${final_price:,.0f}**")
    
    # Detailed breakdown
    st.markdown("### 📋 Project Breakdown")
    
    for i, sprint in enumerate(st.session_state.sprints, 1):
        with st.container():
            col_desc, col_details, col_price = st.columns([2, 1, 1])
            
            with col_desc:
                st.markdown(f"**Sprint {i}: {sprint['description']}**")
                if sprint.get('complexity_notes'):
                    st.caption(f"💡 {sprint['complexity_notes']}")
            
            with col_details:
                st.caption(f"Type: {sprint['type']}")
                st.caption(f"Complexity: {get_complexity_label(sprint['complexity_multiplier'])}")
            
            with col_price:
                st.markdown(f"**${sprint['price']:,.0f}**")
        
        st.markdown("---")
    
    # Pricing summary
    col_summary, col_export = st.columns([1, 1])
    
    with col_summary:
        st.markdown("### 💰 Pricing Summary")
        st.write(f"**Subtotal:** ${total_price:,.0f}")
        if minimum_applied:
            st.write(f"**Minimum Contract:** ${st.session_state.minimum_contract:,}")
        st.write(f"**Timeline:** {st.session_state.project_info['urgency']}")
        st.write(f"**Final Total:** ${final_price:,.0f}")
    
    with col_export:
        st.markdown("### 📤 Export Options")
        
        # Generate quote text
        quote_text = generate_professional_quote_text()
        
        # Export buttons
        st.download_button(
            "📄 Download Quote",
            quote_text,
            file_name=f"quote_{st.session_state.project_info['name'].replace(' ', '_').lower()}_{datetime.now().strftime('%Y%m%d')}.txt",
            mime="text/plain",
            use_container_width=True
        )
        
        if st.button("📋 Copy to Clipboard", use_container_width=True):
            st.code(quote_text, language=None)
        
        if st.button("🔄 New Project", use_container_width=True):
            reset_project()
            st.rerun()
    
    # Navigation
    st.markdown("---")
    col_nav1, col_nav2 = st.columns(2)
    with col_nav1:
        if st.button("🚀 Quick Setup", use_container_width=True):
            st.session_state.current_mode = 0
            st.rerun()
    with col_nav2:
        if st.button("🔧 Manual Control", use_container_width=True):
            st.session_state.current_mode = 1
            st.rerun()

# Helper functions

def get_complexity_label(value):
    """Get human-readable complexity label"""
    labels = {
        0.5: "Very Simple",
        0.75: "Simple",
        1.0: "Standard", 
        1.1: "Slightly Complex",
        1.25: "Complex",
        1.5: "Very Complex",
        2.0: "Extremely Complex"
    }
    return labels.get(value, "Custom")

def generate_smart_project_structure(project_name, client_name, budget, urgency, num_sprints, complexity_level):
    """Generate smart project structure based on inputs"""
    
    # Update project info
    st.session_state.project_info.update({
        'name': project_name,
        'client': client_name,
        'budget': budget,
        'urgency': urgency
    })
    
    # Complexity mapping
    complexity_map = {
        "Simple": 0.75,
        "Standard": 1.0,
        "Complex": 1.25,
        "Very Complex": 1.5
    }
    base_complexity = complexity_map[complexity_level]
    
    # Generate sprints based on count
    type_multipliers = {
        "Strategy": st.session_state.advanced_settings['strategy_mult'],
        "Build": st.session_state.advanced_settings['build_mult'],
        "Launch": st.session_state.advanced_settings['launch_mult'],
        "Discovery": st.session_state.advanced_settings['discovery_mult'],
        "Maintenance": st.session_state.advanced_settings['maintenance_mult']
    }
    
    # Sprint templates based on count
    if num_sprints == 1:
        sprint_templates = [("Strategy", "Sprint 0 - Focused Delivery")]
    elif num_sprints == 2:
        sprint_templates = [
            ("Strategy", "Planning & Strategy"),
            ("Build", "Development & Launch")
        ]
    elif num_sprints == 3:
        sprint_templates = [
            ("Strategy", "Discovery & Planning"),
            ("Build", "Development & Implementation"),
            ("Launch", "Launch & Support")
        ]
    elif num_sprints == 4:
        sprint_templates = [
            ("Discovery", "Research & Discovery"),
            ("Strategy", "Strategy & Planning"),
            ("Build", "Development & Implementation"),
            ("Launch", "Launch & Support")
        ]
    else:  # 5 sprints
        sprint_templates = [
            ("Discovery", "Research & Discovery"),
            ("Strategy", "Strategy & Planning"),
            ("Build", "Core Development"),
            ("Build", "Advanced Features"),
            ("Launch", "Launch & Support")
        ]
    
    # Calculate base rate
    total_multiplier = sum(type_multipliers[sprint_type] * base_complexity for sprint_type, _ in sprint_templates)
    base_rate = budget / total_multiplier if total_multiplier > 0 else budget / num_sprints
    st.session_state.base_rate = base_rate
    
    # Generate sprints
    st.session_state.sprints = []
    for sprint_type, description in sprint_templates:
        price = base_rate * type_multipliers[sprint_type] * base_complexity
        
        sprint = {
            'type': sprint_type,
            'type_multiplier': type_multipliers[sprint_type],
            'complexity_multiplier': base_complexity,
            'description': description,
            'price': price
        }
        
        if base_complexity != 1.0:
            sprint['complexity_notes'] = f"Project complexity level: {complexity_level}"
        
        st.session_state.sprints.append(sprint)

def auto_configure_from_budget(budget):
    """Auto-configure project from budget amount"""
    if budget <= 1100:
        generate_smart_project_structure("", "", budget, "Standard", 1, "Standard")
    elif budget <= 5000:
        generate_smart_project_structure("", "", budget, "Standard", 2, "Standard")
    elif budget <= 15000:
        generate_smart_project_structure("", "", budget, "Standard", 3, "Standard")
    else:
        generate_smart_project_structure("", "", budget, "Standard", 4, "Complex")

def add_sprint_manual(sprint_type, complexity, description):
    """Add a sprint manually"""
    type_multipliers = {
        "Strategy": st.session_state.advanced_settings['strategy_mult'],
        "Build": st.session_state.advanced_settings['build_mult'],
        "Launch": st.session_state.advanced_settings['launch_mult'],
        "Discovery": st.session_state.advanced_settings['discovery_mult'],
        "Maintenance": st.session_state.advanced_settings['maintenance_mult']
    }
    
    price = st.session_state.base_rate * type_multipliers[sprint_type] * complexity
    
    sprint = {
        'type': sprint_type,
        'type_multiplier': type_multipliers[sprint_type],
        'complexity_multiplier': complexity,
        'description': description,
        'price': price
    }
    
    st.session_state.sprints.append(sprint)

def recalculate_sprint_price(idx, new_complexity):
    """Recalculate sprint price when complexity changes"""
    sprint = st.session_state.sprints[idx]
    new_price = st.session_state.base_rate * sprint['type_multiplier'] * new_complexity
    st.session_state.sprints[idx]['complexity_multiplier'] = new_complexity
    st.session_state.sprints[idx]['price'] = new_price

def generate_professional_quote_text():
    """Generate professional quote text"""
    project = st.session_state.project_info
    sprints = st.session_state.sprints
    
    total_price = sum(sprint['price'] for sprint in sprints)
    final_price = max(total_price, st.session_state.minimum_contract)
    
    quote = f"""
PROFESSIONAL PROJECT QUOTE
═══════════════════════════════════════

Project: {project['name'] or 'Unnamed Project'}
Client: {project['client'] or 'Not Specified'}
Date: {datetime.now().strftime('%B %d, %Y')}
Timeline: {project['urgency']}

PROJECT BREAKDOWN:
"""
    
    for i, sprint in enumerate(sprints, 1):
        quote += f"""
Sprint {i}: {sprint['description']}
  Type: {sprint['type']} (×{sprint['type_multiplier']})
  Complexity: {get_complexity_label(sprint['complexity_multiplier'])} (×{sprint['complexity_multiplier']})"""
        
        if sprint.get('complexity_notes'):
            quote += f"\n  Notes: {sprint['complexity_notes']}"
        
        quote += f"\n  Price: ${sprint['price']:,.0f}\n"
    
    quote += f"""
───────────────────────────────────────
Subtotal: ${total_price:,.0f}"""
    
    if final_price > total_price:
        quote += f"\nMinimum Contract: ${st.session_state.minimum_contract:,}"
    
    quote += f"""
TOTAL PROJECT PRICE: ${final_price:,.0f}

This quote is valid for 30 days.
"""
    
    return quote

def reset_project():
    """Reset project to start over"""
    st.session_state.sprints = []
    st.session_state.project_info = {
        'name': '',
        'client': '',
        'budget': 6250,
        'urgency': 'Standard'
    }
    st.session_state.current_mode = 0

if __name__ == "__main__":
    main() 