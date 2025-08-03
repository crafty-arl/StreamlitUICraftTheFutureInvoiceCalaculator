# 🧮 Craft The Future - Invoice Calculator

A professional Streamlit-based calculator for project pricing using the scientific sprint-based formula.

## 🚀 Quick Start

### Installation

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the calculator:**
   ```bash
   python -m streamlit run streamlit_invoice_calculator_unified.py
   ```

3. **Open in browser:**
   The app will automatically open at `http://localhost:8501`

## 🌟 The Unified Calculator

The **Unified Calculator** provides a seamless, responsive flow that adapts to your needs - from 30-second quick quotes to detailed enterprise proposals.

### **🚀 Quick Setup Mode**
**Perfect for: Getting started fast, standard projects, first-time users**

- 🎯 **Budget-first approach** - enter what you know
- 🤖 **Smart project type detection** (Sprint 0, Small, Medium, Large)
- ⚡ **One-click generation** of complete project structure
- 📱 **Mobile optimized** - works perfectly on phones
- 🔄 **Instant iteration** - change budget, regenerate instantly

### **🔧 Manual Control Mode**
**Perfect for: Complex projects, power users, detailed customization**

- 🎛️ **Full technical control** over all variables
- 📊 **Advanced sidebar settings** (all multipliers, rates)
- 🔄 **Budget calculator** with reverse planning
- 📝 **Complexity notes** for client transparency
- ⚡ **Real-time recalculation** as you edit
- 🧮 **Formula visualization** with mathematical breakdown

### **📊 Review & Export Mode**
**Perfect for: Client presentations, professional quotes, final delivery**

- 💼 **Professional presentation** ready for clients
- 📋 **Comprehensive breakdown** with clear explanations
- 📤 **Multiple export formats** (text, formatted, clipboard)
- 🎨 **Clean visual design** builds trust and confidence
- 🔄 **Easy iteration** - back to edit, forward to export

## 🔄 Smart Workflow Examples

### **Example 1: Quick Client Call**
```
1. Client says: "We have $8,000 for an e-commerce site"
2. Quick Setup: Enter $8,000 budget
3. System detects: Medium Project, suggests 3 sprints
4. Click Generate: Instant professional structure
5. Review & Export: Send quote in 1 minute
```

### **Example 2: Complex Enterprise Project**
```
1. Quick Setup: $50,000 budget, "Very Complex"
2. Manual Control: Adjust multipliers for enterprise rates
3. Add custom sprints: Security, Integration, Training
4. Fine-tune complexity: Document technical challenges
5. Review & Export: Comprehensive enterprise proposal
```

### **Example 3: Micro Project**
```
1. Quick Setup: $800 budget
2. System detects: Sprint 0 (single focused delivery)
3. Manual Control: Adjust description for specific scope
4. Review & Export: Professional single-sprint quote
```

## 📋 Core Features

### 🔧 Configurable Settings
- **Base Sprint Rate**: Set your standard rate per sprint
- **Minimum Contract Value**: Enforce minimum project pricing
- **Sprint Type Multipliers**: Customize pricing for different work types
  - Strategy Sprints (default: 1.0x)
  - Build Sprints (default: 1.25x)
  - Launch Sprints (default: 0.75x)
  - Discovery Sprints (default: 1.1x)
  - Maintenance Sprints (default: 0.6x)

### 📊 Sprint Management
- **Add Multiple Sprints**: Build complex projects sprint by sprint
- **Complexity Multipliers**: Adjust for urgency or difficulty (0.5x - 3.0x)
- **Sprint Descriptions**: Add custom descriptions for clarity
- **Remove/Edit**: Easily modify or remove sprints

### 💰 Pricing Calculation
- **Real-time Updates**: See pricing change as you add sprints
- **Formula Visualization**: Shows the mathematical breakdown
- **Minimum Contract Enforcement**: Automatically applies minimum pricing
- **Detailed Breakdown**: See exactly how each sprint contributes

### 📤 Export Options
- **Download Quote**: Generate formatted quote as text file
- **Copy to Clipboard**: Quick copy for emails/proposals
- **Professional Format**: Clean, client-ready quote format

## 🧮 The Formula

The calculator implements this scientific formula:

```
P_T = Σ(R_b × M_t × M_c × M_u) where P_T ≥ $1,000
```

Where:
- **P_T** = Total project price
- **R_b** = Base sprint rate
- **M_t** = Sprint type multiplier
- **M_c** = Complexity multiplier
- **M_u** = Urgency multiplier
- **Σ** = Sum of all sprints

## 📚 Example Usage

### Basic 3-Sprint Project:
1. **Strategy Sprint**: $2,000 × 1.0 × 1.0 = $2,000
2. **Build Sprint**: $2,000 × 1.25 × 1.1 = $2,750
3. **Launch Sprint**: $2,000 × 0.75 × 1.0 = $1,500

**Total: $6,250**

### Complex Project with Urgency:
1. **Discovery**: $2,000 × 1.1 × 1.2 × 1.25 = $3,300 (urgent)
2. **Strategy**: $2,000 × 1.0 × 1.0 × 1.25 = $2,500
3. **Build Phase 1**: $2,000 × 1.25 × 1.5 × 1.25 = $4,688 (complex + urgent)
4. **Build Phase 2**: $2,000 × 1.25 × 1.0 × 1.25 = $3,125
5. **Launch**: $2,000 × 0.75 × 1.1 × 1.25 = $2,063 (tight deadline + urgent)

**Total: $15,676**

## 📱 Responsive Design Features

### **Mobile-First Interface**
- ✅ **Touch-friendly buttons** and inputs
- ✅ **Collapsible sections** to reduce scrolling
- ✅ **Optimized layouts** for small screens
- ✅ **Swipe-friendly navigation** between modes

### **Desktop Enhancement**
- ✅ **Wide layout** with sidebar controls
- ✅ **Multiple columns** for efficient workflow
- ✅ **Keyboard shortcuts** and tab navigation
- ✅ **Detailed tooltips** and help text

### **Tablet Optimization**
- ✅ **Balanced layout** between mobile and desktop
- ✅ **Touch and mouse** input support
- ✅ **Portrait and landscape** orientation support

## 🎯 Business Benefits

- **Consistent Pricing**: Use scientific formula for all quotes
- **Transparent Breakdown**: Clients see clear sprint-by-sprint pricing
- **Flexible Adjustments**: Easy to modify for complexity/urgency
- **Professional Quotes**: Generate client-ready proposals instantly
- **Minimum Revenue**: Ensure all projects meet minimum thresholds
- **Progressive Complexity**: Start simple, add detail when needed
- **Mobile Accessibility**: Quote anywhere, anytime

## 💡 Pro Tips

1. **Save time:** Use Quick Setup for 80% of projects, Manual Control for complex ones
2. **Client calls:** Quick Setup mode perfect for live calls - fast and professional
3. **Proposals:** Manual Control for detailed proposals with complexity notes
4. **Mobile work:** All modes work great on phones - quote anywhere
5. **Learning:** Start simple, gradually use more advanced features
6. **Consistency:** Use same settings across projects for predictable pricing

## 📖 Documentation

For detailed guidance on using all features, see the complete `Unified_Calculator_Guide.md`.

## 🔮 Future Enhancements

Potential additions:
- Client database integration
- Quote comparison tools
- Time tracking integration
- Advanced reporting
- Multi-currency support
- Team rate variations
- Template library
- CRM integration

---

Built with ❤️ for **Craft The Future** consulting business. 