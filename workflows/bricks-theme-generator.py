#!/usr/bin/env python3

"""
Bricks Theme Generator
Automatically creates complete Bricks child themes with all necessary files
"""

import os
import json
import shutil
from datetime import datetime
from pathlib import Path

class BricksThemeGenerator:
    def __init__(self, theme_config):
        self.config = theme_config
        self.theme_slug = self.config.get('slug', 'bricks-custom')
        self.theme_name = self.config.get('name', 'Custom Theme')
        self.output_dir = f"../outputs/{self.theme_slug}"
        
    def create_theme_structure(self):
        """Create the complete theme directory structure"""
        dirs = [
            self.output_dir,
            f"{self.output_dir}/assets",
            f"{self.output_dir}/assets/css",
            f"{self.output_dir}/assets/js",
            f"{self.output_dir}/assets/images",
            f"{self.output_dir}/elements",
            f"{self.output_dir}/templates",
            f"{self.output_dir}/inc"
        ]
        
        for dir_path in dirs:
            os.makedirs(dir_path, exist_ok=True)
            
    def generate_style_css(self):
        """Generate the main style.css with all design tokens and components"""
        
        tokens = self.config.get('tokens', {})
        components = self.config.get('components', {})
        
        style_content = f"""/*
 Theme Name:   {self.theme_name}
 Theme URI:    {self.config.get('uri', '')}
 Description:  {self.config.get('description', 'Custom Bricks child theme')}
 Author:       {self.config.get('author', 'Design System Generator')}
 Author URI:   {self.config.get('author_uri', '')}
 Template:     bricks
 Version:      1.0.0
 Text Domain:  {self.theme_slug}
 Generated:    {datetime.now().strftime('%Y-%m-%d')}
*/

/* ========================================
   DESIGN TOKENS
   ======================================== */

:root {{
"""
        
        # Add color tokens
        if 'colors' in tokens:
            style_content += "  /* Colors */\n"
            for key, value in tokens['colors'].items():
                style_content += f"  --{key}: {value};\n"
            style_content += "\n"
            
        # Add typography tokens
        if 'typography' in tokens:
            style_content += "  /* Typography */\n"
            for key, value in tokens['typography'].items():
                style_content += f"  --{key}: {value};\n"
            style_content += "\n"
            
        # Add spacing tokens
        if 'spacing' in tokens:
            style_content += "  /* Spacing */\n"
            for key, value in tokens['spacing'].items():
                style_content += f"  --space-{key}: {value};\n"
            style_content += "\n"
            
        # Add other tokens
        for category in ['borders', 'shadows', 'animation']:
            if category in tokens:
                style_content += f"  /* {category.title()} */\n"
                for key, value in tokens[category].items():
                    style_content += f"  --{key}: {value};\n"
                style_content += "\n"
                
        style_content += "}\n\n"
        
        # Add base styles
        style_content += """/* ========================================
   BASE STYLES
   ======================================== */

body {
  font-family: var(--font-body);
  font-size: var(--text-base, 1rem);
  line-height: 1.6;
  color: var(--text-primary);
  background: var(--background);
}

h1, h2, h3, h4, h5, h6 {
  font-family: var(--font-heading);
  font-weight: var(--font-weight-heading, 700);
  line-height: 1.3;
  color: var(--heading-color, var(--text-primary));
  margin-bottom: var(--space-md);
}

"""
        
        # Add component styles
        if components:
            style_content += "/* ========================================\n"
            style_content += "   COMPONENTS\n"
            style_content += "   ======================================== */\n\n"
            
            for component_name, component_styles in components.items():
                style_content += f"/* {component_name.title()} */\n"
                style_content += component_styles + "\n\n"
                
        # Add responsive styles
        style_content += """/* ========================================
   RESPONSIVE
   ======================================== */

@media (max-width: 768px) {
  :root {
    --text-base: 1rem;
    --space-md: 1rem;
  }
}

@media (max-width: 480px) {
  :root {
    --text-base: 0.875rem;
    --space-sm: 0.5rem;
  }
}
"""
        
        # Write style.css
        with open(f"{self.output_dir}/style.css", "w") as f:
            f.write(style_content)
            
    def generate_functions_php(self):
        """Generate functions.php with all theme functionality"""
        
        functions_content = f"""<?php
/**
 * {self.theme_name} Functions
 * Auto-generated theme functionality
 */

// Enqueue styles
add_action('wp_enqueue_scripts', function() {{
    if (!bricks_is_builder_main()) {{
        wp_enqueue_style('bricks-child', get_stylesheet_uri(), ['bricks-frontend'], filemtime(get_stylesheet_directory() . '/style.css'));
        
        // Add Google Fonts if configured
        {self._generate_font_enqueue()}
    }}
}});

// Include theme setup helper
if (file_exists(get_stylesheet_directory() . '/theme-setup.php')) {{
    require_once get_stylesheet_directory() . '/theme-setup.php';
}}

// Register color palette for Bricks
add_filter('bricks/builder/colors', function($colors) {{
    $theme_colors = {self._generate_color_palette()};
    return array_merge($colors, $theme_colors);
}});

// Register Widget Areas
add_action('widgets_init', function() {{
    // Primary Sidebar
    register_sidebar([
        'name' => '{self.theme_name} Sidebar',
        'id' => '{self.theme_slug}-sidebar',
        'description' => 'Main sidebar widget area',
        'before_widget' => '<div class="widget %2$s">',
        'after_widget' => '</div>',
        'before_title' => '<h3 class="widget-title">',
        'after_title' => '</h3>',
    ]);
    
    // Footer Widgets
    for ($i = 1; $i <= 4; $i++) {{
        register_sidebar([
            'name' => '{self.theme_name} Footer ' . $i,
            'id' => '{self.theme_slug}-footer-' . $i,
            'description' => 'Footer widget area ' . $i,
            'before_widget' => '<div class="footer-widget %2$s">',
            'after_widget' => '</div>',
            'before_title' => '<h4 class="widget-title">',
            'after_title' => '</h4>',
        ]);
    }}
}});

// Register Shortcodes
{self._generate_shortcodes()}

// Add custom template categories
add_filter('bricks/templates/categories', function($categories) {{
    $categories[] = ['slug' => '{self.theme_slug}-headers', 'label' => '{self.theme_name} Headers'];
    $categories[] = ['slug' => '{self.theme_slug}-content', 'label' => '{self.theme_name} Content'];
    $categories[] = ['slug' => '{self.theme_slug}-footers', 'label' => '{self.theme_name} Footers'];
    return $categories;
}});

// Initialize theme
add_action('after_setup_theme', function() {{
    add_theme_support('post-thumbnails');
    add_theme_support('title-tag');
    add_theme_support('html5', ['search-form', 'comment-form', 'comment-list', 'gallery', 'caption']);
    
    // Register nav menus
    register_nav_menus([
        '{self.theme_slug}-primary' => '{self.theme_name} Primary Menu',
        '{self.theme_slug}-footer' => '{self.theme_name} Footer Menu',
    ]);
}});

// Custom body classes
add_filter('body_class', function($classes) {{
    $classes[] = '{self.theme_slug}-theme';
    return $classes;
}});
"""
        
        with open(f"{self.output_dir}/functions.php", "w") as f:
            f.write(functions_content)
            
    def generate_demo_template(self):
        """Generate demo-template.php for showcasing theme elements"""
        
        demo_content = f"""<?php
/**
 * Template Name: {self.theme_name} Demo
 * Description: Showcases all theme elements
 */

get_header();
?>

<div class="{self.theme_slug}-demo-page">
    
    <!-- Hero Section -->
    <section class="{self.theme_slug}-hero">
        <div class="hero-content">
            <h1>{self.theme_name} Demo Page</h1>
            <p>Explore all the theme components and features below</p>
        </div>
    </section>
    
    <div class="container">
        
        <!-- Components Demo -->
        <section class="demo-section">
            <h2>Components</h2>
            
            <!-- Buttons -->
            <div class="demo-buttons">
                <button class="{self.theme_slug}-button primary">Primary Button</button>
                <button class="{self.theme_slug}-button secondary">Secondary Button</button>
                <button class="{self.theme_slug}-button outline">Outline Button</button>
            </div>
            
            <!-- Cards -->
            <div class="demo-cards">
                <div class="{self.theme_slug}-card">
                    <h3>Card Title</h3>
                    <p>This is a demo card component with sample content.</p>
                    <a href="#" class="{self.theme_slug}-link">Learn More →</a>
                </div>
            </div>
            
            <!-- Add more component demos based on theme config -->
            {self._generate_component_demos()}
            
        </section>
        
        <!-- Color Palette -->
        <section class="demo-section">
            <h2>Color Palette</h2>
            <div class="color-grid">
                {self._generate_color_swatches()}
            </div>
        </section>
        
        <!-- Typography -->
        <section class="demo-section">
            <h2>Typography</h2>
            <div class="typography-samples">
                <h1>Heading 1</h1>
                <h2>Heading 2</h2>
                <h3>Heading 3</h3>
                <h4>Heading 4</h4>
                <h5>Heading 5</h5>
                <h6>Heading 6</h6>
                <p>Body text paragraph with <strong>bold</strong> and <em>italic</em> text.</p>
            </div>
        </section>
        
        <!-- Shortcodes -->
        <section class="demo-section">
            <h2>Available Shortcodes</h2>
            <?php
            // Display available shortcodes dynamically
            echo do_shortcode('[{$self.theme_slug}_demo_shortcodes]');
            ?>
        </section>
        
    </div>
</div>

<?php get_footer(); ?>
"""
        
        with open(f"{self.output_dir}/demo-template.php", "w") as f:
            f.write(demo_content)
            
    def generate_theme_setup(self):
        """Generate theme-setup.php for easy theme configuration"""
        
        setup_content = f"""<?php
/**
 * {self.theme_name} Setup & Demo Content
 * This file helps users quickly see and understand theme elements
 */

// Add admin menu for theme demo
add_action('admin_menu', function() {{
    add_theme_page(
        '{self.theme_name} Demo',
        'Theme Demo',
        'edit_theme_options',
        '{self.theme_slug}-demo',
        '{self.theme_slug}_demo_page'
    );
}});

// Demo page in admin
function {self.theme_slug}_demo_page() {{
    ?>
    <div class="wrap">
        <h1>{self.theme_name} Demo & Documentation</h1>
        
        <div class="theme-demo-container" style="background: white; padding: 20px; margin: 20px 0; border-radius: 8px;">
            
            <h2>🚀 Quick Start Guide</h2>
            
            <h3>Step 1: Create Demo Page</h3>
            <p>Click below to automatically create a page showcasing all theme elements:</p>
            <form method="post" action="">
                <?php wp_nonce_field('create_demo_page', 'demo_nonce'); ?>
                <button type="submit" name="create_demo" class="button button-primary button-hero">
                    Create Demo Page
                </button>
            </form>
            
            <?php if (isset($_POST['create_demo']) && wp_verify_nonce($_POST['demo_nonce'], 'create_demo_page')) {{
                {self.theme_slug}_create_demo_page();
            }} ?>
            
            <hr style="margin: 30px 0;">
            
            <h3>Step 2: Available Shortcodes</h3>
            <div class="shortcodes-list">
                {self._generate_shortcode_docs()}
            </div>
            
            <hr style="margin: 30px 0;">
            
            <h3>Step 3: CSS Classes for Bricks</h3>
            <p>Apply these classes to any element in Bricks Builder:</p>
            <ul>
                <li><code>{self.theme_slug}-button</code> - Styled button</li>
                <li><code>{self.theme_slug}-card</code> - Card container</li>
                <li><code>{self.theme_slug}-hero</code> - Hero section</li>
                <li><code>{self.theme_slug}-grid</code> - Grid layout</li>
            </ul>
            
            <hr style="margin: 30px 0;">
            
            <h3>Step 4: Widget Areas</h3>
            <p>Configure widgets in <a href="<?php echo admin_url('widgets.php'); ?>">Appearance → Widgets</a>:</p>
            <ul>
                <li>{self.theme_name} Sidebar</li>
                <li>{self.theme_name} Footer 1-4</li>
            </ul>
            
        </div>
        
        <div class="theme-info" style="background: #f0f8ff; padding: 20px; border-radius: 8px;">
            <h3>📋 Theme Information</h3>
            <ul>
                <li><strong>Theme Name:</strong> {self.theme_name}</li>
                <li><strong>Version:</strong> 1.0.0</li>
                <li><strong>Parent Theme:</strong> Bricks</li>
                <li><strong>Text Domain:</strong> {self.theme_slug}</li>
            </ul>
        </div>
        
    </div>
    <?php
}}

// Function to create demo page
function {self.theme_slug}_create_demo_page() {{
    $demo_page = [
        'post_title'    => '{self.theme_name} Demo',
        'post_content'  => {self.theme_slug}_generate_demo_content(),
        'post_status'   => 'publish',
        'post_type'     => 'page',
        'page_template' => 'demo-template.php'
    ];
    
    $page_id = wp_insert_post($demo_page);
    
    if ($page_id) {{
        echo '<div class="notice notice-success"><p>✅ Demo page created! <a href="' . get_permalink($page_id) . '" target="_blank">View Demo Page</a></p></div>';
    }}
}}

// Generate demo content
function {self.theme_slug}_generate_demo_content() {{
    return '
<!-- This page demonstrates all theme components -->

<h2>Welcome to {self.theme_name}</h2>
<p>This demo page showcases all the theme elements and components.</p>

<!-- Add your shortcodes here -->
{self._generate_demo_shortcodes()}
';
}}

// Add activation notice
add_action('admin_notices', function() {{
    if (get_option('{self.theme_slug}_activated')) {{
        ?>
        <div class="notice notice-success is-dismissible">
            <p><strong>🎉 {self.theme_name} Activated!</strong></p>
            <p>Visit <a href="<?php echo admin_url('themes.php?page={self.theme_slug}-demo'); ?>">Theme Demo</a> to see all features.</p>
        </div>
        <?php
        delete_option('{self.theme_slug}_activated');
    }}
}});

// Set flag on theme activation
add_action('after_switch_theme', function() {{
    add_option('{self.theme_slug}_activated', true);
}});
"""
        
        with open(f"{self.output_dir}/theme-setup.php", "w") as f:
            f.write(setup_content)
            
    def generate_readme(self):
        """Generate README.md with theme documentation"""
        
        readme_content = f"""# {self.theme_name}

## Description
{self.config.get('description', 'Custom Bricks child theme with unique design system')}

## Installation

1. Upload the `{self.theme_slug}` folder to `/wp-content/themes/`
2. Activate the theme in WordPress Admin → Appearance → Themes
3. Visit Appearance → Theme Demo to see all features

## Features

### Design Tokens
- Custom color palette
- Typography system
- Spacing scale
- Component styles

### Components
- Buttons
- Cards
- Navigation
- Hero sections
- Grids
- Forms

### Shortcodes
{self._generate_shortcode_list()}

### Widget Areas
- {self.theme_name} Sidebar
- {self.theme_name} Footer (4 areas)

### CSS Classes for Bricks
- `{self.theme_slug}-button` - Styled buttons
- `{self.theme_slug}-card` - Card components
- `{self.theme_slug}-hero` - Hero sections
- `{self.theme_slug}-grid` - Grid layouts

## Quick Start

1. After activation, go to **Appearance → Theme Demo**
2. Click "Create Demo Page" to see all elements
3. Use shortcodes in any page or post
4. Apply CSS classes in Bricks Builder

## Customization

### Colors
Edit CSS variables in `style.css`:
```css
:root {{
  --primary: [your-color];
  --secondary: [your-color];
}}
```

### Typography
Modify font families in `functions.php`

### Components
Add new components as shortcodes in `functions.php`

## Support

For questions or issues, please refer to the Theme Demo page in WordPress admin.

---
Generated on {datetime.now().strftime('%Y-%m-%d')}
"""
        
        with open(f"{self.output_dir}/README.md", "w") as f:
            f.write(readme_content)
            
    def _generate_font_enqueue(self):
        """Generate Google Fonts enqueue code"""
        fonts = self.config.get('google_fonts', [])
        if fonts:
            fonts_url = "https://fonts.googleapis.com/css2?family=" + "&family=".join(fonts) + "&display=swap"
            return f"wp_enqueue_style('google-fonts', '{fonts_url}', [], null);"
        return "// No Google Fonts configured"
        
    def _generate_color_palette(self):
        """Generate color palette array for Bricks"""
        colors = self.config.get('tokens', {}).get('colors', {})
        palette = "[\n"
        for name, hex_value in colors.items():
            readable_name = name.replace('-', ' ').title()
            palette += f"        ['name' => '{readable_name}', 'hex' => '{hex_value}'],\n"
        palette += "    ]"
        return palette
        
    def _generate_shortcodes(self):
        """Generate shortcode registration code"""
        shortcodes = self.config.get('shortcodes', [])
        code = ""
        
        # Add default shortcodes
        code += f"""
// Demo shortcode
add_shortcode('{self.theme_slug}_demo', function($atts) {{
    $atts = shortcode_atts([
        'type' => 'button'
    ], $atts);
    
    return '<div class="{self.theme_slug}-demo-' . esc_attr($atts['type']) . '">Demo Content</div>';
}});
"""
        
        # Add custom shortcodes from config
        for shortcode in shortcodes:
            code += f"""
add_shortcode('{shortcode['name']}', function($atts, $content = null) {{
    // {shortcode.get('description', 'Custom shortcode')}
    $atts = shortcode_atts({json.dumps(shortcode.get('defaults', {}))}, $atts);
    
    ob_start();
    ?>
    {shortcode.get('template', '<div>Shortcode output</div>')}
    <?php
    return ob_get_clean();
}});
"""
        
        return code
        
    def _generate_component_demos(self):
        """Generate HTML for component demonstrations"""
        return "<!-- Additional component demos will be added here -->"
        
    def _generate_color_swatches(self):
        """Generate color swatch HTML"""
        colors = self.config.get('tokens', {}).get('colors', {})
        swatches = ""
        for name, value in colors.items():
            swatches += f"""
                <div class="color-swatch" style="background: {value}; padding: 20px; border-radius: 8px;">
                    <span style="color: white; text-shadow: 0 1px 2px rgba(0,0,0,0.5);">{name}</span>
                    <code style="display: block; margin-top: 5px;">{value}</code>
                </div>
            """
        return swatches
        
    def _generate_shortcode_docs(self):
        """Generate shortcode documentation HTML"""
        return """
                <div style="background: #f5f5f5; padding: 15px; border-radius: 4px; margin: 15px 0;">
                    <h4>Button Shortcode:</h4>
                    <code>[theme_button text="Click Me" type="primary"]</code>
                </div>
                <div style="background: #f5f5f5; padding: 15px; border-radius: 4px; margin: 15px 0;">
                    <h4>Card Shortcode:</h4>
                    <code>[theme_card title="Title"]Content here[/theme_card]</code>
                </div>
        """
        
    def _generate_demo_shortcodes(self):
        """Generate demo shortcode usage"""
        return f"[{self.theme_slug}_demo type='button']"
        
    def _generate_shortcode_list(self):
        """Generate shortcode list for README"""
        return """
- `[theme_button]` - Styled buttons
- `[theme_card]` - Card components
- `[theme_hero]` - Hero sections
- `[theme_grid]` - Grid layouts
"""
        
    def generate_all_files(self):
        """Generate all theme files"""
        print(f"🎨 Generating {self.theme_name}...")
        
        self.create_theme_structure()
        self.generate_style_css()
        self.generate_functions_php()
        self.generate_demo_template()
        self.generate_theme_setup()
        self.generate_readme()
        
        print(f"✅ Theme generated at: {self.output_dir}")
        print(f"📋 Next steps:")
        print(f"   1. Copy {self.output_dir} to WordPress themes directory")
        print(f"   2. Activate the theme")
        print(f"   3. Visit Appearance → Theme Demo")
        

