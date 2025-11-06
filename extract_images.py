#!/usr/bin/env python3
"""
Script to extract images from PDF and prepare them for slides
"""

import fitz  # PyMuPDF
import os
import sys
from pathlib import Path

def extract_images_from_pdf(pdf_path, output_dir="images"):
    """
    Extract all images from a PDF file
    
    Args:
        pdf_path (str): Path to the PDF file
        output_dir (str): Directory to save extracted images
    
    Returns:
        list: List of extracted image file paths
    """
    
    # Create output directory
    Path(output_dir).mkdir(exist_ok=True)
    
    try:
        # Open the PDF
        pdf_document = fitz.open(pdf_path)
        print(f"📄 PDF loaded: {pdf_path}")
        print(f"📊 Total pages: {len(pdf_document)}")
        
        extracted_images = []
        image_count = 0
        
        # Extract images from each page
        for page_num in range(len(pdf_document)):
            page = pdf_document.load_page(page_num)
            image_list = page.get_images()
            
            if image_list:
                print(f"🖼️  Page {page_num + 1}: Found {len(image_list)} images")
                
                for img_index, img in enumerate(image_list):
                    try:
                        xref = img[0]
                        pix = fitz.Pixmap(pdf_document, xref)
                        
                        # Skip CMYK images (they can cause issues)
                        if pix.n - pix.alpha < 4:
                            image_filename = f"{output_dir}/page_{page_num + 1:02d}_img_{img_index + 1}.png"
                            pix.save(image_filename)
                            extracted_images.append(image_filename)
                            print(f"  ✅ Saved: {image_filename}")
                            image_count += 1
                        else:
                            print(f"  ⚠️  Skipped CMYK image on page {page_num + 1}")
                        
                        pix = None  # Free memory
                        
                    except Exception as e:
                        print(f"  ❌ Error extracting image {img_index + 1} from page {page_num + 1}: {e}")
            else:
                print(f"📄 Page {page_num + 1}: No images found")
        
        pdf_document.close()
        print(f"\n🎉 Extraction complete! Total images extracted: {image_count}")
        return extracted_images
        
    except Exception as e:
        print(f"❌ Error processing PDF: {e}")
        return []

def analyze_images(image_list):
    """
    Analyze extracted images and provide information about them
    
    Args:
        image_list (list): List of image file paths
    """
    
    if not image_list:
        print("No images to analyze.")
        return
    
    print("\n📋 Image Analysis:")
    print("-" * 50)
    
    for img_path in image_list:
        try:
            # Get file size
            file_size = os.path.getsize(img_path) / 1024  # KB
            
            # Open with PIL to get dimensions (if available)
            try:
                from PIL import Image
                with Image.open(img_path) as img:
                    width, height = img.size
                    print(f"📸 {os.path.basename(img_path)}: {width}x{height}px, {file_size:.1f}KB")
            except ImportError:
                print(f"📸 {os.path.basename(img_path)}: {file_size:.1f}KB (install Pillow for dimensions)")
            except Exception:
                print(f"📸 {os.path.basename(img_path)}: {file_size:.1f}KB")
                
        except Exception as e:
            print(f"❌ Error analyzing {img_path}: {e}")

def create_image_markdown(image_list, markdown_file="image_slides.md"):
    """
    Create a markdown file with image slides
    
    Args:
        image_list (list): List of image file paths
        markdown_file (str): Output markdown file name
    """
    
    if not image_list:
        print("No images to create slides for.")
        return
    
    markdown_content = []
    markdown_content.append("# Extracted Images from PDF\n")
    
    for i, img_path in enumerate(image_list, 1):
        img_name = os.path.basename(img_path)
        page_num = img_name.split('_')[1]
        
        markdown_content.append(f"## Image from Page {page_num}")
        markdown_content.append(f"![{img_name}]({img_path})")
        markdown_content.append("")
        markdown_content.append("---")
        markdown_content.append("")
    
    # Write to file
    with open(markdown_file, 'w') as f:
        f.write('\n'.join(markdown_content))
    
    print(f"📝 Created markdown file: {markdown_file}")

def main():
    """Main function"""
    
    pdf_file = "SUTURE AND SUTURING.pdf"
    
    # Check if PDF exists
    if not os.path.exists(pdf_file):
        print(f"❌ PDF file not found: {pdf_file}")
        print("Make sure the PDF file is in the current directory.")
        sys.exit(1)
    
    print("🚀 Starting image extraction from PDF...")
    print("=" * 60)
    
    # Extract images
    extracted_images = extract_images_from_pdf(pdf_file)
    
    # Analyze images
    analyze_images(extracted_images)
    
    # Create markdown with images
    if extracted_images:
        create_image_markdown(extracted_images)
        print(f"\n💡 Next steps:")
        print("1. Review the extracted images in the 'images' folder")
        print("2. Check 'image_slides.md' for a preview of the images")
        print("3. Manually add relevant images to your main presentation")
        print("4. Consider the context and placement of each image")
    else:
        print("\n⚠️  No images were extracted. The PDF might not contain embedded images,")
        print("   or the images might be in a format that's not easily extractable.")

if __name__ == "__main__":
    main()
