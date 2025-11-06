#!/usr/bin/env python3
"""
Script to analyze and categorize extracted images for suture slides
"""

import os
from pathlib import Path

def categorize_images():
    """
    Categorize images based on the page content from the extracted PDF
    """
    
    # Based on the PDF content, here are the key images we should include:
    image_categories = {
        "armamentarium": {
            "pages": [5],
            "description": "Surgical instruments (needle holder, forceps, scissors, etc.)",
            "slide_location": "Armamentarium"
        },
        "suture_classification": {
            "pages": [6, 7],
            "description": "Classification chart of suture materials",
            "slide_location": "Classification by Absorbability"
        },
        "needle_anatomy": {
            "pages": [26, 27, 28],
            "description": "Needle parts, shapes, and cutting designs",
            "slide_location": "Suture Needle: Anatomy & Classification"
        },
        "needle_shapes": {
            "pages": [29, 31],
            "description": "Curved vs straight needles, curvature types",
            "slide_location": "Needle Shape Selection"
        },
        "cutting_tips": {
            "pages": [31, 33],
            "description": "Round, reverse cutting, conventional cutting needles",
            "slide_location": "Needle Tip Design & Applications"
        },
        "suturing_principles": {
            "pages": [34, 36],
            "description": "Proper needle grip and suturing principles",
            "slide_location": "Fundamental Principles of Suturing"
        },
        "simple_suture": {
            "pages": [38],
            "description": "Simple interrupted suture technique",
            "slide_location": "Simple Interrupted Suture"
        },
        "continuous_suture": {
            "pages": [41, 43],
            "description": "Continuous suturing techniques",
            "slide_location": "Continuous Suturing Techniques"
        },
        "mattress_sutures": {
            "pages": [46, 48],
            "description": "Horizontal and vertical mattress sutures",
            "slide_location": "Horizontal/Vertical Mattress Suture"
        },
        "figure_eight": {
            "pages": [50],
            "description": "Figure-of-eight suture technique",
            "slide_location": "Figure-of-Eight Suture"
        },
        "subcuticular": {
            "pages": [52],
            "description": "Subcuticular suture technique",
            "slide_location": "Specialized Suturing Techniques"
        },
        "sling_suture": {
            "pages": [53],
            "description": "Sling suture for periodontal procedures",
            "slide_location": "Specialized Suturing Techniques"
        },
        "suture_removal": {
            "pages": [55],
            "description": "Suture removal procedure",
            "slide_location": "Suture Removal Procedure"
        }
    }
    
    return image_categories

def generate_image_integration_guide():
    """
    Generate markdown with specific image placements for the slides
    """
    
    categories = categorize_images()
    
    content = [
        "# Image Integration Guide for Suture Slides",
        "",
        "This guide shows which images to add to specific slides based on the extracted PDF content.",
        "",
        "## Recommended Image Placements:",
        ""
    ]
    
    for category, info in categories.items():
        content.append(f"### {category.replace('_', ' ').title()}")
        content.append(f"**Target Slide:** {info['slide_location']}")
        content.append(f"**Description:** {info['description']}")
        content.append("**Images to add:**")
        
        for page in info['pages']:
            # Find images from this page
            image_files = []
            images_dir = Path("images")
            if images_dir.exists():
                for img_file in images_dir.glob(f"page_{page:02d}_img_*.png"):
                    image_files.append(str(img_file))
            
            if image_files:
                for img_file in image_files:
                    content.append(f"- `{img_file}`")
                    content.append(f"  ![{img_file}]({img_file})")
            else:
                content.append(f"- No images found for page {page}")
        
        content.append("")
        content.append("---")
        content.append("")
    
    # Write to file
    with open("image_integration_guide.md", "w") as f:
        f.write("\n".join(content))
    
    print("📖 Created image integration guide: image_integration_guide.md")

def create_slide_updates():
    """
    Create specific slide updates with images
    """
    
    updates = []
    
    # Key image additions for the most important slides
    important_additions = [
        {
            "slide": "Armamentarium",
            "images": ["images/page_05_img_1.png", "images/page_05_img_2.png"],
            "placement": "after the bullet points"
        },
        {
            "slide": "Classification by Absorbability", 
            "images": ["images/page_07_img_1.png"],
            "placement": "after the classification tree"
        },
        {
            "slide": "Suture Needle: Anatomy & Classification",
            "images": ["images/page_26_img_1.png", "images/page_27_img_1.png"],
            "placement": "after the classification list"
        },
        {
            "slide": "Needle Shape Selection",
            "images": ["images/page_29_img_1.png"],
            "placement": "after the curvature descriptions"
        },
        {
            "slide": "Needle Tip Design & Applications",
            "images": ["images/page_31_img_1.png"],
            "placement": "after the tip descriptions"
        },
        {
            "slide": "Simple Interrupted Suture",
            "images": ["images/page_38_img_1.png"],
            "placement": "after the technique description"
        },
        {
            "slide": "Continuous Suturing Techniques",
            "images": ["images/page_41_img_1.png"],
            "placement": "after the technique descriptions"
        },
        {
            "slide": "Horizontal Mattress Suture",
            "images": ["images/page_46_img_1.png"],
            "placement": "after the technique description"
        },
        {
            "slide": "Vertical Mattress Suture", 
            "images": ["images/page_48_img_1.png"],
            "placement": "after the technique description"
        },
        {
            "slide": "Figure-of-Eight Suture",
            "images": ["images/page_50_img_1.png"],
            "placement": "after the technique description"
        }
    ]
    
    content = [
        "# Slide Update Instructions",
        "",
        "## Priority Image Additions",
        "",
        "Add these images to enhance the most important slides:",
        ""
    ]
    
    for update in important_additions:
        content.append(f"### {update['slide']}")
        content.append(f"**Placement:** {update['placement']}")
        content.append("**Images to add:**")
        
        for img in update['images']:
            if os.path.exists(img):
                content.append(f"```markdown")
                content.append(f"![{os.path.basename(img)}]({img})")
                content.append(f"```")
            else:
                content.append(f"- ⚠️ Image not found: {img}")
        
        content.append("")
        content.append("---")
        content.append("")
    
    # Write to file
    with open("slide_updates.md", "w") as f:
        f.write("\n".join(content))
    
    print("📝 Created slide update instructions: slide_updates.md")

def main():
    """Main function"""
    
    print("🔍 Analyzing extracted images for slide integration...")
    print("=" * 60)
    
    # Check if images directory exists
    if not os.path.exists("images"):
        print("❌ Images directory not found. Run extract_images.py first.")
        return
    
    # Count images
    image_count = len(list(Path("images").glob("*.png")))
    print(f"📊 Found {image_count} extracted images")
    
    # Generate guides
    generate_image_integration_guide()
    create_slide_updates()
    
    print("\n✅ Analysis complete!")
    print("\n📋 Files created:")
    print("1. image_integration_guide.md - Complete image categorization")
    print("2. slide_updates.md - Priority image additions")
    print("\n💡 Next steps:")
    print("1. Review the slide_updates.md for priority additions")
    print("2. Add images to your slides using markdown syntax")
    print("3. Test the presentation to ensure images display correctly")

if __name__ == "__main__":
    main()
