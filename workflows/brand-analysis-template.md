# Brand Design Analysis Template
## Framework for Extracting Design Elements from Brand Assets

### Brand Identity Insights

#### From Brand Materials Analysis:
- **Organization**: [Your Organization Name]
- **Tagline**: [Primary Brand Message]
- **Key Statistics/Metrics**:
  - [Metric 1]
  - [Metric 2]
  - [Metric 3]

### Visual Language Elements

#### Color Palette (Observed)
- **Primary Color**: [HEX] - [Usage context]
- **Secondary Color**: [HEX] - [Usage context]
- **Accent Color**: [HEX] - [Usage context]
- **Background Colors**: [HEX] - [Usage context]
- **Text Colors**: [HEX] - [Usage context]

#### Typography Characteristics
- **Serif for Headlines**: Classic, academic feel
- **Sans-serif for Body**: Modern, clean readability
- **Large numerical displays**: 94%, 87%, 500+ - Impact statistics

#### Layout Patterns
1. **Hero Section**: Full-width with overlaid text
2. **Statistics Grid**: 3-column layout with prominent numbers
3. **Photo Collage**: Mixed grid showing community/lifestyle
4. **Navigation**: Clean horizontal menu with CTAs

### Content Themes

#### Core Messaging
1. **Core Theme 1**: [Description]
2. **Core Theme 2**: [Description]
3. **Core Theme 3**: [Description]
4. **Core Theme 4**: [Description]
5. **Core Theme 5**: [Description]

#### Visual Storytelling
- Architecture photos (modern building)
- Student life imagery (diverse activities)
- Leadership figures (priest/mentors)
- Community activities (outdoor, sports)

### Design Principles Identified

1. **Trust Through Tradition**
   - Conservative color palette
   - Classic typography choices
   - Formal layout structure

2. **Modern Accessibility**
   - Clean navigation
   - Clear CTAs ("JETZT BEWERBEN", "PERSÖNLICHE BERATUNG")
   - Responsive grid layouts

3. **Community Focus**
   - People-centric imagery
   - Lifestyle photography
   - Social proof through statistics

4. **Academic Prestige**
   - Statistical achievements prominently displayed
   - Professional photography
   - Quality-focused messaging

### Recommended Design Tokens

Based on this analysis, the design system should incorporate:

#### Colors
```css
--brand-primary: [HEX];         /* Primary brand color */
--brand-secondary: [HEX];       /* Secondary brand color */
--brand-accent: [HEX];          /* Accent color */
--brand-text-primary: [HEX];    /* Primary text color */
--brand-text-secondary: [HEX];  /* Secondary text color */
--brand-background: [HEX];      /* Main background */
--brand-background-alt: [HEX];  /* Alternative background */
```

#### Typography Scale
```css
--font-display: 'Playfair Display', Georgia, serif;
--font-body: 'Inter', -apple-system, sans-serif;
--size-hero: clamp(2.5rem, 5vw, 4rem);
--size-h1: clamp(2rem, 4vw, 3rem);
--size-h2: clamp(1.5rem, 3vw, 2rem);
--size-body: 1.125rem;
--size-small: 0.875rem;
```

#### Spacing System
```css
--space-xs: 0.5rem;
--space-sm: 1rem;
--space-md: 1.5rem;
--space-lg: 2rem;
--space-xl: 3rem;
--space-2xl: 4rem;
--space-3xl: 6rem;
```

#### Component Patterns
1. **Statistics Card**: Number + Label + Icon/Star
2. **Image Card**: Photo + Overlay text
3. **CTA Button**: Rounded, uppercase text
4. **Navigation**: Transparent → solid on scroll

### Next Steps

1. Create interactive Q&A tool for refinement
2. Generate complete token system
3. Build component library
4. Create Bricks Builder templates
5. Document usage guidelines