import os
import sys
from markitdown import MarkItDown, UnsupportedFormatException, FileConversionException

def convert_to_markdown(file_path, output_path=None):
    """
    Convert any supported file to Markdown using markitdown.
    Supported formats: PDF, DOCX, XLSX, PPTX, HTML, CSV, JSON, TXT, MD, 
    MP3, WAV, JPG, PNG, ZIP, MSG, IPYNB, RSS, Atom, and more.
    
    Args:
        file_path: Path to the input file
        output_path: Optional output path (defaults to same name with .md extension)
    """
    # Check if the file actually exists to avoid confusing errors
    if not os.path.exists(file_path):
        print(f"Error: The file '{file_path}' was not found.")
        return False

    try:
        # Initialize the converter
        md = MarkItDown()
        
        # Perform the conversion
        print(f"Converting '{file_path}'...")
        result = md.convert(file_path)
        
        # Define output filename
        if output_path is None:
            output_file = os.path.splitext(file_path)[0] + ".md"
        else:
            output_file = output_path
        
        # Save the content
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(result.text_content)
            
        print(f"Successfully converted! Markdown saved to: {output_file}")
        return True
        
    except UnsupportedFormatException as e:
        print(f"Unsupported file format: {e}")
        return False
    except FileConversionException as e:
        print(f"Conversion error: {e}")
        return False
    except Exception as e:
        print(f"An error occurred during conversion: {e}")
        return False


if __name__ == "__main__":
    # If run directly, support command-line usage
    # Usage: python convert_pdf.py <input_file> [output_file]
    if len(sys.argv) < 2:
        print("Usage: python convert_pdf.py <input_file> [output_file]")
        print("Example: python convert_pdf.py audio.mp3")
        print("Example: python convert_pdf.py document.pdf output.md")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None
    
    success = convert_to_markdown(input_file, output_file)
    sys.exit(0 if success else 1)