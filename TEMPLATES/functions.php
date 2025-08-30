<?php
/**
 * Bricks Child Theme Functions
 * 
 * This file contains the essential functionality for your Bricks child theme.
 * Customize as needed for your specific requirements.
 */

// Exit if accessed directly
if (!defined('ABSPATH')) {
    exit;
}

/**
 * Enqueue child theme styles and scripts
 */
add_action('wp_enqueue_scripts', function() {
    // Only load on frontend, not in Bricks Builder
    if (!bricks_is_builder_main()) {
        // Parent theme styles are automatically loaded by Bricks
        
        // Child theme styles
        wp_enqueue_style(
            'bricks-child',
            get_stylesheet_uri(),
            ['bricks-frontend'],
            filemtime(get_stylesheet_directory() . '/style.css')
        );
        
        // Google Fonts - Replace with your chosen fonts
        wp_enqueue_style(
            'google-fonts',
            'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap',
            [],
            null
        );
        
        // Optional: Custom JavaScript
        // wp_enqueue_script(
        //     'bricks-child-scripts',
        //     get_stylesheet_directory_uri() . '/assets/js/scripts.js',
        //     ['jquery'],
        //     filemtime(get_stylesheet_directory() . '/assets/js/scripts.js'),
        //     true
        // );
    }
}, 11);

/**
 * Register custom color palette for Bricks Builder
 */
add_filter('bricks/builder/colors', function($colors) {
    $custom_colors = [
        [
            'id'    => 'primary',
            'name'  => 'Primary',
            'hex'   => '#1E3A2F'
        ],
        [
            'id'    => 'secondary', 
            'name'  => 'Secondary',
            'hex'   => '#C9A961'
        ],
        [
            'id'    => 'accent',
            'name'  => 'Accent',
            'hex'   => '#F7F3ED'
        ],
        [
            'id'    => 'text',
            'name'  => 'Text',
            'hex'   => '#2C2C2C'
        ],
        [
            'id'    => 'background',
            'name'  => 'Background',
            'hex'   => '#FFFFFF'
        ]
    ];
    
    return array_merge($colors, $custom_colors);
});

/**
 * Theme setup
 */
add_action('after_setup_theme', function() {
    // Add theme support
    add_theme_support('post-thumbnails');
    add_theme_support('title-tag');
    add_theme_support('html5', [
        'search-form',
        'comment-form',
        'comment-list',
        'gallery',
        'caption',
        'style',
        'script'
    ]);
    
    // Register navigation menus
    register_nav_menus([
        'primary' => __('Primary Menu', 'bricks-child'),
        'footer'  => __('Footer Menu', 'bricks-child'),
        'mobile'  => __('Mobile Menu', 'bricks-child')
    ]);
});

/**
 * Register widget areas
 */
add_action('widgets_init', function() {
    // Sidebar
    register_sidebar([
        'name'          => __('Sidebar', 'bricks-child'),
        'id'            => 'sidebar-1',
        'description'   => __('Add widgets here to appear in your sidebar.', 'bricks-child'),
        'before_widget' => '<div id="%1$s" class="widget %2$s">',
        'after_widget'  => '</div>',
        'before_title'  => '<h3 class="widget-title">',
        'after_title'   => '</h3>',
    ]);
    
    // Footer widgets
    for ($i = 1; $i <= 4; $i++) {
        register_sidebar([
            'name'          => sprintf(__('Footer %d', 'bricks-child'), $i),
            'id'            => 'footer-' . $i,
            'description'   => sprintf(__('Footer widget area %d', 'bricks-child'), $i),
            'before_widget' => '<div id="%1$s" class="widget %2$s">',
            'after_widget'  => '</div>',
            'before_title'  => '<h4 class="widget-title">',
            'after_title'   => '</h4>',
        ]);
    }
});

/**
 * Custom shortcodes
 */

// Button shortcode
add_shortcode('button', function($atts, $content = null) {
    $atts = shortcode_atts([
        'url'    => '#',
        'target' => '_self',
        'class'  => '',
        'style'  => 'primary' // primary, secondary, outline
    ], $atts);
    
    $classes = 'btn';
    if ($atts['style'] !== 'primary') {
        $classes .= ' btn-' . $atts['style'];
    }
    if (!empty($atts['class'])) {
        $classes .= ' ' . $atts['class'];
    }
    
    return sprintf(
        '<a href="%s" target="%s" class="%s">%s</a>',
        esc_url($atts['url']),
        esc_attr($atts['target']),
        esc_attr($classes),
        $content
    );
});

// Card shortcode
add_shortcode('card', function($atts, $content = null) {
    $atts = shortcode_atts([
        'title' => '',
        'class' => ''
    ], $atts);
    
    $output = '<div class="card ' . esc_attr($atts['class']) . '">';
    
    if (!empty($atts['title'])) {
        $output .= '<div class="card-header">';
        $output .= '<h3 class="card-title">' . esc_html($atts['title']) . '</h3>';
        $output .= '</div>';
    }
    
    $output .= '<div class="card-content">';
    $output .= do_shortcode($content);
    $output .= '</div>';
    $output .= '</div>';
    
    return $output;
});

// Current year shortcode
add_shortcode('year', function() {
    return date('Y');
});

/**
 * Custom functions
 */

// Get theme option with fallback
function get_theme_option($option, $default = '') {
    $theme_options = get_option('bricks_child_options');
    return isset($theme_options[$option]) ? $theme_options[$option] : $default;
}

// Check if Bricks Builder is active
function is_bricks_active() {
    return defined('BRICKS_VERSION');
}

/**
 * Performance optimizations
 */

// Remove unnecessary WordPress features
add_action('init', function() {
    // Remove emoji support
    remove_action('wp_head', 'print_emoji_detection_script', 7);
    remove_action('wp_print_styles', 'print_emoji_styles');
    
    // Remove RSS feed links
    remove_action('wp_head', 'feed_links', 2);
    remove_action('wp_head', 'feed_links_extra', 3);
    
    // Remove WordPress version
    remove_action('wp_head', 'wp_generator');
});

/**
 * Admin customizations
 */

// Add theme info to admin dashboard
add_action('wp_dashboard_setup', function() {
    wp_add_dashboard_widget(
        'theme_info_widget',
        'Theme Information',
        function() {
            echo '<p><strong>Theme:</strong> Bricks Child Theme</p>';
            echo '<p><strong>Version:</strong> 1.0.0</p>';
            echo '<p><strong>Support:</strong> <a href="#">Documentation</a></p>';
        }
    );
});

/**
 * Include additional functionality files
 */

// Theme setup helper (if exists)
if (file_exists(get_stylesheet_directory() . '/theme-setup.php')) {
    require_once get_stylesheet_directory() . '/theme-setup.php';
}

// Custom post types (if exists)
if (file_exists(get_stylesheet_directory() . '/post-types.php')) {
    require_once get_stylesheet_directory() . '/post-types.php';
}

// Advanced custom fields (if exists)
if (file_exists(get_stylesheet_directory() . '/custom-fields.php')) {
    require_once get_stylesheet_directory() . '/custom-fields.php';
}