# 🎨 Design Playbook for Bricks Builder

A comprehensive design system framework and workflow generator for creating professional WordPress websites with Bricks Builder. Generate complete design systems, child themes, and page templates from brand analysis to finished product.

## 🚀 Features

- **Interactive Design Wizard** - Visual browser-based tool for generating design tokens
- **Complete Theme Generator** - Creates WordPress child themes with all necessary files
- **Design Token System** - Comprehensive color, typography, spacing, and animation tokens
- **Page Template Builder** - Generates Bricks-compatible JSON templates for common pages
- **Multiple Theme Variations** - Create distinct theme personalities from a single brand
- **Automated Workflow** - From brand analysis to finished website in minutes

## 📋 Prerequisites

- WordPress installed
- Bricks Builder plugin (license required - get it at [bricksbuilder.io](https://bricksbuilder.io))
- Python 3.x
- Modern web browser
- Text editor (VS Code recommended)

## 🎯 Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/gbechtold/DesignPlaybook.git
cd DesignPlaybook
```

### 2. Run the Master Generator

```bash
cd workflows
python3 master-project-generator.py
```

The generator will prompt you for:
- Bricks license key (optional - can be added later in WordPress)
- Project name and details
- Brand colors
- Design style preference
- Pages to generate

### 3. Install Generated Theme

```bash
# Copy theme to WordPress
cp -r outputs/[your-project]/theme /path/to/wp-content/themes/bricks-[your-project]

# Activate in WordPress Admin
# Appearance → Themes → Activate
```

### 4. Import Bricks Style

1. Go to Bricks → Settings → Theme Styles
2. Click Import
3. Select `outputs/[your-project]/bricks-styles/theme-style.json`
4. Set as Active Theme Style

## 📁 Project Structure

```
DesignPlaybook/
├── workflows/                      # Generator scripts and tools
│   ├── master-project-generator.py # All-in-one generator
│   ├── interactive-design-wizard.html # Visual token creator
│   ├── design-token-generator.py   # Token generation script
│   ├── bricks-theme-generator.py   # Theme generator
│   └── brand-analysis-template.md  # Brand documentation template
├── documentation/                   # Guides and documentation
│   ├── pattern-library.md         # Component patterns
│   └── bricks-integration-guide.md # Bricks specific guide
├── outputs/                        # Generated projects (gitignored)
├── templates/                      # Template files
├── COMPLETE-PLAYBOOK.md           # Full workflow documentation
├── PLAYBOOK-FILE-CHECKLIST.md     # Required files list
└── README.md                       # This file
```

## 🛠️ Available Tools

### Interactive Design Wizard
```bash
# Open in browser
open workflows/interactive-design-wizard.html
```
Visual tool for creating design tokens with real-time preview.

### Design Token Generator
```bash
python3 workflows/design-token-generator.py
```
Generates design tokens from configuration files.

### Theme Generator
```bash
python3 workflows/bricks-theme-generator.py --config theme-config.json
```
Creates complete WordPress child themes.

## 🎨 Design System Components

### Colors
- Primary, secondary, and accent colors
- Automatic shade generation
- Semantic colors (success, warning, error)
- Background and border colors

### Typography
- Heading and body font families
- Responsive font scale (xs to 5xl)
- Font weights and line heights
- Support for Google Fonts

### Spacing
- Consistent spacing scale
- Golden ratio based system
- Responsive spacing values

### Components
- Buttons with hover states
- Cards with shadows
- Form elements
- Navigation styles
- Hero sections
- Gallery grids

## 📝 Workflow Phases

### 1. Setup Phase
- Install WordPress & Bricks
- Configure environment
- Create project structure

### 2. Design Generation Phase
- Analyze brand materials
- Run design wizard
- Generate design tokens
- Create theme variations

### 3. Theme Setup Phase
- Generate child theme files
- Install and activate theme
- Import Bricks styles
- Configure Google Fonts

### 4. Page Generation Phase
- Create page templates
- Import to Bricks
- Replace placeholder content
- Add actual images

## 🔧 Configuration

### Project Configuration Example
```json
{
  "project": {
    "name": "My Project",
    "slug": "my-project",
    "description": "Custom Bricks website",
    "author": "Your Name"
  },
  "brand": {
    "primary_color": "#1E3A2F",
    "secondary_color": "#C9A961",
    "accent_color": "#F7F3ED",
    "text_color": "#2C2C2C",
    "background_color": "#FFFFFF"
  },
  "design": {
    "style": "modern",
    "fonts": "sans-serif",
    "mood": "professional"
  },
  "pages": ["home", "about", "services", "contact"]
}
```

## 🎯 Generated Output

Each project generates:
- Complete WordPress child theme
- Design token files (JSON, CSS, SCSS)
- Bricks theme style JSON
- Page template JSONs
- Documentation and README
- Demo page with components

## 📚 Documentation

- **[Complete Playbook](COMPLETE-PLAYBOOK.md)** - Full workflow documentation
- **[File Checklist](PLAYBOOK-FILE-CHECKLIST.md)** - Required files and structure
- **[Pattern Library](documentation/pattern-library.md)** - Component patterns
- **[Bricks Integration](documentation/bricks-integration-guide.md)** - Bricks specific guide

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgments

- Built for [Bricks Builder](https://bricksbuilder.io) - The visual site builder for WordPress
- Inspired by modern design systems and workflows
- Community feedback and contributions

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/gbechtold/DesignPlaybook/issues)
- **Discussions**: [GitHub Discussions](https://github.com/gbechtold/DesignPlaybook/discussions)
- **Documentation**: See the [Complete Playbook](COMPLETE-PLAYBOOK.md)

## 🚦 Status

This project is actively maintained and regularly updated with new features and improvements.

---

**Note**: This is an independent project and is not officially affiliated with Bricks Builder. You need a valid Bricks Builder license to use the generated themes.

Made with ❤️ for the WordPress and Bricks Builder community