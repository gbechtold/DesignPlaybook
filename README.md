# 🎨 Design Playbook for Bricks Builder

**Generate professional WordPress child themes in minutes using Claude AI**

This playbook provides structured prompts and templates to help you use Claude (or Claude Code) to generate complete, production-ready Bricks Builder child themes from your content and design requirements.

## ✨ What This Is

A collection of:
- **Prompt templates** that tell Claude exactly what to generate
- **Ready-to-use CSS/PHP templates** as starting points
- **Step-by-step guides** for the entire workflow
- **Real examples** from successful projects

## 🚀 Quick Start (5 Minutes)

### 1. Gather Your Materials
- Brand colors (hex codes)
- Logo and sample content
- Design style preference

### 2. Open Claude and Use Our Prompt
```
Copy the prompt from PROMPTS/theme-generation.md
Replace placeholders with your information
Submit to Claude
```

### 3. Install Generated Theme
```bash
# Create theme folder
wp-content/themes/bricks-yourname/

# Add generated files:
- style.css
- functions.php
- Any additional files Claude creates

# Activate in WordPress
```

**That's it!** Your custom Bricks child theme is ready.

## 📁 What's Included

```
DesignPlaybook/
├── 📝 PROMPTS/           # Copy-paste prompts for Claude
│   ├── theme-generation.md      # Complete theme generator
│   ├── design-analysis.md       # Analyze existing designs
│   └── component-patterns.md    # Individual components
│
├── 📚 GUIDES/            # Step-by-step tutorials
│   ├── quick-start.md          # 5-minute setup
│   └── claude-workflow.md      # Advanced techniques
│
├── 🎨 TEMPLATES/         # Starting point files
│   ├── style.css              # Base CSS structure
│   └── functions.php          # Essential PHP functions
│
└── 📦 EXAMPLES/          # Real-world case studies
    └── case-study-stillgraben.md   # Academic theme example
```

## 🎯 How It Works

1. **You provide** → Brand info, colors, content, style preference
2. **Claude generates** → Complete theme files with your specifications
3. **You install** → Copy files to WordPress, activate, done!

No coding required. No complex tools. Just clear communication with Claude.

## 💡 Why This Approach?

**What didn't work:**
- ❌ Python scripts that needed debugging
- ❌ Complex HTML wizards
- ❌ Automated generators that produced generic results

**What actually works:**
- ✅ Claude understands context and creates tailored solutions
- ✅ Natural language is more flexible than forms
- ✅ Instant iterations and refinements
- ✅ Professional results in minutes

## 📖 Example Prompt

```
Create a Bricks child theme for a law firm:
- Colors: Navy blue (#003366), gold (#B8860B), white
- Style: Professional, trustworthy, modern but not trendy
- Typography: Serif for headings, sans-serif for body
- Include: Hero with CTA, service cards, testimonial slider
```

Claude will generate complete, customized files ready to use.

## 🛠️ Advanced Usage

### Analyze Existing Designs
```
"Analyze apple.com and create a Bricks theme with similar aesthetics"
```

### Generate Specific Components
```
"Create a testimonial slider component with my brand colors"
```

### Fix Issues
```
"My theme isn't loading. Here's my style.css header: [paste]"
```

See `GUIDES/claude-workflow.md` for more techniques.

## 🤝 Best Practices

1. **Be specific** - Provide hex codes, not "blue"
2. **Share context** - Explain your industry and audience
3. **Include content** - Real text helps Claude match tone
4. **Iterate** - Refine with follow-up requests
5. **Test** - Always test in staging first

## 📚 Documentation

- [Quick Start Guide](GUIDES/quick-start.md) - Get running in 5 minutes
- [Claude Workflow](GUIDES/claude-workflow.md) - Advanced techniques
- [Theme Generation Prompt](PROMPTS/theme-generation.md) - Main template
- [Component Patterns](PROMPTS/component-patterns.md) - UI components
- [Case Study](EXAMPLES/case-study-stillgraben.md) - Real example

## 🎨 What You Can Generate

- Complete child themes
- Custom components
- Page templates
- Color schemes
- Typography systems
- Animation effects
- Responsive layouts
- Accessibility features

## 📋 Requirements

- WordPress with Bricks Builder installed
- Access to Claude or Claude Code
- Basic WordPress knowledge (how to install themes)
- Your brand materials

## 🚦 Project Status

Actively maintained and tested with:
- Bricks Builder 1.9+
- WordPress 6.0+
- Claude 3.5 Sonnet

## 📝 Contributing

Share your successful prompts and generated themes! Pull requests welcome.

## 📄 License

MIT License - Use freely in your projects.

## 🙏 Acknowledgments

- Built for [Bricks Builder](https://bricksbuilder.io) users
- Powered by Claude AI's understanding of web development
- Inspired by the principle: "Let AI do what it does best"

---

**Remember**: Claude is your intelligent assistant. Communicate clearly, provide context, and iterate on the results. The best themes come from good conversations, not perfect prompts.

**Start now**: Open `GUIDES/quick-start.md` and have your theme ready in 5 minutes! 🚀