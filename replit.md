# OSIS Website

## Overview

This is a Flask-based website for OSIS (Organisasi Siswa Intra Sekolah - Student Organization), designed to showcase the student organization's structure, programs, and activities. The website serves as an informational platform featuring sections for about us, work programs, organizational structure, and different divisions (sekbid). The site uses a modern, responsive design with Bootstrap for styling and includes both Indonesian language content and clean navigation.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Web Framework
- **Flask**: Lightweight Python web framework chosen for its simplicity and rapid development capabilities
- **Werkzeug ProxyFix**: Middleware for handling proxy headers, enabling proper deployment behind reverse proxies
- **Session Management**: Uses Flask's built-in session handling with configurable secret key

### Frontend Architecture
- **Template Engine**: Jinja2 (Flask's default) for server-side rendering
- **CSS Framework**: Bootstrap 5.3.0 for responsive design and UI components
- **Typography**: Google Fonts (Inter) for modern, clean typography
- **Icons**: Font Awesome 6.4.0 for consistent iconography
- **JavaScript**: Vanilla JavaScript for interactive features like smooth scrolling and mobile navigation

### Application Structure
- **Modular Design**: Separation of concerns with `app.py` for application setup, `routes.py` for URL routing, and `main.py` as entry point
- **Template Inheritance**: Base template (`base.html`) with child templates extending it for consistent layout
- **Static Assets**: Organized in `/static` directory with separate CSS and JavaScript files
- **Responsive Design**: Mobile-first approach with collapsible navigation and responsive grid system

### Routing Architecture
- **Simple URL Structure**: Clean, semantic URLs for each section (`/`, `/about`, `/program-kerja`, etc.)
- **Indonesian Naming**: Routes use Indonesian terms reflecting the local context (`program-kerja`, `struktur-organisasi`, `sekbid`)
- **Template-Based Rendering**: Each route renders a corresponding HTML template

### Design System
- **CSS Variables**: Centralized color scheme and design tokens for consistent theming
- **Component-Based Styling**: Modular CSS classes for cards, headers, and interactive elements
- **Animation Support**: CSS transitions and animations for enhanced user experience
- **Custom Scrollbar**: Styled scrollbar for improved visual consistency

## External Dependencies

### CDN-Hosted Libraries
- **Bootstrap 5.3.0**: CSS framework for responsive design and UI components
- **Font Awesome 6.4.0**: Icon library for interface elements
- **Google Fonts API**: Inter font family for typography

### Python Dependencies
- **Flask**: Core web framework
- **Werkzeug**: WSGI utilities and middleware

### Development Environment
- **Debug Mode**: Enabled for development with hot reloading
- **Environment Variables**: Session secret configurable via environment variables
- **Static File Serving**: Flask's built-in static file handling for CSS, JavaScript, and images

### Asset Management
- **Logo Assets**: References to school and OSIS logos (SVG format expected)
- **Custom Styling**: Local CSS file with extensive customization and theming
- **Interactive Scripts**: Local JavaScript for navigation enhancements and user interactions

## Recent Changes

### August 25, 2025 - Enhanced Interactivity and Bug Fixes
- **Fixed Hero Section**: Replaced placeholder text with proper Indonesian content ("Selamat Datang di OSIS")
- **Improved Hero Background**: Created dynamic gradient background instead of missing image reference
- **Enhanced Contrast**: Fixed text contrast issues, especially on warning backgrounds and headers
- **Added Interactive Features**: 
  - Ripple click effects on interactive cards
  - 3D tilt effects on hover with mouse tracking
  - Floating animations for icons with staggered delays
  - Progress bar animations with intersection observer
  - Gradient text effects with color shifting
  - Morphing buttons with enhanced hover states
  - Enhanced particle effects utility
- **Added AOS Library**: Animate On Scroll for smooth entry animations (fade-up, zoom-in effects)
- **JavaScript Enhancements**: 
  - Advanced parallax scrolling with debounced performance
  - Interactive mouse tracking for 3D tilt effects
  - Enhanced smooth scrolling utilities with easing
  - Text reveal animations with intersection observer
  - Performance optimizations and error handling
- **Accessibility Improvements**: Better focus styles, enhanced contrast ratios, and keyboard navigation
- **Visual Enhancements**: Added progress indicators, badges with statistics, and enhanced card interactions