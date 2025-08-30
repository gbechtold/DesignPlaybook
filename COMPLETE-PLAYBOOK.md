# 🎯 Complete Design System Playbook
## From Brand Analysis to Finished Bricks Website

### Table of Contents
1. [Setup Phase](#1-setup-phase)
2. [Design Generation Phase](#2-design-generation-phase)
3. [Theme Setup Phase](#3-theme-setup-phase)
4. [Page Generation Phase](#4-page-generation-phase)
5. [Automation Scripts](#5-automation-scripts)

---

## 1. Setup Phase

### 1.1 Environment Setup

#### Prerequisites Checklist
```bash
# Required Software
- [ ] WordPress installed
- [ ] Bricks Builder plugin activated
- [ ] Python 3.x installed
- [ ] Text editor (VS Code recommended)
- [ ] Git for version control
```

#### Directory Structure Creation
```bash
# Create project structure
mkdir -p project-name/{
  design-system/{
    assets,
    documentation,
    tokens,
    patterns,
    workflows,
    outputs,
    templates
  },
  themes,
  page-templates,
  exports
}
```

### 1.2 Bricks Builder Configuration

#### Install Bricks
1. Upload Bricks Builder plugin
2. Activate license
3. Configure basic settings:
   ```
   Bricks → Settings → General
   - Enable Builder for: Posts, Pages
   - CSS Loading Method: External Files
   - Lazy Load: Enabled
   ```

#### Performance Settings
```
Bricks → Settings → Performance
- [ ] Enable Query Caching
- [ ] Minify CSS
- [ ] Minify JS
- [ ] Enable Asset Optimization
```

---

## 2. Design Generation Phase

### 2.1 Brand Analysis

#### Step 1: Gather Materials
Create `brand-analysis.md` with:
```markdown
# Brand Analysis

## Visual Assets
- Logo files: [path]
- Current website: [URL]
- Brand guidelines: [path]
- Example designs: [path]

## Brand Values
- Mission: [text]
- Vision: [text]
- Core values: [list]

## Target Audience
- Primary: [description]
- Secondary: [description]

## Current Problems
- [Issue 1]
- [Issue 2]
```

#### Step 2: Extract Design Elements
Use the analysis template:
```bash
cp design-system/workflows/brand-analysis-template.md project-name/brand-analysis.md
# Fill in observed colors, typography, patterns
```

### 2.2 Design Token Generation

#### Interactive Wizard Method
```bash
# Open wizard in browser
open design-system/workflows/interactive-design-wizard.html

# Answer questions:
1. Core Values & Identity
2. Color Direction  
3. Typography Character
4. Layout & Structure
5. Interaction & Motion

# Export tokens as:
- JSON (for processing)
- CSS (for Bricks)
```

#### Automated Generation Method
```python
# design-token-generator.py configuration
config = {
    "name": "Project Name",
    "slug": "project-slug",
    "description": "Project description",
    "tokens": {
        "colors": {
            "primary": "#HEX",
            "secondary": "#HEX",
            "accent": "#HEX"
        },
        "typography": {
            "font-heading": "Font Name",
            "font-body": "Font Name"
        },
        "spacing": {
            "xs": "0.5rem",
            "sm": "1rem",
            "md": "1.5rem"
        }
    }
}

# Run generator
python3 design-system/workflows/design-token-generator.py
```

### 2.3 Create Multiple Theme Variations

#### Generate 3 Distinct Themes
```python
# theme-variations-generator.py
themes = [
    {
        "name": "Heritage Classic",
        "style": "traditional",
        "colors": "deep-warm",
        "typography": "serif",
        "mood": "authoritative"
    },
    {
        "name": "Modern Minimal",
        "style": "contemporary",
        "colors": "monochrome",
        "typography": "sans-serif",
        "mood": "professional"
    },
    {
        "name": "Community Warm",
        "style": "organic",
        "colors": "earth-tones",
        "typography": "rounded",
        "mood": "friendly"
    }
]

# Generate all variations
for theme in themes:
    generate_theme(theme)
```

---

## 3. Theme Setup Phase

### 3.1 Generate Complete Child Theme

#### Run Theme Generator
```bash
cd design-system/workflows
python3 bricks-theme-generator.py --config theme-config.json
```

#### Generated Files Structure
```
bricks-[project-name]/
├── style.css              # Complete design system CSS
├── functions.php          # Theme functionality
├── theme-setup.php        # Admin configuration
├── demo-template.php      # Demo page template
├── /assets
│   ├── /css
│   ├── /js
│   └── /images
├── /templates
├── /elements
└── README.md
```

### 3.2 Install Generated Theme

#### Installation Steps
```bash
# 1. Copy to WordPress
cp -r design-system/outputs/bricks-[project] /wp-content/themes/

# 2. Activate in WordPress Admin
Appearance → Themes → Activate

# 3. Theme will show activation notice
"Theme activated! Visit Theme Demo for setup"
```

### 3.3 Configure Theme in WordPress

#### Access Theme Demo Panel
```
Appearance → Theme Demo

Features available:
- [ ] One-click demo page creation
- [ ] Shortcode library
- [ ] Widget area list
- [ ] CSS class documentation
```

#### Create Demo Page
1. Click "Create Demo Page" button
2. Page automatically generated with all components
3. View to verify styling

### 3.4 Import Bricks Theme Style

#### Import JSON Configuration
```bash
# 1. Go to Bricks → Settings → Theme Styles
# 2. Click Import
# 3. Select: bricks-theme-style-[project].json
# 4. Set as Active Theme Style
```

#### Theme Style Contents
```json
{
  "label": "Project Theme Style",
  "settings": {
    "colors": {...},
    "typography": {...},
    "spacing": {...},
    "buttons": {...},
    "forms": {...},
    "header": {...},
    "footer": {...}
  }
}
```

### 3.5 Setup Google Fonts

#### Method 1: Theme Functions
```php
// Already included in generated functions.php
add_action('wp_enqueue_scripts', function() {
    wp_enqueue_style('theme-fonts', 
        'https://fonts.googleapis.com/css2?family=...'
    );
});
```

#### Method 2: Bricks Settings
```
Bricks → Settings → Custom Fonts
Add Google Fonts URL
```

---

## 4. Page Generation Phase

### 4.1 Create Page Templates

#### Homepage Template Structure
```json
{
  "content": [
    {
      "id": "header",
      "name": "section",
      "settings": {
        // Header configuration
      }
    },
    {
      "id": "hero",
      "name": "section",
      "settings": {
        // Hero section
      }
    },
    {
      "id": "features",
      "name": "section",
      "settings": {
        // Features grid
      }
    }
  ]
}
```

### 4.2 Page Template Generator

#### Create Generator Script
```python
# page-template-generator.py
class PageTemplateGenerator:
    def __init__(self, config):
        self.config = config
        
    def generate_homepage(self):
        return {
            "content": [
                self.create_header(),
                self.create_hero(),
                self.create_features(),
                self.create_testimonials(),
                self.create_cta(),
                self.create_footer()
            ]
        }
    
    def create_header(self):
        return {
            "id": "header",
            "name": "section",
            "settings": {
                "_background": {"color": self.config["colors"]["primary"]},
                # ... more settings
            }
        }
```

### 4.3 Common Page Templates

#### Generate Standard Pages
```python
pages = [
    "homepage",
    "about",
    "services",
    "contact",
    "blog",
    "portfolio"
]

for page in pages:
    template = generate_page_template(page)
    save_template(f"{page}-template.json")
```

### 4.4 Import Pages to Bricks

#### Import Process
```bash
# 1. Create new page in WordPress
# 2. Edit with Bricks
# 3. Import template:
#    - Copy JSON content
#    - Paste in Bricks (Ctrl+V)
#    OR
#    - Templates → Import → Select JSON
```

#### Batch Import Script
```javascript
// batch-import.js for Bricks
const templates = [
    'homepage-template.json',
    'about-template.json',
    'services-template.json'
];

templates.forEach(template => {
    createPage(template);
});
```

### 4.5 Content Population

#### Replace Placeholders
```python
# content-replacer.py
replacements = {
    "{{site_title}}": "Your Site Name",
    "{{hero_heading}}": "Your Main Message",
    "{{cta_text}}": "Get Started",
    "{{contact_email}}": "info@example.com"
}

def replace_content(template, replacements):
    for key, value in replacements.items():
        template = template.replace(key, value)
    return template
```

---

## 5. Automation Scripts

### 5.1 Complete Project Generator

#### Master Generator Script
```python
# generate-project.py
import os
import json
from datetime import datetime

class ProjectGenerator:
    def __init__(self, project_name, brand_config):
        self.project_name = project_name
        self.brand_config = brand_config
        self.timestamp = datetime.now()
        
    def generate_all(self):
        """Generate complete project"""
        
        print(f"🚀 Generating {self.project_name}...")
        
        # 1. Generate design tokens
        self.generate_tokens()
        
        # 2. Generate theme files
        self.generate_theme()
        
        # 3. Generate Bricks style
        self.generate_bricks_style()
        
        # 4. Generate page templates
        self.generate_pages()
        
        # 5. Generate documentation
        self.generate_docs()
        
        print("✅ Project generation complete!")
        
    def generate_tokens(self):
        """Generate design tokens from brand config"""
        tokens = {
            "colors": self.brand_config["colors"],
            "typography": self.brand_config["typography"],
            "spacing": self.calculate_spacing(),
            "borders": self.generate_borders(),
            "shadows": self.generate_shadows()
        }
        
        # Save tokens
        with open(f"outputs/{self.project_name}/tokens.json", "w") as f:
            json.dump(tokens, f, indent=2)
            
    def generate_theme(self):
        """Generate WordPress child theme"""
        theme_files = {
            "style.css": self.generate_style_css(),
            "functions.php": self.generate_functions_php(),
            "theme-setup.php": self.generate_theme_setup(),
            "demo-template.php": self.generate_demo_template()
        }
        
        for filename, content in theme_files.items():
            path = f"outputs/{self.project_name}/theme/{filename}"
            with open(path, "w") as f:
                f.write(content)
                
    def generate_pages(self):
        """Generate page templates"""
        pages = ["homepage", "about", "services", "contact"]
        
        for page in pages:
            template = self.create_page_template(page)
            path = f"outputs/{self.project_name}/pages/{page}.json"
            with open(path, "w") as f:
                json.dump(template, f, indent=2)
```

### 5.2 Quick Start Command

#### One-Line Project Generation
```bash
# Create complete project with single command
python3 generate-project.py \
  --name "ClientName" \
  --style "modern" \
  --colors "#1E3A2F,#C9A961,#F7F3ED" \
  --fonts "Crimson Text,Inter" \
  --pages "home,about,services,contact"
```

### 5.3 Import Automation

#### WordPress CLI Integration
```bash
# wp-cli commands for automation
wp theme install outputs/bricks-project --activate
wp post create --post_type=page --post_title="Home" --post_status=publish
wp bricks import-template homepage-template.json --page=home
```

---

## 📋 Complete Workflow Checklist

### Phase 1: Setup ✓
- [ ] Install WordPress & Bricks
- [ ] Create project structure
- [ ] Configure Bricks settings

### Phase 2: Design ✓
- [ ] Analyze brand materials
- [ ] Run design wizard
- [ ] Generate design tokens
- [ ] Create theme variations

### Phase 3: Theme ✓
- [ ] Generate child theme files
- [ ] Install and activate theme
- [ ] Import Bricks theme style
- [ ] Configure Google Fonts
- [ ] Create demo page

### Phase 4: Pages ✓
- [ ] Generate page templates
- [ ] Import to Bricks
- [ ] Replace placeholder content
- [ ] Add actual images
- [ ] Configure navigation

### Phase 5: Launch ✓
- [ ] Test all pages
- [ ] Optimize performance
- [ ] Set up caching
- [ ] Deploy to production

---

## 🎯 Quick Reference

### File Locations
```
/design-system/workflows/        # Generators and wizards
/design-system/outputs/          # Generated themes
/wp-content/themes/              # WordPress themes
/design-system/templates/        # Page templates
```

### Key Commands
```bash
# Generate tokens
python3 design-token-generator.py

# Generate theme
python3 bricks-theme-generator.py

# Generate pages
python3 page-template-generator.py

# Complete generation
python3 generate-project.py --name "Project"
```

### Support Files
- `brand-analysis-template.md` - Brand documentation
- `interactive-design-wizard.html` - Visual token generator
- `theme-config.json` - Theme configuration
- `page-templates/*.json` - Page structures

---

## 🚀 Next Steps

1. **Customize generators** for your specific needs
2. **Create component library** for reusable elements
3. **Build template variations** for different industries
4. **Add e-commerce support** if needed
5. **Integrate with CI/CD** for automated deployment

This playbook provides a complete, repeatable process for creating professional Bricks websites from brand analysis to finished product!