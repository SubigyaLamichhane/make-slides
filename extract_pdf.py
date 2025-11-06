#!/usr/bin/env python3
"""
PDF Text Extraction Script
Extracts and prints the text content from SUTURE AND SUTURING.pdf
"""

import sys
import os

def extract_with_pypdf2():
    """Extract text using PyPDF2 library"""
    try:
        import PyPDF2
        
        pdf_path = "SUTURE AND SUTURING.pdf"
        if not os.path.exists(pdf_path):
            print(f"Error: {pdf_path} not found in current directory")
            return False
            
        print("=" * 60)
        print("EXTRACTING PDF CONTENT USING PyPDF2")
        print("=" * 60)
        
        with open(pdf_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            total_pages = len(pdf_reader.pages)
            
            print(f"Total pages: {total_pages}")
            print("=" * 60)
            
            all_text = ""
            for page_num in range(total_pages):
                page = pdf_reader.pages[page_num]
                page_text = page.extract_text()
                
                print(f"\n--- PAGE {page_num + 1} ---")
                print(page_text)
                all_text += f"\n--- PAGE {page_num + 1} ---\n{page_text}\n"
            
            # Save to text file
            output_file = "extracted_pdf_content.txt"
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write("EXTRACTED PDF CONTENT FROM: SUTURE AND SUTURING.pdf\n")
                f.write("=" * 60 + "\n")
                f.write(f"Total pages: {total_pages}\n")
                f.write("=" * 60 + "\n")
                f.write(all_text)
            
            print(f"\nContent saved to: {output_file}")
                
        return True
        
    except ImportError:
        print("PyPDF2 not installed. Trying alternative method...")
        return False
    except Exception as e:
        print(f"Error with PyPDF2: {e}")
        return False

def extract_with_pypdf():
    """Extract text using pypdf library (newer version)"""
    try:
        import pypdf
        
        pdf_path = "SUTURE AND SUTURING.pdf"
        if not os.path.exists(pdf_path):
            print(f"Error: {pdf_path} not found in current directory")
            return False
            
        print("=" * 60)
        print("EXTRACTING PDF CONTENT USING PYPDF")
        print("=" * 60)
        
        with open(pdf_path, 'rb') as file:
            pdf_reader = pypdf.PdfReader(file)
            total_pages = len(pdf_reader.pages)
            
            print(f"Total pages: {total_pages}")
            print("=" * 60)
            
            all_text = ""
            for page_num in range(total_pages):
                page = pdf_reader.pages[page_num]
                page_text = page.extract_text()
                
                print(f"\n--- PAGE {page_num + 1} ---")
                print(page_text)
                all_text += f"\n--- PAGE {page_num + 1} ---\n{page_text}\n"
            
            # Save to text file
            output_file = "extracted_pdf_content.txt"
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write("EXTRACTED PDF CONTENT FROM: SUTURE AND SUTURING.pdf\n")
                f.write("=" * 60 + "\n")
                f.write(f"Total pages: {total_pages}\n")
                f.write("=" * 60 + "\n")
                f.write(all_text)
            
            print(f"\nContent saved to: {output_file}")
                
        return True
        
    except ImportError:
        print("pypdf not installed. Trying alternative method...")
        return False
    except Exception as e:
        print(f"Error with pypdf: {e}")
        return False

def extract_with_pdfplumber():
    """Extract text using pdfplumber library"""
    try:
        import pdfplumber
        
        pdf_path = "SUTURE AND SUTURING.pdf"
        if not os.path.exists(pdf_path):
            print(f"Error: {pdf_path} not found in current directory")
            return False
            
        print("=" * 60)
        print("EXTRACTING PDF CONTENT USING PDFPLUMBER")
        print("=" * 60)
        
        with pdfplumber.open(pdf_path) as pdf:
            total_pages = len(pdf.pages)
            print(f"Total pages: {total_pages}")
            print("=" * 60)
            
            all_text = ""
            for page_num, page in enumerate(pdf.pages):
                page_text = page.extract_text()
                
                print(f"\n--- PAGE {page_num + 1} ---")
                if page_text:
                    print(page_text)
                    all_text += f"\n--- PAGE {page_num + 1} ---\n{page_text}\n"
                else:
                    print("No text found on this page")
            
            # Save to text file
            output_file = "extracted_pdf_content.txt"
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write("EXTRACTED PDF CONTENT FROM: SUTURE AND SUTURING.pdf\n")
                f.write("=" * 60 + "\n")
                f.write(f"Total pages: {total_pages}\n")
                f.write("=" * 60 + "\n")
                f.write(all_text)
            
            print(f"\nContent saved to: {output_file}")
                    
        return True
        
    except ImportError:
        print("pdfplumber not installed. Trying alternative method...")
        return False
    except Exception as e:
        print(f"Error with pdfplumber: {e}")
        return False

def main():
    """Main function to try different PDF extraction methods"""
    print("PDF Text Extraction Script")
    print("Attempting to extract text from SUTURE AND SUTURING.pdf\n")
    
    # Try different extraction methods in order of preference
    methods = [
        ("pdfplumber", extract_with_pdfplumber),
        ("pypdf", extract_with_pypdf),
        ("PyPDF2", extract_with_pypdf2)
    ]
    
    for method_name, method_func in methods:
        print(f"Trying {method_name}...")
        if method_func():
            print(f"\nSuccessfully extracted PDF content using {method_name}!")
            return
        print(f"{method_name} failed, trying next method...\n")
    
    print("\nAll extraction methods failed. Please install one of these libraries:")
    print("pip install pdfplumber")
    print("pip install pypdf")
    print("pip install PyPDF2")

if __name__ == "__main__":
    main()
