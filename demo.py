"""
AI Invitation Generator - Demo Script
====================================
This script demonstrates the AI Invitation Generator functionality
"""

import torch
from diffusers import StableDiffusionPipeline
from io import BytesIO
import time
import os
from PIL import Image

class InvitationGenerator:
    def __init__(self):
        """Initialize the AI Invitation Generator"""
        self.model_id = "hf-internal-testing/tiny-stable-diffusion-pipe"
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.pipe = None
        
    def load_model(self):
        """Load the Stable Diffusion model"""
        print("🤖 Loading AI model...")
        print(f"📱 Device: {self.device.upper()}")
        
        start_time = time.time()
        self.pipe = StableDiffusionPipeline.from_pretrained(
            self.model_id,
            torch_dtype=torch.float16 if self.device == "cuda" else torch.float32
        )
        self.pipe.to(self.device)
        self.pipe.safety_checker = None
        
        load_time = time.time() - start_time
        print(f"✅ Model loaded in {load_time:.1f} seconds!")
        return True
        
    def generate_invitation(self, prompt, width=512, height=512, steps=20, guidance_scale=7.5):
        """Generate an invitation image"""
        if not self.pipe:
            print("❌ Model not loaded! Call load_model() first.")
            return None
            
        # Enhanced prompt for better invitation results
        full_prompt = (
            f"Elegant invitation card: {prompt}. "
            "Centered layout, floral border, elegant typography, high resolution, "
            "photorealistic, printable, professional design"
        )
        
        print(f"🎨 Generating invitation...")
        print(f"📝 Prompt: {prompt}")
        print(f"📐 Size: {width}x{height}")
        
        start_time = time.time()
        
        # Generate the image
        result = self.pipe(
            prompt=full_prompt,
            num_inference_steps=steps,
            guidance_scale=guidance_scale,
            height=height,
            width=width,
        )
        
        generation_time = time.time() - start_time
        print(f"⚡ Generated in {generation_time:.1f} seconds!")
        
        return result.images[0], generation_time
    
    def save_invitation(self, image, filename="invitation.png"):
        """Save the generated invitation"""
        if image:
            image.save(filename)
            file_size = os.path.getsize(filename) / 1024  # KB
            print(f"💾 Saved as '{filename}' ({file_size:.1f} KB)")
            return True
        return False
    
    def demo_generate_multiple(self):
        """Generate multiple invitation examples"""
        examples = [
            {
                "name": "Wedding Invitation",
                "prompt": "Wedding invitation for Sarah and Michael, June 15th 2025, elegant white roses, gold border",
                "filename": "wedding_invitation.png"
            },
            {
                "name": "Birthday Party",
                "prompt": "Birthday party invitation for Emma's 25th birthday, colorful balloons, fun celebration theme",
                "filename": "birthday_invitation.png"
            },
            {
                "name": "Corporate Event",
                "prompt": "Corporate event invitation, annual meeting, professional blue theme, modern design",
                "filename": "corporate_invitation.png"
            }
        ]
        
        print("\n🎯 Generating example invitations...")
        print("=" * 50)
        
        for i, example in enumerate(examples, 1):
            print(f"\n{i}. {example['name']}")
            print("-" * 30)
            
            image, gen_time = self.generate_invitation(example['prompt'])
            if image:
                self.save_invitation(image, example['filename'])
                print(f"✅ {example['name']} created successfully!")
            else:
                print(f"❌ Failed to generate {example['name']}")
        
        print(f"\n🎉 Demo complete! Generated {len(examples)} invitations.")

def show_system_info():
    """Display system information"""
    print("🖥️  System Information")
    print("=" * 30)
    print(f"Python Version: {torch.__version__ if hasattr(torch, '__version__') else 'Unknown'}")
    print(f"PyTorch Version: {torch.__version__}")
    print(f"CUDA Available: {torch.cuda.is_available()}")
    if torch.cuda.is_available():
        print(f"CUDA Device: {torch.cuda.get_device_name()}")
    print(f"Device: {'CUDA' if torch.cuda.is_available() else 'CPU'}")
    print()

def main():
    """Main demonstration function"""
    print("🎨 AI Invitation Generator - Demo")
    print("=" * 40)
    print("This demo showcases the AI-powered invitation generation.")
    print()
    
    # Show system info
    show_system_info()
    
    # Initialize generator
    generator = InvitationGenerator()
    
    try:
        # Load model
        generator.load_model()
        
        # Interactive mode
        print("\n🎯 Interactive Mode")
        print("=" * 20)
        
        while True:
            print("\nOptions:")
            print("1. Generate custom invitation")
            print("2. Run demo with examples")
            print("3. Quick wedding invitation")
            print("4. Exit")
            
            choice = input("\nEnter your choice (1-4): ").strip()
            
            if choice == "1":
                prompt = input("\nDescribe your invitation: ").strip()
                if prompt:
                    print()
                    image, gen_time = generator.generate_invitation(prompt)
                    if image:
                        filename = input("Save as (press enter for 'custom_invitation.png'): ").strip()
                        if not filename:
                            filename = "custom_invitation.png"
                        generator.save_invitation(image, filename)
                else:
                    print("❌ Please enter a description!")
                    
            elif choice == "2":
                generator.demo_generate_multiple()
                
            elif choice == "3":
                print("\n💒 Quick Wedding Invitation")
                bride = input("Bride's name: ").strip()
                groom = input("Groom's name: ").strip()
                date = input("Wedding date: ").strip()
                
                if bride and groom and date:
                    prompt = f"Wedding invitation for {bride} and {groom}, {date}, elegant roses, romantic theme"
                    print()
                    image, gen_time = generator.generate_invitation(prompt)
                    if image:
                        filename = f"{bride}_{groom}_wedding.png"
                        generator.save_invitation(image, filename)
                else:
                    print("❌ Please fill in all fields!")
                    
            elif choice == "4":
                print("\n👋 Thanks for using AI Invitation Generator!")
                break
                
            else:
                print("❌ Invalid choice! Please select 1-4.")
    
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        print("Please check your setup and try again.")

if __name__ == "__main__":
    main()