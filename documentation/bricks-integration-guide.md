# Bricks Builder Integration Guide
## Implementing Your Custom Design System in Bricks

### Quick Start

#### 1. Install Child Theme
```bash
# Copy generated theme files to WordPress
cp -r design-system/outputs/bricks-[brand-name] /path/to/wp-content/themes/

# Activate in WordPress Admin
# Appearance > Themes > [Your Brand Theme] > Activate
```

#### 2. Import Design Tokens
In Bricks Builder:
1. Go to **Bricks > Settings > Custom Code**
2. Add CSS Variables to "Custom CSS" field
3. Save settings

### Design Token Usage in Bricks

#### Color Variables
Use in any color picker field:
```
var(--primary)
var(--secondary)
var(--accent)
var(--text-primary)
var(--background-alt)
```

#### Spacing Variables
Use in margin/padding fields:
```
var(--space-xs)  // 0.5rem
var(--space-sm)  // 1rem
var(--space-md)  // 1.5rem
var(--space-lg)  // 2rem
var(--space-xl)  // 3rem
```

#### Typography Settings
In Typography controls:
```
Font Family: var(--font-heading)
Font Size: var(--size-h1)
Line Height: var(--line-height-normal)
```

### Creating Reusable Components

#### 1. Global Classes

##### Create Button Class
1. Style any button element
2. Save as class: `brand-button`
3. Settings:
   - Background: `var(--primary)`
   - Text Color: `white`
   - Padding: `12px 24px`
   - Border Radius: `var(--radius-md)`
   - Transition: `all 0.3s ease`

##### Create Card Class
1. Style a container element
2. Save as class: `brand-card`
3. Settings:
   - Background: `white`
   - Border Radius: `var(--radius-lg)`
   - Box Shadow: `var(--shadow-md)`
   - Padding: `var(--space-lg)`

#### 2. Template Parts

##### Header Template
1. Create header in Bricks Builder
2. Save as Template:
   - Name: "Brand Header"
   - Type: "Header"
   - Category: "Brand Headers"

##### Hero Section Template
1. Build hero section with:
   - Background image/video
   - Overlay
   - Heading + Subheading
   - CTA buttons
2. Save as Template:
   - Name: "Brand Hero"
   - Type: "Section"
   - Category: "Brand Content"

### Custom Elements

#### Register Custom Element (PHP)
```php
// In child theme functions.php
add_action('init', function() {
    if (!class_exists('Bricks\Elements')) {
        return;
    }

    $element_files = [
        __DIR__ . '/elements/brand-stat.php',
        __DIR__ . '/elements/brand-testimonial.php',
        __DIR__ . '/elements/brand-timeline.php',
    ];

    foreach ($element_files as $file) {
        if (file_exists($file)) {
            require_once $file;
        }
    }
});
```

#### Example: Statistics Element
```php
// elements/brand-stat.php
namespace Bricks;

class Brand_Stat extends Element {
    public $category = 'Brand';
    public $name = 'brand-stat';
    public $icon = 'ti-stats-up';
    public $label = 'Statistic';

    public function set_controls() {
        $this->controls['number'] = [
            'tab' => 'content',
            'label' => 'Number',
            'type' => 'text',
            'default' => '94%'
        ];

        $this->controls['label'] = [
            'tab' => 'content',
            'label' => 'Label',
            'type' => 'text',
            'default' => 'Success Rate'
        ];

        $this->controls['description'] = [
            'tab' => 'content',
            'label' => 'Description',
            'type' => 'text',
            'default' => 'Above average'
        ];
    }

    public function render() {
        $settings = $this->settings;
        ?>
        <div class="brand-stat">
            <div class="stat-number"><?php echo $settings['number']; ?></div>
            <div class="stat-label"><?php echo $settings['label']; ?></div>
            <?php if (!empty($settings['description'])) : ?>
                <div class="stat-description"><?php echo $settings['description']; ?></div>
            <?php endif; ?>
        </div>
        <?php
    }
}
```

### Dynamic Data Integration

