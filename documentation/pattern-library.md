# Design Pattern Library
## Component Patterns & Guidelines

### 1. Core Components

#### 1.1 Buttons

##### Primary Button
```css
.brand-btn-primary {
  background: var(--primary);
  color: white;
  padding: 12px 24px;
  border-radius: var(--radius-md);
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.025em;
  transition: all var(--duration-base) var(--easing);
}
```

**Usage:**
- Main CTAs (Apply, Register, Contact)
- Primary actions in forms
- Hero section actions

##### Secondary Button
```css
.brand-btn-secondary {
  background: transparent;
  color: var(--primary);
  border: 2px solid var(--primary);
  padding: 10px 22px;
}
```

**Usage:**
- Secondary CTAs
- Alternative actions
- Less prominent choices

#### 1.2 Cards

##### Content Card
```html
<div class="brand-card">
  <div class="card-image">
    <img src="..." alt="...">
  </div>
  <div class="card-content">
    <h3 class="card-title">Title</h3>
    <p class="card-description">Description</p>
    <a href="#" class="card-link">Learn More →</a>
  </div>
</div>
```

**Variations:**
- Image card (with overlay text)
- Stats card (number + label)
- Feature card (icon + content)
- Testimonial card (quote + author)

#### 1.3 Statistics Display

##### Number Showcase
```html
<div class="brand-stat">
  <div class="stat-number">94%</div>
  <div class="stat-label">Graduation Rate</div>
  <div class="stat-description">Above national average</div>
</div>
```

**Styling Notes:**
- Large numbers: 3-4rem font size
- High contrast colors
- Optional animated counting
- Supporting icon/graphic

### 2. Layout Patterns

#### 2.1 Hero Section

##### Classic Hero
```html
<section class="brand-hero">
  <div class="hero-background">
    <!-- Background image/video -->
  </div>
  <div class="hero-content">
    <h1 class="hero-title">Main Headline</h1>
    <p class="hero-subtitle">Supporting text</p>
    <div class="hero-actions">
      <button class="btn-primary">Primary CTA</button>
      <button class="btn-secondary">Secondary CTA</button>
    </div>
  </div>
</section>
```

**Variations:**
- Full-screen hero
- Split hero (50/50 text/image)
- Carousel hero
- Video background hero

#### 2.2 Grid Layouts

##### Feature Grid
```html
<div class="brand-grid grid-3">
  <div class="grid-item"><!-- Content --></div>
  <div class="grid-item"><!-- Content --></div>
  <div class="grid-item"><!-- Content --></div>
</div>
```

**Grid Options:**
- `.grid-2`: Two columns
- `.grid-3`: Three columns
- `.grid-4`: Four columns
- `.grid-asymmetric`: Mixed sizes

#### 2.3 Content Sections

##### Alternating Layout
```html
<section class="brand-section">
  <div class="section-row">
    <div class="section-content">
      <h2>Section Title</h2>
      <p>Content description</p>
    </div>
    <div class="section-media">
      <img src="..." alt="...">
    </div>
  </div>
</section>
```

### 3. Navigation Patterns

#### 3.1 Main Navigation

##### Desktop Navigation
```html
<nav class="brand-nav">
  <div class="nav-logo">
    <img src="logo.svg" alt="Brand">
  </div>
  <ul class="nav-menu">
    <li><a href="#">Program</a></li>
    <li><a href="#">Life</a></li>
    <li><a href="#">About</a></li>
  </ul>
  <div class="nav-actions">
    <button class="btn-primary">Apply Now</button>
  </div>
</nav>
```

**Features:**
- Sticky on scroll
- Transparent to solid transition
- Mobile hamburger menu
- Dropdown submenus

### 4. Form Patterns

#### 4.1 Application Form

##### Multi-Step Form
```html
<form class="brand-form">
  <div class="form-progress">
    <div class="progress-step active">1</div>
    <div class="progress-step">2</div>
    <div class="progress-step">3</div>
  </div>
  
  <div class="form-step active">
    <h3>Personal Information</h3>
    <div class="form-group">
      <label>Full Name</label>
      <input type="text" required>
    </div>
    <!-- More fields -->
  </div>
</form>
```

**Best Practices:**
- Clear progress indicators
- Validation feedback
- Save progress functionality
- Mobile-optimized inputs