# Example usage
if __name__ == "__main__":
    
    # Example configuration for different theme styles
    configs = [
        {
            "name": "Modern Minimal",
            "slug": "bricks-modern",
            "description": "Clean, minimalist design with focus on typography",
            "tokens": {
                "colors": {
                    "primary": "#000000",
                    "secondary": "#666666",
                    "accent": "#0066FF",
                    "background": "#FFFFFF",
                    "text-primary": "#000000"
                },
                "typography": {
                    "font-heading": "'Inter', sans-serif",
                    "font-body": "'Inter', sans-serif",
                    "text-base": "1rem"
                },
                "spacing": {
                    "xs": "0.5rem",
                    "sm": "1rem",
                    "md": "1.5rem",
                    "lg": "2rem",
                    "xl": "3rem"
                }
            },
            "google_fonts": ["Inter:wght@400;600;700;900"],
            "shortcodes": [
                {
                    "name": "modern_button",
                    "description": "Modern button component",
                    "defaults": {"text": "Click Me", "type": "primary"},
                    "template": '<button class="modern-button <?php echo esc_attr($atts["type"]); ?>"><?php echo esc_html($atts["text"]); ?></button>'
                }
            ]
        },
        {
            "name": "Warm Community",
            "slug": "bricks-community",
            "description": "Friendly, warm design for community-focused sites",
            "tokens": {
                "colors": {
                    "primary": "#FF6B35",
                    "secondary": "#87A878",
                    "accent": "#FFB49A",
                    "background": "#FFF8F0",
                    "text-primary": "#6F4E37"
                },
                "typography": {
                    "font-heading": "'Quicksand', sans-serif",
                    "font-body": "'Nunito', sans-serif",
                    "text-base": "1.125rem"
                },
                "spacing": {
                    "xs": "0.75rem",
                    "sm": "1.25rem",
                    "md": "2rem",
                    "lg": "3rem",
                    "xl": "4rem"
                }
            },
            "google_fonts": ["Quicksand:wght@400;600;700", "Nunito:wght@400;600;700"],
            "shortcodes": []
        }
    ]
    
    # Generate themes
    for config in configs:
        generator = BricksThemeGenerator(config)
        generator.generate_all_files()
        print("---")