#### Custom Dynamic Tags
```php
// Register dynamic tag for student count
add_filter('bricks/dynamic_tags_list', function($tags) {
    $tags[] = [
        'name' => 'brand_data_count',
        'label' => 'Data Count',
        'group' => 'Brand Data'
    ];
    return $tags;
});

add_filter('bricks/dynamic_tags/render_tag', function($tag, $post, $context) {
    if ($tag === 'brand_data_count') {
        return get_option('brand_data', '0');
    }
    return $tag;
}, 10, 3);
```

### Responsive Design

#### Breakpoint Settings
In Bricks > Settings > Responsive:
```
Mobile: 767px
Tablet: 991px
Desktop: 1279px
```

#### Responsive Classes
```css
/* Mobile only */
@media (max-width: 767px) {
    .brand-mobile-stack {
        flex-direction: column !important;
    }
}

/* Tablet and up */
@media (min-width: 768px) {
    .brand-tablet-grid {
        display: grid;
        grid-template-columns: repeat(2, 1fr);
    }
}

/* Desktop and up */
@media (min-width: 992px) {
    .brand-desktop-grid {
        grid-template-columns: repeat(3, 1fr);
    }
}
```

### Performance Optimization

#### 1. Lazy Loading
Enable in Bricks > Settings > Performance:
- ✅ Lazy load images
- ✅ Lazy load iframes
- ✅ Lazy load videos

#### 2. Asset Loading
```php
// Conditionally load styles
add_action('wp_enqueue_scripts', function() {
    if (is_page_template('brand-landing.php')) {
        wp_enqueue_style('brand-landing', 
            get_stylesheet_directory_uri() . '/assets/css/landing.css',
            [], '1.0.0'
        );
    }
});
```

#### 3. Critical CSS
```php
// Inline critical CSS
add_action('wp_head', function() {
    if (is_front_page()) {
        echo '<style>';
        include get_stylesheet_directory() . '/assets/css/critical.css';
        echo '</style>';
    }
}, 1);
```

### Workflow Tips

#### 1. Design Token First
Always use design tokens instead of hard-coded values:
```css
/* Good */
padding: var(--space-md);
color: var(--primary);

/* Avoid */
padding: 24px;
color: #2C5F5E;
```

#### 2. Component Library
Build a library of reusable components:
1. Create component
2. Save as template
3. Categorize properly
4. Document usage

#### 3. Version Control
Track your customizations:
```bash
# Initialize git in child theme
cd wp-content/themes/bricks-[brand-name]
git init
git add .
git commit -m "Initial design system implementation"
```

### Troubleshooting

#### CSS Variables Not Working
1. Check if variables are defined in root
2. Clear Bricks cache: Bricks > Settings > Cache > Clear
3. Check browser console for errors

#### Custom Elements Not Showing
1. Verify element file path
2. Check PHP error log
3. Ensure Bricks is active
4. Clear WordPress cache

#### Responsive Issues
1. Test in Bricks responsive preview
2. Check breakpoint settings
3. Use browser dev tools
4. Test on actual devices

### Advanced Features

#### Animation on Scroll
```javascript
// Add to child theme JS
document.addEventListener('DOMContentLoaded', function() {
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('animate-in');
            }
        });
    });

    document.querySelectorAll('.brand-animate').forEach(el => {
        observer.observe(el);
    });
});
```

#### Custom Query Loops
```php
// Custom query for testimonials
add_filter('bricks/posts/query_vars', function($query_vars, $settings, $element_id) {
    if ($settings['brand_featured'] === true) {
        $query_vars['meta_key'] = 'featured';
        $query_vars['meta_value'] = '1';
    }
    return $query_vars;
}, 10, 3);
```

### Best Practices

1. **Use Child Theme**: Never modify parent Bricks theme
2. **Document Changes**: Keep README updated
3. **Test Thoroughly**: Check all breakpoints
4. **Optimize Images**: Use WebP format
5. **Cache Wisely**: Use Bricks built-in cache
6. **Backup Regular**: Before major changes
7. **Use Staging**: Test on staging first

### Resources

- [Bricks Academy](https://academy.bricksbuilder.io)
- [Bricks Forum](https://forum.bricksbuilder.io)
- [Design System Docs](../README.md)
- [Component Library](./pattern-library.md)