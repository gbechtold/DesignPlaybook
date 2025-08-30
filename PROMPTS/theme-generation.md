# 🎨 Bricks Child Theme Generation Prompt

Copy this entire prompt to Claude and replace the placeholders with your information:

---

## Request: Generate Complete Bricks Child Theme

Please create a complete WordPress child theme for Bricks Builder with the following specifications:

### Brand Information
- **Brand Name**: [BRAND_NAME]
- **Tagline**: [TAGLINE]
- **Industry**: [INDUSTRY]
- **Target Audience**: [TARGET_AUDIENCE]

### Design Specifications
- **Primary Color**: [PRIMARY_COLOR]
- **Secondary Color**: [SECONDARY_COLOR]
- **Accent Color**: [ACCENT_COLOR]
- **Background Color**: [BACKGROUND_COLOR]
- **Text Color**: [TEXT_COLOR]

### Design Style
[Choose one or describe custom: Modern Minimal | Classic Elegant | Bold Creative | Warm Organic | Tech Focused | Playful Friendly]

### Typography Preference
[Choose one: Sans-serif (clean, modern) | Serif (traditional, elegant) | Mixed (serif headers, sans body)]

### Required Pages/Sections
- [ ] Homepage with hero
- [ ] About section
- [ ] Services/Products
- [ ] Contact form
- [ ] [ADD_CUSTOM_SECTIONS]

### Special Features Needed
- [ ] Sticky header
- [ ] Animated elements
- [ ] Gallery/Portfolio grid
- [ ] Testimonials slider
- [ ] [ADD_CUSTOM_FEATURES]

### Content Sample
[Paste a paragraph of your actual content here so the theme can match your tone]

---

## Required Output

Please generate:

1. **style.css** - Complete child theme stylesheet with:
   - Proper theme header
   - CSS custom properties for all colors
   - Typography system
   - Component styles (buttons, cards, forms)
   - Responsive utilities
   - Animation classes

2. **functions.php** - Theme functionality including:
   - Enqueue scripts and styles
   - Google Fonts integration
   - Custom color palette for Bricks
   - Widget areas
   - Useful shortcodes
   - Theme support declarations

3. **theme-setup.php** - Admin helper with:
   - Theme demo page
   - Quick start panel
   - Shortcode documentation

4. **README.md** - Installation and usage instructions

Please ensure all code is production-ready, follows WordPress best practices, and includes helpful comments.

---

## Example Values (Remove this section when using)

- **Brand Name**: Stillgraben Academy
- **Primary Color**: #1E3A2F (deep green)
- **Secondary Color**: #C9A961 (gold)
- **Design Style**: Classic Elegant with modern touches
- **Typography**: Serif headers (Crimson Text), sans-serif body (Inter)