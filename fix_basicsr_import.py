#!/usr/bin/env python3
"""
Fix for basicsr import issue on newer torchvision versions
"""
import os
import sys

def fix_basicsr_import():
    """Fix the torchvision.transforms.functional_tensor import issue"""
    try:
        import basicsr
        basicsr_path = os.path.dirname(basicsr.__file__)
        degradations_file = os.path.join(basicsr_path, 'data', 'degradations.py')
        
        if os.path.exists(degradations_file):
            with open(degradations_file, 'r') as f:
                content = f.read()
            
            # Replace the problematic import
            if 'from torchvision.transforms.functional_tensor import rgb_to_grayscale' in content:
                content = content.replace(
                    'from torchvision.transforms.functional_tensor import rgb_to_grayscale',
                    'from torchvision.transforms.functional import rgb_to_grayscale'
                )
                
                with open(degradations_file, 'w') as f:
                    f.write(content)
                print("Fixed basicsr import issue!")
            else:
                print("Import issue not found in file")
        else:
            print("degradations.py not found")
            
    except Exception as e:
        print(f"Error fixing import: {e}")

if __name__ == "__main__":
    fix_basicsr_import()

