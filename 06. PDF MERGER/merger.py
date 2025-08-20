# This program uses the pypdf library to manipulate PDF files.
# It can merge multiple PDF files into one and add a watermark to an existing PDF.
# To run this script, you must first install the library:
# pip install pypdf

from pypdf import PdfReader, PdfWriter
import os

def merge_pdfs(pdf_files, output_filename="merged_output.pdf"):
    """
    Merges multiple PDF files from a list into a single PDF file.
    
    Args:
        pdf_files (list): A list of strings, where each string is the filename of a PDF to merge.
        output_filename (str): The name of the output PDF file.
    """
    # Create a PdfWriter object, which will be used to write the new PDF.
    merger = PdfWriter()
    
    print("Starting PDF merge process...")
    
    # Loop through each PDF file in the provided list.
    for pdf in pdf_files:
        try:
            # Append each PDF to the merger object.
            # This effectively adds all pages of the source PDF to the new PDF.
            merger.append(pdf)
            print(f"Successfully appended '{pdf}'.")
        except FileNotFoundError:
            print(f"Error: The file '{pdf}' was not found. Skipping.")
        except Exception as e:
            print(f"An error occurred while trying to append '{pdf}': {e}")
            
    # Check if any files were successfully added before writing.
    if merger.get_page_layout():
        # Write the merged PDF to the specified output file.
        with open(output_filename, "wb") as output_file:
            merger.write(output_file)
        
        print(f"\nPDFs merged successfully! The new file is saved as '{output_filename}'.")
    else:
        print("No valid PDF files were found to merge. Operation cancelled.")
        
    # Close the merger object to release the resources.
    merger.close()

def add_watermark(input_pdf, watermark_pdf, output_filename="watermarked_output.pdf"):
    """
    Adds a watermark from a single-page PDF to every page of a target PDF.
    
    Args:
        input_pdf (str): The filename of the PDF to watermark.
        watermark_pdf (str): The filename of the single-page PDF containing the watermark.
        output_filename (str): The name of the output PDF file.
    """
    try:
        # Read the main PDF and the watermark PDF.
        reader = PdfReader(input_pdf)
        watermark_reader = PdfReader(watermark_pdf)
        
        # Get the first page of the watermark document.
        watermark_page = watermark_reader.pages[0]
        
        # Create a writer object for the new watermarked PDF.
        writer = PdfWriter()
        
        # Loop through each page of the main PDF.
        for page in reader.pages:
            # Merge the watermark page onto the current page of the main PDF.
            page.merge_page(watermark_page)
            # Add the watermarked page to the writer object.
            writer.add_page(page)
            
        # Write the new watermarked PDF to the output file.
        with open(output_filename, "wb") as output_file:
            writer.write(output_file)
            
        print(f"\nWatermark added successfully! The new file is saved as '{output_filename}'.")
        
    except FileNotFoundError as e:
        print(f"Error: One of the required files was not found. {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# --- Program Execution ---

# This section runs the code when the script is executed.
if __name__ == "__main__":
    # Get a list of all PDF files in the current directory.
    # The list comprehension ensures we only pick files ending with '.pdf'.
    pdf_files_to_merge = [file for file in os.listdir() if file.endswith(".pdf")]
    
    # Check if there are any PDF files to process.
    if not pdf_files_to_merge:
        print("No PDF files found in the current directory.")
    else:
        print("PDF files found in the current directory:")
        for pdf in pdf_files_to_merge:
            print(f"- {pdf}")
        
        # Call the function to merge the PDFs.
        merge_pdfs(pdf_files_to_merge)
        
        # --- Example of an additional functionality ---
        # Note: To test this, you need to have a file named 'main_doc.pdf'
        # and another file named 'watermark_doc.pdf' in the same directory.
        # print("\n--- Demonstrating additional functionality: Adding a watermark ---")
        # add_watermark("main_doc.pdf", "watermark_doc.pdf")