### 5. Content Patterns

#### 5.1 Testimonials

##### Quote Block
```html
<blockquote class="brand-testimonial">
  <p class="testimonial-text">
    "The experience at Brand shaped my entire career..."
  </p>
  <footer class="testimonial-author">
    <img src="avatar.jpg" alt="Name">
    <div>
      <cite class="author-name">John Doe</cite>
      <span class="author-title">Alumni, Class of 2020</span>
    </div>
  </footer>
</blockquote>
```

#### 5.2 Timeline

##### Vertical Timeline
```html
<div class="brand-timeline">
  <div class="timeline-item">
    <div class="timeline-date">1960</div>
    <div class="timeline-content">
      <h4>Foundation</h4>
      <p>Brand established</p>
    </div>
  </div>
  <!-- More items -->
</div>
```

### 6. Interactive Elements

#### 6.1 Accordions

```html
<div class="brand-accordion">
  <div class="accordion-item">
    <button class="accordion-header">
      Question or Section Title
      <span class="accordion-icon">+</span>
    </button>
    <div class="accordion-content">
      <p>Answer or content</p>
    </div>
  </div>
</div>
```

#### 6.2 Tabs

```html
<div class="brand-tabs">
  <div class="tab-nav">
    <button class="tab-button active">Tab 1</button>
    <button class="tab-button">Tab 2</button>
  </div>
  <div class="tab-content">
    <div class="tab-pane active">Content 1</div>
    <div class="tab-pane">Content 2</div>
  </div>
</div>
```

### 7. Accessibility Patterns

#### Focus States
- Visible focus indicators (3px outline)
- High contrast mode support
- Skip navigation links
- ARIA labels for icons

#### Responsive Behavior
- Mobile-first approach
- Touch-friendly tap targets (44px minimum)
- Readable font sizes (16px minimum on mobile)
- Proper viewport settings

### 8. Animation Patterns

#### Entrance Animations
```css
.fade-in {
  animation: fadeIn var(--duration-base) var(--easing);
}

.slide-up {
  animation: slideUp var(--duration-base) var(--easing);
}

.scale-in {
  animation: scaleIn var(--duration-base) var(--easing);
}
```

#### Hover Effects
- Subtle scale (1.02-1.05)
- Color transitions
- Shadow elevation
- Underline animations

### 9. State Patterns

#### Loading States
```html
<div class="brand-loading">
  <div class="spinner"></div>
  <p>Loading...</p>
</div>
```

#### Error States
```html
<div class="brand-error">
  <icon class="error-icon">⚠️</icon>
  <p class="error-message">Something went wrong</p>
  <button class="btn-primary">Try Again</button>
</div>
```

#### Success States
```html
<div class="brand-success">
  <icon class="success-icon">✓</icon>
  <p class="success-message">Application submitted successfully!</p>
</div>
```

### 10. Implementation in Bricks

#### Using Custom Classes
1. Add class to element in Bricks Builder
2. Styles automatically applied from child theme
3. Combine with Bricks' built-in controls

#### Dynamic Data Integration
```php
// In functions.php
add_filter('bricks/dynamic_tags_list', function($tags) {
  $tags[] = [
    'name' => 'brand_stat',
    'label' => 'Brand Statistics',
    'group' => 'Brand'
  ];
  return $tags;
});
```

#### Template Parts
Save reusable sections as Bricks templates:
- Header variations
- Footer variations  
- Hero sections
- Contact forms
- Team grids

---

## Usage Guidelines

### Do's
✅ Maintain consistent spacing
✅ Use semantic HTML
✅ Follow accessibility standards
✅ Test on multiple devices
✅ Use design tokens

### Don'ts
❌ Mix different button styles
❌ Override core spacing values
❌ Use inline styles
❌ Ignore responsive breakpoints
❌ Skip accessibility features

## Quick Reference

### Breakpoints
- Mobile: < 768px
- Tablet: 768px - 1024px
- Desktop: > 1024px
- Wide: > 1440px

### Z-Index Scale
- Base: 1
- Dropdown: 10
- Sticky: 100
- Modal: 1000
- Tooltip: 10000

### Performance Tips
- Lazy load images
- Optimize font loading
- Minimize animations on mobile
- Use CSS Grid/Flexbox over floats
- Implement critical CSS