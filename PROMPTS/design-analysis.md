# 🔍 Design Analysis Prompt

Use this prompt to have Claude analyze existing designs and create matching themes.

---

## Request: Analyze Design and Generate Matching Theme

I need a Bricks Builder child theme that matches this existing design. Please analyze and recreate:

### Source Material
[Choose one or more:]
- **Website URL**: [URL_TO_ANALYZE]
- **Screenshot**: [Describe or paste image]
- **Brand Guidelines**: [Paste relevant sections]
- **Design Files**: [Describe Figma/Sketch elements]

### What to Extract
Please identify and document:
1. **Color Palette**
   - Primary colors
   - Secondary colors
   - Accent colors
   - Background colors
   - Text colors
   - Border/divider colors

2. **Typography**
   - Heading fonts and sizes
   - Body text specifications
   - Font weights used
   - Line heights and spacing

3. **Layout Patterns**
   - Grid system
   - Container widths
   - Spacing rhythm
   - Section patterns

4. **Component Styles**
   - Button designs
   - Card layouts
   - Form elements
   - Navigation style
   - Footer structure

5. **Visual Effects**
   - Shadows and elevation
   - Border radius values
   - Hover animations
   - Transitions

### Additional Requirements
- [ ] Keep same visual hierarchy
- [ ] Maintain brand consistency
- [ ] Ensure mobile responsiveness
- [ ] [ADD_CUSTOM_REQUIREMENTS]

### Output Needed
Generate a complete Bricks child theme that recreates this design with:
1. `style.css` with all extracted design tokens
2. `functions.php` with necessary functionality
3. Component classes matching the original design
4. Documentation of design decisions

---

## Example Usage

"Analyze https://www.apple.com and create a Bricks child theme with the same clean, minimal aesthetic, generous white space, and smooth animations."