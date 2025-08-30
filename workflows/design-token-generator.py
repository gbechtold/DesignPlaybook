#!/usr/bin/env python3

import json
import os
from datetime import datetime

class DesignTokenGenerator:
    def __init__(self, questionnaire_responses):
        self.responses = questionnaire_responses
        self.tokens = {
            "meta": {
                "generated": datetime.now().isoformat(),
                "version": "1.0.0"
            },
            "colors": {},
            "typography": {},
            "spacing": {},
            "borders": {},
            "shadows": {},
            "animation": {}
        }
    
    def generate_color_tokens(self):
        """Generate color tokens based on questionnaire responses"""
        
        color_schemes = {
            "deep_greens": {
                "primary": "#2C5F2D",
                "primary-light": "#4A7C59",
                "primary-dark": "#1B3A1C",
                "secondary": "#97BC62",
                "accent": "#F4E04D",
                "neutral-100": "#FAFAFA",
                "neutral-200": "#F5F5F5",
                "neutral-300": "#E0E0E0",
                "neutral-400": "#BDBDBD",
                "neutral-500": "#9E9E9E",
                "neutral-600": "#757575",
                "neutral-700": "#616161",
                "neutral-800": "#424242",
                "neutral-900": "#212121"
            },
            "blues": {
                "primary": "#1E3A8A",
                "primary-light": "#3B82F6",
                "primary-dark": "#1E293B",
                "secondary": "#60A5FA",
                "accent": "#F59E0B",
                "neutral-100": "#F8FAFC",
                "neutral-200": "#F1F5F9",
                "neutral-300": "#E2E8F0",
                "neutral-400": "#CBD5E1",
                "neutral-500": "#94A3B8",
                "neutral-600": "#64748B",
                "neutral-700": "#475569",
                "neutral-800": "#334155",
                "neutral-900": "#1E293B"
            },
            "earth_tones": {
                "primary": "#8B4513",
                "primary-light": "#A0522D",
                "primary-dark": "#654321",
                "secondary": "#D2691E",
                "accent": "#FFD700",
                "neutral-100": "#FAF8F5",
                "neutral-200": "#F5F0E8",
                "neutral-300": "#E8DDD0",
                "neutral-400": "#D4C4B0",
                "neutral-500": "#A89F91",
                "neutral-600": "#7C7265",
                "neutral-700": "#5C524A",
                "neutral-800": "#3E3532",
                "neutral-900": "#2A231F"
            }
        }
        
        selected_scheme = self.responses.get("color_family", "blues")
        self.tokens["colors"] = color_schemes.get(selected_scheme, color_schemes["blues"])
        
        contrast_level = self.responses.get("contrast", "high")
        if contrast_level == "subtle":
            self.tokens["colors"]["opacity"] = {
                "10": "0.1",
                "20": "0.2",
                "30": "0.3",
                "50": "0.5",
                "70": "0.7",
                "90": "0.9"
            }
    
    def generate_typography_tokens(self):
        """Generate typography tokens based on questionnaire responses"""
        
        typography_styles = {
            "serif": {
                "font-family-heading": "'Playfair Display', Georgia, serif",
                "font-family-body": "'Merriweather', Georgia, serif",
                "font-family-mono": "'Courier New', monospace"
            },
            "sans-serif": {
                "font-family-heading": "'Inter', -apple-system, BlinkMacSystemFont, sans-serif",
                "font-family-body": "'Inter', -apple-system, BlinkMacSystemFont, sans-serif",
                "font-family-mono": "'JetBrains Mono', monospace"
            },
            "mixed": {
                "font-family-heading": "'Playfair Display', Georgia, serif",
                "font-family-body": "'Inter', -apple-system, BlinkMacSystemFont, sans-serif",
                "font-family-mono": "'JetBrains Mono', monospace"
            }
        }
        
        selected_style = self.responses.get("typography_style", "mixed")
        base_typography = typography_styles.get(selected_style, typography_styles["mixed"])
        
        self.tokens["typography"] = {
            **base_typography,
            "font-size-xs": "0.75rem",
            "font-size-sm": "0.875rem",
            "font-size-base": "1rem",
            "font-size-lg": "1.125rem",
            "font-size-xl": "1.25rem",
            "font-size-2xl": "1.5rem",
            "font-size-3xl": "1.875rem",
            "font-size-4xl": "2.25rem",
            "font-size-5xl": "3rem",
            "font-size-6xl": "3.75rem",
            "font-weight-light": "300",
            "font-weight-normal": "400",
            "font-weight-medium": "500",
            "font-weight-semibold": "600",
            "font-weight-bold": "700",
            "font-weight-extrabold": "800",
            "line-height-tight": "1.25",
            "line-height-normal": "1.5",
            "line-height-relaxed": "1.75",
            "letter-spacing-tight": "-0.025em",
            "letter-spacing-normal": "0",
            "letter-spacing-wide": "0.025em"
        }
    
    def generate_spacing_tokens(self):
        """Generate spacing tokens"""
        
        self.tokens["spacing"] = {
            "0": "0",
            "1": "0.25rem",
            "2": "0.5rem",
            "3": "0.75rem",
            "4": "1rem",
            "5": "1.25rem",
            "6": "1.5rem",
            "8": "2rem",
            "10": "2.5rem",
            "12": "3rem",
            "16": "4rem",
            "20": "5rem",
            "24": "6rem",
            "32": "8rem",
            "40": "10rem",
            "48": "12rem",
            "56": "14rem",
            "64": "16rem"
        }
    
    def generate_border_tokens(self):
        """Generate border tokens"""
        
        self.tokens["borders"] = {
            "radius-none": "0",
            "radius-sm": "0.125rem",
            "radius-base": "0.25rem",
            "radius-md": "0.375rem",
            "radius-lg": "0.5rem",
            "radius-xl": "0.75rem",
            "radius-2xl": "1rem",
            "radius-3xl": "1.5rem",
            "radius-full": "9999px",
            "width-none": "0",
            "width-thin": "1px",
            "width-base": "2px",
            "width-thick": "4px"
        }
    
    def generate_shadow_tokens(self):
        """Generate shadow tokens"""
        
        self.tokens["shadows"] = {
            "none": "none",
            "sm": "0 1px 2px 0 rgba(0, 0, 0, 0.05)",
            "base": "0 1px 3px 0 rgba(0, 0, 0, 0.1), 0 1px 2px 0 rgba(0, 0, 0, 0.06)",
            "md": "0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06)",
            "lg": "0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05)",
            "xl": "0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04)",
            "2xl": "0 25px 50px -12px rgba(0, 0, 0, 0.25)",
            "inner": "inset 0 2px 4px 0 rgba(0, 0, 0, 0.06)"
        }
    
    def generate_animation_tokens(self):
        """Generate animation tokens based on preferences"""
        
        animation_level = self.responses.get("animation_level", "moderate")
        
        if animation_level == "minimal":
            self.tokens["animation"] = {
                "duration-fast": "150ms",
                "duration-base": "250ms",
                "duration-slow": "350ms",
                "easing-linear": "linear",
                "easing-ease": "ease",
                "easing-ease-in": "ease-in",
                "easing-ease-out": "ease-out",
                "easing-ease-in-out": "ease-in-out"
            }
        elif animation_level == "moderate":
            self.tokens["animation"] = {
                "duration-fast": "200ms",
                "duration-base": "300ms",
                "duration-slow": "500ms",
                "duration-slower": "700ms",
                "easing-linear": "linear",
                "easing-ease": "cubic-bezier(0.4, 0, 0.2, 1)",
                "easing-ease-in": "cubic-bezier(0.4, 0, 1, 1)",
                "easing-ease-out": "cubic-bezier(0, 0, 0.2, 1)",
                "easing-ease-in-out": "cubic-bezier(0.4, 0, 0.2, 1)",
                "easing-bounce": "cubic-bezier(0.68, -0.55, 0.265, 1.55)"
            }
        else:
            self.tokens["animation"] = {
                "duration-instant": "100ms",
                "duration-fast": "300ms",
                "duration-base": "500ms",
                "duration-slow": "700ms",
                "duration-slower": "1000ms",
                "easing-linear": "linear",
                "easing-ease": "cubic-bezier(0.4, 0, 0.2, 1)",
                "easing-ease-in": "cubic-bezier(0.4, 0, 1, 1)",
                "easing-ease-out": "cubic-bezier(0, 0, 0.2, 1)",
                "easing-ease-in-out": "cubic-bezier(0.4, 0, 0.2, 1)",
                "easing-bounce": "cubic-bezier(0.68, -0.55, 0.265, 1.55)",
                "easing-elastic": "cubic-bezier(0.68, -0.55, 0.265, 1.55)"
            }
    
    def generate_all_tokens(self):
        """Generate all design tokens"""
        self.generate_color_tokens()
        self.generate_typography_tokens()
        self.generate_spacing_tokens()
        self.generate_border_tokens()
        self.generate_shadow_tokens()
        self.generate_animation_tokens()
        return self.tokens
    
    def export_tokens(self, format="json"):
        """Export tokens in various formats"""
        
        if format == "json":
            output_path = "../tokens/design-tokens.json"
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            with open(output_path, "w") as f:
                json.dump(self.tokens, f, indent=2)
            return output_path
        
        elif format == "css":
            output_path = "../tokens/design-tokens.css"
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            css_content = ":root {\n"
            
            for category, values in self.tokens.items():
                if category == "meta":
                    continue
                for key, value in values.items():
                    css_var_name = f"--{category}-{key}"
                    css_content += f"  {css_var_name}: {value};\n"
            
            css_content += "}\n"
            
            with open(output_path, "w") as f:
                f.write(css_content)
            return output_path
        
        elif format == "scss":
            output_path = "../tokens/_design-tokens.scss"
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            scss_content = ""
            
            for category, values in self.tokens.items():
                if category == "meta":
                    continue
                scss_content += f"// {category.upper()}\n"
                for key, value in values.items():
                    scss_var_name = f"${category}-{key}"
                    scss_content += f"{scss_var_name}: {value};\n"
                scss_content += "\n"
            
            with open(output_path, "w") as f:
                f.write(scss_content)
            return output_path

if __name__ == "__main__":
    sample_responses = {
        "color_family": "deep_greens",
        "contrast": "high",
        "typography_style": "mixed",
        "animation_level": "moderate"
    }
    
    generator = DesignTokenGenerator(sample_responses)
    tokens = generator.generate_all_tokens()
    
    generator.export_tokens("json")
    generator.export_tokens("css")
    generator.export_tokens("scss")
    
    print("Design tokens generated successfully!")
    print(json.dumps(tokens, indent=2))