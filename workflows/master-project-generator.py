#!/usr/bin/env python3

"""
Master Project Generator for Bricks Builder
Generates complete design system, theme, and page templates from configuration
"""

import os
import json
import shutil
from datetime import datetime
from pathlib import Path
import argparse

class MasterProjectGenerator:
    def __init__(self, config_file=None):
        """Initialize with configuration file or interactive mode"""
        
        if config_file and os.path.exists(config_file):
            with open(config_file, 'r') as f:
                self.config = json.load(f)
        else:
            self.config = self.interactive_setup()
            
        self.project_slug = self.config['project']['slug']
        self.output_base = f"../outputs/{self.project_slug}"
        self.timestamp = datetime.now().strftime('%Y-%m-%d')
        
    def interactive_setup(self):
        """Interactive configuration wizard"""
        
        print("\n🎨 BRICKS PROJECT GENERATOR")
        print("=" * 50)
        
        # Check for Bricks license key (optional)
        print("\n🔑 BRICKS LICENSE (Optional)")
        print("Enter your Bricks Builder license key if you want to include it")
        print("(Press Enter to skip - you can add it later in WordPress)")
        bricks_license = input("Bricks License Key: ").strip()
        
        config = {
            "project": {},
            "brand": {},
            "design": {},
            "pages": [],
            "license": {}
        }
        
        if bricks_license:
            config["license"]["bricks_key"] = bricks_license
        
        # Project info
        print("\n📋 PROJECT INFORMATION")
        config["project"]["name"] = input("Project name: ") or "My Project"
        config["project"]["slug"] = input("Project slug (lowercase): ") or "my-project"
        config["project"]["description"] = input("Description: ") or "Custom Bricks website"
        config["project"]["author"] = input("Author: ") or "Design System Generator"
        
        # Brand colors
        print("\n🎨 BRAND COLORS (hex values)")
        config["brand"]["primary_color"] = input("Primary color (#xxx): ") or "#1E3A2F"
        config["brand"]["secondary_color"] = input("Secondary color: ") or "#C9A961"
        config["brand"]["accent_color"] = input("Accent color: ") or "#F7F3ED"
        config["brand"]["text_color"] = input("Text color: ") or "#2C2C2C"
        config["brand"]["background_color"] = input("Background: ") or "#FFFFFF"
        
        # Design style
        print("\n🎯 DESIGN STYLE")
        print("1. Classic/Traditional")
        print("2. Modern/Minimal")
        print("3. Warm/Community")
        style_choice = input("Choose style (1-3): ") or "1"
        
        styles = {
            "1": {"style": "classic", "fonts": "serif", "mood": "traditional"},
            "2": {"style": "modern", "fonts": "sans-serif", "mood": "minimal"},
            "3": {"style": "warm", "fonts": "rounded", "mood": "friendly"}
        }
        config["design"] = styles.get(style_choice, styles["1"])
        
        # Pages to generate
        print("\n📄 PAGES TO GENERATE")
        print("Enter page names separated by commas")
        print("(e.g., home, about, services, contact)")
        pages_input = input("Pages: ") or "home, about, services, contact"
        config["pages"] = [p.strip() for p in pages_input.split(",")]
        
        # Save configuration
        config_path = f"project-config-{config['project']['slug']}.json"
        with open(config_path, 'w') as f:
            json.dump(config, f, indent=2)
        print(f"\n✅ Configuration saved to {config_path}")
        
        return config
        
    def generate_all(self):
        """Generate complete project"""
        
        print(f"\n🚀 GENERATING PROJECT: {self.config['project']['name']}")
        print("=" * 50)
        
        # Create output directories
        self.create_directories()
        
        # Generate components
        print("\n📦 Generating components...")
        self.generate_design_tokens()
        self.generate_theme_files()
        self.generate_bricks_style()
        self.generate_page_templates()
        self.generate_documentation()
        
        print("\n✅ PROJECT GENERATION COMPLETE!")
        print(f"📁 Output location: {self.output_base}")
        self.print_next_steps()
        
    def create_directories(self):
        """Create project directory structure"""
        
        dirs = [
            f"{self.output_base}/theme",
            f"{self.output_base}/theme/assets/css",
            f"{self.output_base}/theme/assets/js",
            f"{self.output_base}/theme/assets/images",
            f"{self.output_base}/theme/templates",
            f"{self.output_base}/theme/elements",
            f"{self.output_base}/tokens",
            f"{self.output_base}/pages",
            f"{self.output_base}/documentation",
            f"{self.output_base}/bricks-styles"
        ]
        
        for dir_path in dirs:
            os.makedirs(dir_path, exist_ok=True)
            
        print(f"✓ Created project structure at {self.output_base}")
        
    def generate_design_tokens(self):
        """Generate design tokens from configuration"""
        
        tokens = {
            "meta": {
                "generated": self.timestamp,
                "project": self.config["project"]["name"],
                "version": "1.0.0"
            },
            "colors": self.generate_color_palette(),
            "typography": self.generate_typography(),
            "spacing": self.generate_spacing_scale(),
            "borders": self.generate_borders(),
            "shadows": self.generate_shadows(),
            "animation": self.generate_animations()
        }
        
        # Save as JSON
        json_path = f"{self.output_base}/tokens/design-tokens.json"
        with open(json_path, 'w') as f:
            json.dump(tokens, f, indent=2)
            
        # Generate CSS variables
        css_path = f"{self.output_base}/tokens/design-tokens.css"
        with open(css_path, 'w') as f:
            f.write(self.tokens_to_css(tokens))
            
        print("✓ Generated design tokens")
        
    def generate_color_palette(self):
        """Generate complete color palette from brand colors"""
        
        primary = self.config["brand"]["primary_color"]
        secondary = self.config["brand"]["secondary_color"]
        accent = self.config["brand"]["accent_color"]
        
        return {
            "primary": primary,
            "primary-light": self.lighten_color(primary, 20),
            "primary-dark": self.darken_color(primary, 20),
            "secondary": secondary,
            "secondary-light": self.lighten_color(secondary, 20),
            "secondary-dark": self.darken_color(secondary, 20),
            "accent": accent,
            "text-primary": self.config["brand"]["text_color"],
            "text-secondary": self.lighten_color(self.config["brand"]["text_color"], 30),
            "background": self.config["brand"]["background_color"],
            "background-alt": self.lighten_color(accent, 40),
            "border": self.lighten_color(self.config["brand"]["text_color"], 60),
            "success": "#4CAF50",
            "warning": "#FF9800",
            "error": "#F44336",
            "info": "#2196F3"
        }
        
    def generate_typography(self):
        """Generate typography system based on design style"""
        
        font_systems = {
            "serif": {
                "font-heading": "'Crimson Text', 'Playfair Display', Georgia, serif",
                "font-subheading": "'Libre Baskerville', Georgia, serif",
                "font-body": "'Lora', 'Merriweather', Georgia, serif",
                "font-mono": "'Courier New', monospace"
            },
            "sans-serif": {
                "font-heading": "'Inter', -apple-system, BlinkMacSystemFont, sans-serif",
                "font-body": "'Inter', -apple-system, BlinkMacSystemFont, sans-serif",
                "font-mono": "'JetBrains Mono', monospace"
            },
            "rounded": {
                "font-heading": "'Quicksand', 'Comfortaa', sans-serif",
                "font-body": "'Nunito', 'Source Sans Pro', sans-serif",
                "font-mono": "'Fira Code', monospace"
            }
        }
        
        fonts = font_systems.get(self.config["design"]["fonts"], font_systems["sans-serif"])
        
        return {
            **fonts,
            "font-size-xs": "0.75rem",
            "font-size-sm": "0.875rem",
            "font-size-base": "1rem",
            "font-size-lg": "1.25rem",
            "font-size-xl": "1.5rem",
            "font-size-2xl": "2rem",
            "font-size-3xl": "2.5rem",
            "font-size-4xl": "3rem",
            "font-size-5xl": "4rem",
            "font-weight-light": "300",
            "font-weight-normal": "400",
            "font-weight-medium": "500",
            "font-weight-semibold": "600",
            "font-weight-bold": "700",
            "line-height-tight": "1.25",
            "line-height-normal": "1.6",
            "line-height-relaxed": "1.75"
        }
        
    def generate_spacing_scale(self):
        """Generate spacing scale"""
        
        return {
            "0": "0",
            "xs": "0.25rem",
            "sm": "0.5rem",
            "md": "1rem",
            "lg": "1.5rem",
            "xl": "2rem",
            "2xl": "3rem",
            "3xl": "4rem",
            "4xl": "6rem",
            "5xl": "8rem"
        }
        
    def generate_borders(self):
        """Generate border tokens"""
        
        return {
            "radius-none": "0",
            "radius-sm": "0.25rem",
            "radius-md": "0.5rem",
            "radius-lg": "0.75rem",
            "radius-xl": "1rem",
            "radius-2xl": "1.5rem",
            "radius-full": "9999px",
            "width-thin": "1px",
            "width-medium": "2px",
            "width-thick": "4px"
        }
        
    def generate_shadows(self):
        """Generate shadow tokens"""
        
        return {
            "none": "none",
            "sm": "0 1px 3px rgba(0,0,0,0.12)",
            "md": "0 4px 6px rgba(0,0,0,0.16)",
            "lg": "0 10px 20px rgba(0,0,0,0.19)",
            "xl": "0 15px 35px rgba(0,0,0,0.25)",
            "inner": "inset 0 2px 4px rgba(0,0,0,0.06)"
        }
        
    def generate_animations(self):
        """Generate animation tokens"""
        
        return {
            "duration-fast": "150ms",
            "duration-normal": "300ms",
            "duration-slow": "500ms",
            "easing-linear": "linear",
            "easing-ease": "ease",
            "easing-ease-in": "ease-in",
            "easing-ease-out": "ease-out",
            "easing-ease-in-out": "ease-in-out"
        }
        
    def tokens_to_css(self, tokens):
        """Convert tokens to CSS variables"""
        
        css = ":root {\n"
        
        for category, values in tokens.items():
            if category == "meta":
                continue
                
            css += f"\n  /* {category.upper()} */\n"
            
            for key, value in values.items():
                css_var = f"--{category}-{key}" if category != "colors" else f"--{key}"
                css += f"  {css_var}: {value};\n"
                
        css += "}\n"
        return css
        
    def generate_theme_files(self):
        """Generate WordPress child theme files"""
        
        theme_name = f"Bricks {self.config['project']['name']}"
        theme_slug = f"bricks-{self.project_slug}"
        
        # Generate style.css
        self.generate_style_css(theme_name, theme_slug)
        
        # Generate functions.php
        self.generate_functions_php(theme_name, theme_slug)
        
        # Generate theme-setup.php
        self.generate_theme_setup_php(theme_slug)
        
        # Generate demo-template.php
        self.generate_demo_template_php(theme_slug)
        
        print("✓ Generated theme files")
        
    def generate_style_css(self, theme_name, theme_slug):
        """Generate main stylesheet"""
        
        content = f"""/*
 Theme Name:   {theme_name}
 Theme URI:    https://example.com
 Description:  {self.config['project']['description']}
 Author:       {self.config['project']['author']}
 Template:     bricks
 Version:      1.0.0
 Text Domain:  {theme_slug}
 Generated:    {self.timestamp}
*/

/* Import design tokens */
@import url('assets/css/design-tokens.css');

/* Base styles */
body {{
    font-family: var(--typography-font-body);
    font-size: var(--typography-font-size-base);
    line-height: var(--typography-line-height-normal);
    color: var(--text-primary);
    background: var(--background);
}}

h1, h2, h3, h4, h5, h6 {{
    font-family: var(--typography-font-heading);
    font-weight: var(--typography-font-weight-bold);
    line-height: var(--typography-line-height-tight);
    color: var(--primary);
}}

/* Components */
.{theme_slug}-button {{
    background: var(--primary);
    color: white;
    padding: var(--spacing-md) var(--spacing-xl);
    border: none;
    border-radius: var(--borders-radius-md);
    font-weight: var(--typography-font-weight-semibold);
    transition: all var(--animation-duration-normal) var(--animation-easing-ease);
    cursor: pointer;
}}

.{theme_slug}-button:hover {{
    background: var(--primary-dark);
    transform: translateY(-2px);
    box-shadow: var(--shadows-md);
}}

.{theme_slug}-card {{
    background: white;
    padding: var(--spacing-xl);
    border-radius: var(--borders-radius-lg);
    box-shadow: var(--shadows-sm);
    transition: all var(--animation-duration-normal) var(--animation-easing-ease);
}}

.{theme_slug}-card:hover {{
    transform: translateY(-4px);
    box-shadow: var(--shadows-lg);
}}

/* Responsive */
@media (max-width: 768px) {{
    body {{
        font-size: var(--typography-font-size-sm);
    }}
}}
"""
        
        with open(f"{self.output_base}/theme/style.css", 'w') as f:
            f.write(content)
            
    def generate_functions_php(self, theme_name, theme_slug):
        """Generate functions.php"""
        
        # Determine Google Fonts based on style
        font_urls = {
            "serif": "https://fonts.googleapis.com/css2?family=Crimson+Text:wght@400;600;700&family=Libre+Baskerville:wght@400;700&family=Lora:wght@400;600&display=swap",
            "sans-serif": "https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap",
            "rounded": "https://fonts.googleapis.com/css2?family=Quicksand:wght@400;600;700&family=Nunito:wght@400;600;700&display=swap"
        }
        
        font_url = font_urls.get(self.config["design"]["fonts"], font_urls["sans-serif"])
        
        content = f"""<?php
/**
 * {theme_name} Functions
 * Generated: {self.timestamp}
 */

// Enqueue styles
add_action('wp_enqueue_scripts', function() {{
    if (!bricks_is_builder_main()) {{
        wp_enqueue_style('bricks-child', get_stylesheet_uri(), ['bricks-frontend'], filemtime(get_stylesheet_directory() . '/style.css'));
        wp_enqueue_style('google-fonts', '{font_url}', [], null);
    }}
}});

// Include theme setup
if (file_exists(get_stylesheet_directory() . '/theme-setup.php')) {{
    require_once get_stylesheet_directory() . '/theme-setup.php';
}}

// Register color palette
add_filter('bricks/builder/colors', function($colors) {{
    $theme_colors = [
        ['name' => 'Primary', 'hex' => '{self.config["brand"]["primary_color"]}'],
        ['name' => 'Secondary', 'hex' => '{self.config["brand"]["secondary_color"]}'],
        ['name' => 'Accent', 'hex' => '{self.config["brand"]["accent_color"]}'],
        ['name' => 'Text', 'hex' => '{self.config["brand"]["text_color"]}'],
        ['name' => 'Background', 'hex' => '{self.config["brand"]["background_color"]}'],
    ];
    return array_merge($colors, $theme_colors);
}});

// Register widget areas
add_action('widgets_init', function() {{
    register_sidebar([
        'name' => '{theme_name} Sidebar',
        'id' => '{theme_slug}-sidebar',
        'before_widget' => '<div class="widget %2$s">',
        'after_widget' => '</div>',
        'before_title' => '<h3 class="widget-title">',
        'after_title' => '</h3>',
    ]);
}});

// Theme support
add_action('after_setup_theme', function() {{
    add_theme_support('post-thumbnails');
    add_theme_support('title-tag');
    add_theme_support('html5', ['search-form', 'comment-form', 'gallery', 'caption']);
    
    register_nav_menus([
        'primary' => 'Primary Menu',
        'footer' => 'Footer Menu',
    ]);
}});

// Demo shortcode
add_shortcode('{theme_slug}_demo', function($atts) {{
    $atts = shortcode_atts([
        'type' => 'button'
    ], $atts);
    
    ob_start();
    ?>
    <div class="{theme_slug}-demo">
        <?php if ($atts['type'] === 'button'): ?>
            <button class="{theme_slug}-button">Demo Button</button>
        <?php elseif ($atts['type'] === 'card'): ?>
            <div class="{theme_slug}-card">
                <h3>Demo Card</h3>
                <p>This is a demo card component.</p>
            </div>
        <?php endif; ?>
    </div>
    <?php
    return ob_get_clean();
}});
"""
        
        with open(f"{self.output_base}/theme/functions.php", 'w') as f:
            f.write(content)
            
    def generate_theme_setup_php(self, theme_slug):
        """Generate theme-setup.php"""
        
        content = f"""<?php
/**
 * Theme Setup & Demo
 */

add_action('admin_menu', function() {{
    add_theme_page(
        'Theme Demo',
        'Theme Demo',
        'edit_theme_options',
        '{theme_slug}-demo',
        '{theme_slug}_demo_page'
    );
}});

function {theme_slug}_demo_page() {{
    ?>
    <div class="wrap">
        <h1>{self.config['project']['name']} Theme Demo</h1>
        
        <div style="background: white; padding: 20px; margin: 20px 0; border-radius: 8px;">
            <h2>Quick Start</h2>
            
            <form method="post" action="">
                <?php wp_nonce_field('create_demo', 'demo_nonce'); ?>
                <button type="submit" name="create_demo" class="button button-primary button-hero">
                    Create Demo Page
                </button>
            </form>
            
            <?php
            if (isset($_POST['create_demo']) && wp_verify_nonce($_POST['demo_nonce'], 'create_demo')) {{
                $page_id = wp_insert_post([
                    'post_title' => 'Theme Demo',
                    'post_content' => '[{theme_slug}_demo type="button"] [{theme_slug}_demo type="card"]',
                    'post_status' => 'publish',
                    'post_type' => 'page'
                ]);
                
                if ($page_id) {{
                    echo '<div class="notice notice-success"><p>Demo page created! <a href="' . get_permalink($page_id) . '">View Page</a></p></div>';
                }}
            }}
            ?>
            
            <h3>Available Shortcodes</h3>
            <ul>
                <li><code>[{theme_slug}_demo type="button"]</code> - Demo button</li>
                <li><code>[{theme_slug}_demo type="card"]</code> - Demo card</li>
            </ul>
        </div>
    </div>
    <?php
}}

// Activation notice
add_action('admin_notices', function() {{
    if (get_option('{theme_slug}_activated')) {{
        ?>
        <div class="notice notice-success is-dismissible">
            <p>Theme activated! Visit <a href="<?php echo admin_url('themes.php?page={theme_slug}-demo'); ?>">Theme Demo</a> to get started.</p>
        </div>
        <?php
        delete_option('{theme_slug}_activated');
    }}
}});

add_action('after_switch_theme', function() {{
    add_option('{theme_slug}_activated', true);
}});
"""
        
        with open(f"{self.output_base}/theme/theme-setup.php", 'w') as f:
            f.write(content)
            
    def generate_demo_template_php(self, theme_slug):
        """Generate demo template"""
        
        content = f"""<?php
/**
 * Template Name: Theme Demo
 */

get_header();
?>

<div class="{theme_slug}-demo-page" style="padding: 40px 20px;">
    <div style="max-width: 1200px; margin: 0 auto;">
        <h1>Theme Components Demo</h1>
        
        <section style="margin: 40px 0;">
            <h2>Buttons</h2>
            <button class="{theme_slug}-button">Primary Button</button>
            <button class="{theme_slug}-button" style="background: var(--secondary);">Secondary Button</button>
        </section>
        
        <section style="margin: 40px 0;">
            <h2>Cards</h2>
            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 20px;">
                <div class="{theme_slug}-card">
                    <h3>Card Title</h3>
                    <p>Card content goes here.</p>
                </div>
                <div class="{theme_slug}-card">
                    <h3>Another Card</h3>
                    <p>More content here.</p>
                </div>
            </div>
        </section>
        
        <section style="margin: 40px 0;">
            <h2>Typography</h2>
            <h1>Heading 1</h1>
            <h2>Heading 2</h2>
            <h3>Heading 3</h3>
            <p>This is a paragraph with <strong>bold</strong> and <em>italic</em> text.</p>
        </section>
    </div>
</div>

<?php get_footer(); ?>
"""
        
        with open(f"{self.output_base}/theme/demo-template.php", 'w') as f:
            f.write(content)
            
    def generate_bricks_style(self):
        """Generate Bricks theme style JSON"""
        
        style = {
            "label": self.config["project"]["name"],
            "settings": {
                "general": {
                    "contentBackground": {
                        "color": {
                            "hex": self.config["brand"]["background_color"]
                        }
                    }
                },
                "colors": {
                    "colorPrimary": {
                        "hex": self.config["brand"]["primary_color"]
                    },
                    "colorSecondary": {
                        "hex": self.config["brand"]["secondary_color"]
                    }
                },
                "typography": {
                    "typographyBody": {
                        "font-family": self.get_font_family()
                    }
                }
            },
            "id": self.project_slug
        }
        
        path = f"{self.output_base}/bricks-styles/theme-style.json"
        with open(path, 'w') as f:
            json.dump(style, f, indent=2)
            
        print("✓ Generated Bricks theme style")
        
    def generate_page_templates(self):
        """Generate page templates for Bricks"""
        
        for page_name in self.config["pages"]:
            template = self.create_page_template(page_name)
            path = f"{self.output_base}/pages/{page_name}-template.json"
            
            with open(path, 'w') as f:
                json.dump(template, f, indent=2)
                
        print(f"✓ Generated {len(self.config['pages'])} page templates")
        
    def create_page_template(self, page_name):
        """Create a page template structure"""
        
        sections = []
        
        # Add header
        sections.append(self.create_header_section())
        
        # Add page-specific content
        if page_name == "home":
            sections.extend([
                self.create_hero_section(),
                self.create_features_section(),
                self.create_testimonials_section(),
                self.create_cta_section()
            ])
        elif page_name == "about":
            sections.extend([
                self.create_page_hero_section("About Us"),
                self.create_content_section(),
                self.create_team_section()
            ])
        elif page_name == "services":
            sections.extend([
                self.create_page_hero_section("Our Services"),
                self.create_services_grid()
            ])
        elif page_name == "contact":
            sections.extend([
                self.create_page_hero_section("Contact Us"),
                self.create_contact_form_section()
            ])
        else:
            sections.extend([
                self.create_page_hero_section(page_name.title()),
                self.create_content_section()
            ])
            
        # Add footer
        sections.append(self.create_footer_section())
        
        return {
            "content": sections,
            "source": "bricksCopiedElements",
            "version": "2.0.2",
            "globalClasses": [],
            "globalElements": []
        }
        
    def create_header_section(self):
        """Create header section"""
        
        return {
            "id": "header",
            "name": "section",
            "parent": 0,
            "settings": {
                "tag": "header",
                "_background": {
                    "color": {
                        "hex": self.config["brand"]["primary_color"]
                    }
                },
                "_padding": {
                    "top": "20px",
                    "bottom": "20px"
                }
            }
        }
        
    def create_hero_section(self):
        """Create hero section"""
        
        return {
            "id": "hero",
            "name": "section",
            "parent": 0,
            "settings": {
                "_minHeight": "80vh",
                "_background": {
                    "color": {
                        "hex": self.config["brand"]["primary_color"]
                    }
                },
                "_display": "flex",
                "_alignItems": "center",
                "_justifyContent": "center"
            }
        }
        
    def create_features_section(self):
        """Create features section"""
        
        return {
            "id": "features",
            "name": "section",
            "parent": 0,
            "settings": {
                "_padding": {
                    "top": "80px",
                    "bottom": "80px"
                }
            }
        }
        
    def create_testimonials_section(self):
        """Create testimonials section"""
        
        return {
            "id": "testimonials",
            "name": "section",
            "parent": 0,
            "settings": {
                "_background": {
                    "color": {
                        "hex": self.config["brand"]["accent_color"]
                    }
                },
                "_padding": {
                    "top": "80px",
                    "bottom": "80px"
                }
            }
        }
        
    def create_cta_section(self):
        """Create CTA section"""
        
        return {
            "id": "cta",
            "name": "section",
            "parent": 0,
            "settings": {
                "_background": {
                    "color": {
                        "hex": self.config["brand"]["secondary_color"]
                    }
                },
                "_padding": {
                    "top": "60px",
                    "bottom": "60px"
                }
            }
        }
        
    def create_footer_section(self):
        """Create footer section"""
        
        return {
            "id": "footer",
            "name": "section",
            "parent": 0,
            "settings": {
                "tag": "footer",
                "_background": {
                    "color": {
                        "hex": self.darken_color(self.config["brand"]["primary_color"], 30)
                    }
                },
                "_padding": {
                    "top": "40px",
                    "bottom": "40px"
                }
            }
        }
        
    def create_page_hero_section(self, title):
        """Create page hero with title"""
        
        return {
            "id": "page_hero",
            "name": "section",
            "parent": 0,
            "settings": {
                "_minHeight": "40vh",
                "_background": {
                    "color": {
                        "hex": self.config["brand"]["primary_color"]
                    }
                }
            }
        }
        
    def create_content_section(self):
        """Create content section"""
        
        return {
            "id": "content",
            "name": "section",
            "parent": 0,
            "settings": {
                "_padding": {
                    "top": "60px",
                    "bottom": "60px"
                }
            }
        }
        
    def create_team_section(self):
        """Create team section"""
        
        return {
            "id": "team",
            "name": "section",
            "parent": 0,
            "settings": {
                "_padding": {
                    "top": "60px",
                    "bottom": "60px"
                }
            }
        }
        
    def create_services_grid(self):
        """Create services grid"""
        
        return {
            "id": "services",
            "name": "section",
            "parent": 0,
            "settings": {
                "_padding": {
                    "top": "60px",
                    "bottom": "60px"
                }
            }
        }
        
    def create_contact_form_section(self):
        """Create contact form section"""
        
        return {
            "id": "contact_form",
            "name": "section",
            "parent": 0,
            "settings": {
                "_padding": {
                    "top": "60px",
                    "bottom": "60px"
                }
            }
        }
        
    def generate_documentation(self):
        """Generate project documentation"""
        
        readme = f"""# {self.config['project']['name']}

## Project Information
- **Generated**: {self.timestamp}
- **Description**: {self.config['project']['description']}
- **Author**: {self.config['project']['author']}

## Bricks License
{'- **License Key**: Configured in generator' if 'license' in self.config and 'bricks_key' in self.config['license'] else '- **License Key**: Not configured - add it in WordPress Admin → Bricks → License'}

## Design System

### Colors
- Primary: {self.config['brand']['primary_color']}
- Secondary: {self.config['brand']['secondary_color']}
- Accent: {self.config['brand']['accent_color']}
- Text: {self.config['brand']['text_color']}
- Background: {self.config['brand']['background_color']}

### Style
- Design: {self.config['design']['style']}
- Typography: {self.config['design']['fonts']}
- Mood: {self.config['design']['mood']}

### Generated Pages
{chr(10).join(['- ' + page for page in self.config['pages']])}

## Installation

1. **Install Theme**
   ```bash
   cp -r theme/ /wp-content/themes/bricks-{self.project_slug}/
   ```

2. **Activate Theme**
   - Go to Appearance → Themes
   - Activate "Bricks {self.config['project']['name']}"

3. **Import Bricks Style**
   - Go to Bricks → Settings → Theme Styles
   - Import `bricks-styles/theme-style.json`

4. **Import Page Templates**
   - Create new pages
   - Import templates from `pages/` directory

## Next Steps

1. Replace placeholder content
2. Add actual images
3. Configure navigation menus
4. Test responsive design
5. Optimize performance

## Support

For questions or customization, refer to the documentation in the `documentation/` folder.
"""
        
        with open(f"{self.output_base}/README.md", 'w') as f:
            f.write(readme)
            
        # Copy design tokens to theme
        shutil.copy(
            f"{self.output_base}/tokens/design-tokens.css",
            f"{self.output_base}/theme/assets/css/design-tokens.css"
        )
        
        print("✓ Generated documentation")
        
    def print_next_steps(self):
        """Print next steps for user"""
        
        print("\n" + "=" * 50)
        print("📋 NEXT STEPS")
        print("=" * 50)
        print(f"""
1. Copy theme to WordPress:
   cp -r {self.output_base}/theme /path/to/wp-content/themes/bricks-{self.project_slug}

2. Activate theme in WordPress Admin

3. Import Bricks theme style:
   - File: {self.output_base}/bricks-styles/theme-style.json

4. Import page templates:
   - Files in: {self.output_base}/pages/

5. Visit Theme Demo in WordPress Admin

Happy building! 🚀
""")
        
    def get_font_family(self):
        """Get font family based on design style"""
        
        fonts = {
            "serif": "'Crimson Text', Georgia, serif",
            "sans-serif": "'Inter', -apple-system, sans-serif",
            "rounded": "'Quicksand', sans-serif"
        }
        
        return fonts.get(self.config["design"]["fonts"], fonts["sans-serif"])
        
    def lighten_color(self, hex_color, percent):
        """Lighten a hex color by percentage"""
        # Simple implementation - would need proper color manipulation
        return hex_color
        
    def darken_color(self, hex_color, percent):
        """Darken a hex color by percentage"""
        # Simple implementation - would need proper color manipulation
        return hex_color


def main():
    """Main entry point"""
    
    parser = argparse.ArgumentParser(description='Generate complete Bricks project')
    parser.add_argument('--config', help='Configuration file path')
    parser.add_argument('--interactive', action='store_true', help='Interactive mode')
    
    args = parser.parse_args()
    
    # Create generator
    if args.config:
        generator = MasterProjectGenerator(config_file=args.config)
    else:
        generator = MasterProjectGenerator()
    
    # Generate project
    generator.generate_all()


if __name__ == "__main__":
    main()