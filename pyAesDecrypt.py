import pyAesCrypt
import sys
import os
from pathlib import Path

def decrypt_with_wordlist(encrypted_file, wordlist_file, output_dir="decrypted_output"):
    """
    Attempt to decrypt an AES file using passwords from a wordlist.
    
    Args:
        encrypted_file (str): Path to the encrypted .aes file
        wordlist_file (str): Path to the wordlist file
        output_dir (str): Directory to save decrypted files
    """
    
    # Check if files exist
    if not os.path.exists(encrypted_file):
        print(f"Error: Encrypted file '{encrypted_file}' not found!")
        return False
    
    if not os.path.exists(wordlist_file):
        print(f"Error: Wordlist file '{wordlist_file}' not found!")
        return False
    
    # Create output directory if it doesn't exist
    Path(output_dir).mkdir(exist_ok=True)
    
    print(f"Starting decryption attempt...")
    print(f"Encrypted file: {encrypted_file}")
    print(f"Wordlist: {wordlist_file}")
    print(f"Output directory: {output_dir}")
    print("-" * 50)
    
    try:
        with open(wordlist_file, 'r', encoding='utf-8', errors='ignore') as f:
            passwords = [line.strip() for line in f if line.strip()]
    except Exception as e:
        print(f"Error reading wordlist: {e}")
        return False
    
    print(f"Loaded {len(passwords)} passwords from wordlist")
    print("-" * 50)
    
    successful_decrypts = 0
    
    for i, password in enumerate(passwords, 1):
        try:
            # Create unique output filename for each attempt
            output_file = os.path.join(output_dir, f"decrypted_attempt_{i}.txt")
            
            # Attempt decryption
            pyAesCrypt.decryptFile(encrypted_file, output_file, password)
            
            # If we get here, decryption was successful
            print(f"SUCCESS! Password found: '{password}'")
            print(f"Decrypted file saved as: {output_file}")
            
            # Check if the decrypted file has content
            if os.path.exists(output_file):
                file_size = os.path.getsize(output_file)
                print(f"Decrypted file size: {file_size} bytes")
                
                # Show first few lines of decrypted content
                try:
                    with open(output_file, 'r', encoding='utf-8', errors='ignore') as decrypted:
                        content = decrypted.read(200)  # First 200 characters
                        print(f"First 200 characters of decrypted content:")
                        print("-" * 30)
                        print(content)
                        print("-" * 30)
                except:
                    print("Decrypted file contains binary data or is not readable as text")
            
            successful_decrypts += 1
            break  # Stop after first successful decryption
            
        except Exception as e:
            # Decryption failed with this password
            if i % 100 == 0:  # Progress indicator every 100 attempts
                print(f"Attempted {i}/{len(passwords)} passwords...")
            continue
    
    if successful_decrypts == 0:
        print(f"\nFailed to decrypt with any password from the wordlist.")
        print("Try a different wordlist or check if the file is actually AES encrypted.")
    else:
        print(f"\nSuccessfully decrypted {successful_decrypts} file(s)!")
    
    return successful_decrypts > 0

def main():
    if len(sys.argv) < 3:
        print("Usage: python pyAesDecrypt.py <encrypted_file.aes> <wordlist.txt> [output_directory]")
        print("\nExample:")
        print("python pyAesDecrypt.py encrypted.aes rockyou.txt")
        print("python pyAesDecrypt.py encrypted.aes custom_wordlist.txt ./my_output")
        sys.exit(1)
    
    encrypted_file = sys.argv[1]
    wordlist_file = sys.argv[2]
    output_dir = sys.argv[3] if len(sys.argv) > 3 else "decrypted_output"
    
    decrypt_with_wordlist(encrypted_file, wordlist_file, output_dir)

if __name__ == "__main__":
    main()