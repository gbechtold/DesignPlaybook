# 🚀 Quick Start Guide - 5 Minutes to Your Bricks Child Theme

## Prerequisites
- WordPress with Bricks Builder installed
- Claude or Claude Code access
- Your brand materials (logo, colors, content)

## Step 1: Prepare Your Input (1 minute)

Gather these materials:
- **Brand colors** (primary, secondary, accent)
- **Logo** file
- **Example content** or website to reference
- **Design style** preference (modern, classic, playful, etc.)

## Step 2: Use the Theme Generation Prompt (2 minutes)

1. Open Claude or Claude Code
2. Copy the prompt from `PROMPTS/theme-generation.md`
3. Replace the placeholders with your information:
   - `[BRAND_NAME]` → Your brand name
   - `[PRIMARY_COLOR]` → Your main color
   - `[DESIGN_STYLE]` → Your style preference
   - `[CONTENT_AREAS]` → Your pages/sections needed

## Step 3: Generate Theme Files (1 minute)

Claude will generate:
- `style.css` - Complete child theme styles
- `functions.php` - Theme functionality
- `theme-setup.php` - Configuration helper
- Instructions for any additional files

## Step 4: Install Your Theme (1 minute)

1. Create folder: `/wp-content/themes/bricks-[your-brand]/`
2. Copy generated files into the folder
3. Go to WordPress Admin → Appearance → Themes
4. Activate your new theme
5. Visit the Theme Demo page that appears

## 🎯 That's It!

Your Bricks child theme is ready. Total time: ~5 minutes.

## Next Steps

- Review `GUIDES/claude-workflow.md` for advanced techniques
- Check `TEMPLATES/` for additional components
- See `EXAMPLES/` for inspiration

## Troubleshooting

**Theme not showing?**
- Ensure `style.css` has the correct header
- Check that Template: bricks is present

**Styles not applying?**
- Clear Bricks cache
- Check browser console for errors

**Need help?**
- Use the prompt in `PROMPTS/troubleshooting.md` with Claude