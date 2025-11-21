import streamlit as st
import torch
from diffusers import StableDiffusionPipeline
from io import BytesIO
import time

# Configure the page
st.set_page_config(
    page_title="AI Invitation Generator",
    page_icon="🎨",
    layout="wide"
)

# Initialize session state for the model
@st.cache_resource
def load_model():
    """Load the Stable Diffusion model (cached for performance)"""
    MODEL_ID = "hf-internal-testing/tiny-stable-diffusion-pipe"  # Lightweight model
    device = "cuda" if torch.cuda.is_available() else "cpu"
    
    with st.spinner("Loading AI model... This may take a few minutes on first run."):
        pipe = StableDiffusionPipeline.from_pretrained(
            MODEL_ID, 
            torch_dtype=torch.float16 if device=="cuda" else torch.float32
        )
        pipe.to(device)
        pipe.safety_checker = None
    
    return pipe, device

def generate_invitation(pipe, device, prompt, width, height, steps, guidance_scale):
    """Generate invitation image"""
    # Enhanced prompt for better invitation results
    full_prompt = (
        f"Elegant invitation card: {prompt}. "
        "Centered layout, floral border, elegant typography, high resolution, "
        "photorealistic, printable, professional design"
    )
    
    # Adjust size for CPU to avoid memory issues
    if device == "cpu" and (width > 512 or height > 512):
        width = 512
        height = 512
        st.warning("Image size reduced to 512x512 for CPU compatibility")
    
    # Generate the image
    with st.spinner("Generating your invitation... Please wait."):
        result = pipe(
            prompt=full_prompt,
            num_inference_steps=int(steps),
            guidance_scale=float(guidance_scale),
            height=int(height),
            width=int(width),
        )
    
    return result.images[0]

# Main app
def main():
    # Header
    st.title("🎨 AI Invitation Generator")
    st.markdown("### Create beautiful, custom invitations using AI")
    st.markdown("---")
    
    # Load model
    try:
        pipe, device = load_model()
        device_info = f"🖥️ Running on: **{device.upper()}**"
        if device == "cpu":
            device_info += " (Images will be 512x512 max for performance)"
        st.info(device_info)
    except Exception as e:
        st.error(f"Failed to load AI model: {str(e)}")
        st.stop()
    
    # Create two columns
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("🎯 Invitation Details")
        
        # Main prompt input
        prompt = st.text_area(
            "Describe your invitation:",
            placeholder="e.g., Wedding invitation for Sarah and John, June 15th 2025, elegant roses, gold accents",
            height=100,
            help="Be specific about the event, names, dates, colors, and style you want"
        )
        
        # Preset templates
        st.subheader("📝 Quick Templates")
        templates = {
            "Wedding": "Wedding invitation for [Names], [Date], elegant roses, gold accents, romantic theme",
            "Birthday": "Birthday party invitation for [Name]'s [Age]th birthday, [Date], colorful balloons, fun celebration",
            "Baby Shower": "Baby shower invitation, [Date], pink and gold theme, cute animals, elegant script",
            "Corporate Event": "Corporate event invitation, [Event Name], [Date], professional blue theme, modern design",
            "Graduation": "Graduation party invitation for [Name], [Date], cap and diploma, celebration theme"
        }
        
        template_choice = st.selectbox("Choose a template (optional):", ["None"] + list(templates.keys()))
        if template_choice != "None":
            if st.button("Use Template"):
                st.session_state.template_text = templates[template_choice]
        
        if 'template_text' in st.session_state:
            st.text_area("Template text:", value=st.session_state.template_text, height=60, disabled=True)
            if st.button("Apply Template to Prompt"):
                prompt = st.session_state.template_text
        
        # Advanced settings
        with st.expander("⚙️ Advanced Settings"):
            col_width, col_height = st.columns(2)
            with col_width:
                width = st.slider("Width (pixels):", 256, 1024, 512, 64)
            with col_height:
                height = st.slider("Height (pixels):", 256, 1024, 512, 64)
            
            steps = st.slider("Quality (steps):", 10, 50, 20, 5, 
                            help="More steps = better quality but slower generation")
            guidance_scale = st.slider("Creativity vs Accuracy:", 1.0, 20.0, 7.5, 0.5,
                                     help="Higher values follow your prompt more closely")
        
        # Generate button
        generate_btn = st.button("🎨 Generate Invitation", type="primary", use_container_width=True)
    
    with col2:
        st.subheader("🖼️ Generated Invitation")
        
        if generate_btn:
            if not prompt.strip():
                st.error("Please enter a description for your invitation!")
            else:
                try:
                    # Generate the image
                    start_time = time.time()
                    image = generate_invitation(pipe, device, prompt, width, height, steps, guidance_scale)
                    generation_time = time.time() - start_time
                    
                    # Display the result
                    st.image(image, caption="Your AI-Generated Invitation", use_container_width=True)
                    st.success(f"✅ Generated in {generation_time:.1f} seconds!")
                    
                    # Download button
                    buf = BytesIO()
                    image.save(buf, format="PNG")
                    buf.seek(0)
                    
                    st.download_button(
                        label="📥 Download Invitation",
                        data=buf.getvalue(),
                        file_name="ai_invitation.png",
                        mime="image/png",
                        use_container_width=True
                    )
                    
                    # Show generation details
                    with st.expander("📊 Generation Details"):
                        st.write(f"**Prompt used:** {prompt}")
                        st.write(f"**Dimensions:** {width}x{height}")
                        st.write(f"**Steps:** {steps}")
                        st.write(f"**Guidance Scale:** {guidance_scale}")
                        st.write(f"**Generation Time:** {generation_time:.1f} seconds")
                        st.write(f"**Device:** {device.upper()}")
                
                except Exception as e:
                    st.error(f"Failed to generate invitation: {str(e)}")
        else:
            # Placeholder content
            st.info("👆 Fill in the details and click 'Generate Invitation' to create your custom invitation!")
            
            # Show example images or tips
            st.subheader("💡 Tips for better results:")
            st.markdown("""
            - **Be specific**: Include event type, names, dates, colors
            - **Mention style**: elegant, modern, vintage, playful, etc.
            - **Add details**: flowers, borders, fonts, themes
            - **Example**: *"Wedding invitation for Emma and Michael, June 20th 2025, elegant white roses, gold border, classic typography"*
            """)
    
    # Footer
    st.markdown("---")
    st.markdown("*Powered by Stable Diffusion AI • Built with Streamlit*")

if __name__ == "__main__":
    main()