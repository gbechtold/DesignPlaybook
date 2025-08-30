# 🤖 Claude Workflow Guide

## Getting the Best Results from Claude

### 1. Provide Clear Context

Always start with:
- What you're building (e.g., "WordPress child theme for Bricks Builder")
- Who it's for (target audience)
- What style you want (modern, classic, etc.)

### 2. Use Structured Prompts

Our templates in `PROMPTS/` are designed to give Claude the right structure. Always include:
- Specific color values (hex codes)
- Real content examples
- Clear feature requirements
- Output format specifications

### 3. Iterative Refinement

**First Pass**: Generate the base theme
```
"Create a Bricks child theme with [specifications]"
```

**Second Pass**: Refine specific components
```
"Update the button styles to have more rounded corners and add hover animations"
```

**Third Pass**: Add special features
```
"Add a sticky header with scroll shadow effect"
```

### 4. Multi-File Generation

For complex themes, generate files separately:

1. **Core styles first**: `style.css`
2. **Then functionality**: `functions.php`
3. **Finally helpers**: `theme-setup.php`, templates

### 5. Testing Snippets

Before generating full files, test components:
```
"Show me just the CSS for a modern card component with hover effect"
```

### 6. Fixing Issues

If something doesn't work:
```
"The theme isn't loading. Here's my style.css header: [paste]. What's wrong?"
```

## Pro Tips

### Use Claude Code for File Management
Claude Code can:
- Create multiple files at once
- See your existing file structure
- Test code directly
- Fix issues in context

### Provide Visual References
```
"Make it similar to Apple's website design - clean, minimal, lots of white space"
```

### Request Variations
```
"Generate 3 different button styles I can choose from"
```

### Ask for Explanations
```
"Explain how the CSS Grid layout in the gallery section works"
```

## Common Patterns

### Modern Corporate Theme
```
"Create a professional Bricks child theme with:
- Clean, minimal design
- Corporate blue and gray colors
- Sans-serif typography
- Subtle animations
- Mobile-first responsive design"
```

### Creative Portfolio
```
"Generate an artistic Bricks child theme with:
- Bold, asymmetric layouts
- Vibrant color palette
- Large typography
- Smooth scroll animations
- Gallery-focused components"
```

### E-commerce Ready
```
"Build a Bricks child theme for online shop with:
- Product card styles
- Cart button designs
- Price displays
- Sale badges
- Clean checkout forms"
```

## Troubleshooting with Claude

### Theme Not Loading
```
Prompt: "My Bricks child theme isn't loading. Here's my style.css header: [paste]. Check for issues."
```

### Styles Not Applying
```
Prompt: "CSS not working in Bricks. Here's my code: [paste]. Make it Bricks-compatible."
```

### Responsive Issues
```
Prompt: "This layout breaks on mobile: [paste CSS]. Fix with proper media queries."
```

## Advanced Techniques

### 1. Component Library Building
Generate reusable components:
```
"Create 10 different card components for Bricks with various styles"
```

### 2. Design System Generation
```
"Generate a complete design system with colors, typography, spacing, and components for [brand]"
```

### 3. Performance Optimization
```
"Optimize this CSS for performance: [paste]. Minimize and combine selectors."
```

### 4. Accessibility Enhancement
```
"Review this theme code for accessibility issues and fix them: [paste]"
```

## Working with Existing Sites

### Analyzing Current Design
```
"I have a website at [URL]. Create a Bricks child theme that matches this design."
```

### Migration from Other Builders
```
"Convert this Elementor CSS to Bricks-compatible styles: [paste]"
```

### Style Matching
```
"Match these brand guidelines: [paste guidelines] and create appropriate theme styles"
```

## Best Practices

1. **Always test generated code** in a staging environment first
2. **Save working prompts** for future use
3. **Build a library** of successful component prompts
4. **Document customizations** for maintenance
5. **Version control** your generated themes

## Quick Commands

Copy-paste these for common tasks:

- `"Add smooth scroll to all anchor links"`
- `"Create a sticky header with logo shrink on scroll"`
- `"Generate mobile-responsive navigation menu"`
- `"Add loading animations for page transitions"`
- `"Create accessibility-friendly form styles"`
- `"Generate print-friendly CSS"`
- `"Add dark mode support with toggle"`

## Remember

Claude is your intelligent assistant, not just a code generator. You can:
- Ask for explanations
- Request alternatives
- Seek best practices
- Get debugging help
- Learn while building

The key is clear communication and iterative refinement!