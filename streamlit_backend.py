import streamlit as st
import requests
from PIL import Image
from io import BytesIO
import json

st.set_page_config(
    page_title="AI Invitation Generator",
    page_icon="🎉",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("🎉 AI Invitation Generator")
st.markdown("Generate beautiful, personalized invitation cards using AI")

st.markdown("---")
st.header("📋 Card Details & Features")

col_info1, col_info2, col_info3 = st.columns(3)

with col_info1:
    st.subheader("🎨 Design Elements")
    st.markdown("""
    **Visual Features:**
    - Elegant gold decorative borders
    - Double-line border frame design
    - Centered text layout
    - Professional typography
    - Decorative corner accents
    - Gold dot pattern elements
    """)

with col_info2:
    st.subheader("📝 Text Layout")
    st.markdown("""
    **Content Structure:**
    - "INVITATION" title header
    - Custom event description
    - Automatic text wrapping
    - Centered alignment
    - "You are cordially invited" footer
    - Multiple font sizes for hierarchy
    """)

with col_info3:
    st.subheader("🖼️ Card Specifications")
    st.markdown("""
    **Technical Details:**
    - Default size: 512x512 pixels
    - High-quality PNG format
    - Print-ready resolution
    - Elegant cream background
    - Professional color scheme
    - Instant generation (Demo Mode)
    """)

st.subheader("🎨 Color Palette")
col_color1, col_color2, col_color3, col_color4 = st.columns(4)

with col_color1:
    st.markdown('<div style="background-color:#f8f5f0; padding:20px; border-radius:5px; text-align:center; color:#2c3e50;"><b>Background</b><br>#f8f5f0<br>Cream White</div>', unsafe_allow_html=True)

with col_color2:
    st.markdown('<div style="background-color:#d4af37; padding:20px; border-radius:5px; text-align:center; color:white;"><b>Borders</b><br>#d4af37<br>Elegant Gold</div>', unsafe_allow_html=True)

with col_color3:
    st.markdown('<div style="background-color:#2c3e50; padding:20px; border-radius:5px; text-align:center; color:white;"><b>Main Text</b><br>#2c3e50<br>Dark Blue</div>', unsafe_allow_html=True)

with col_color4:
    st.markdown('<div style="background-color:#7f8c8d; padding:20px; border-radius:5px; text-align:center; color:white;"><b>Subtitle</b><br>#7f8c8d<br>Gray Blue</div>', unsafe_allow_html=True)

st.markdown("---")

st.sidebar.header("🎨 Card Customization")

api_url = st.sidebar.text_input("FastAPI Backend URL", value="http://localhost:8000")

st.sidebar.subheader("📝 Event Details")

event_type = st.sidebar.selectbox(
    "Event Type",
    ["Wedding", "Birthday", "Graduation", "Anniversary", "Baby Shower", "Holiday Party", "Business Event", "Other"]
)

if event_type == "Wedding":
    bride_name = st.sidebar.text_input("Bride's Name", placeholder="Enter bride's name")
    groom_name = st.sidebar.text_input("Groom's Name", placeholder="Enter groom's name")
    names_display = f"{bride_name} & {groom_name}" if bride_name and groom_name else ""
elif event_type == "Birthday":
    celebrant_name = st.sidebar.text_input("Birthday Person's Name", placeholder="Enter name")
    age = st.sidebar.text_input("Age (optional)", placeholder="e.g., 25th")
    names_display = f"{celebrant_name}'s {age} Birthday" if celebrant_name else ""
elif event_type == "Graduation":
    graduate_name = st.sidebar.text_input("Graduate's Name", placeholder="Enter graduate's name")
    degree = st.sidebar.text_input("Degree/Achievement", placeholder="e.g., Bachelor's Degree")
    names_display = f"{graduate_name}'s {degree} Graduation" if graduate_name else ""
else:
    event_name = st.sidebar.text_input("Event Name", placeholder="Enter event name")
    host_name = st.sidebar.text_input("Host Name (optional)", placeholder="Enter host name")
    names_display = f"{event_name}" + (f" by {host_name}" if host_name else "")

event_date = st.sidebar.date_input("Event Date")
event_time = st.sidebar.time_input("Event Time")

venue_name = st.sidebar.text_input("Venue Name", placeholder="e.g., Grand Ballroom")
venue_address = st.sidebar.text_area("Venue Address", placeholder="Enter full address", height=80)

st.sidebar.subheader("🎨 Style & Theme")
color_theme = st.sidebar.selectbox(
    "Color Theme",
    ["Elegant Gold (Default)", "Classic Blue", "Rose Gold", "Silver Elegance", "Vintage Green"]
)

style_preference = st.sidebar.selectbox(
    "Style Preference",
    ["Formal & Elegant", "Modern & Clean", "Vintage & Classic", "Fun & Colorful", "Minimalist"]
)

st.sidebar.subheader("📋 Additional Information")
dress_code = st.sidebar.text_input("Dress Code (optional)", placeholder="e.g., Formal Attire")
rsvp_info = st.sidebar.text_input("RSVP Information (optional)", placeholder="e.g., RSVP by Dec 1st")
special_notes = st.sidebar.text_area("Special Notes (optional)", placeholder="Any special instructions or notes", height=60)

with st.sidebar.expander("⚙️ Technical Settings"):
    width = st.slider("Width", min_value=256, max_value=1024, value=512, step=64)
    height = st.slider("Height", min_value=256, max_value=1024, value=512, step=64)
    steps = st.slider("Inference Steps", min_value=10, max_value=50, value=20, step=5)
    guidance_scale = st.slider("Guidance Scale", min_value=1.0, max_value=15.0, value=7.5, step=0.5)

col1, col2 = st.columns([1, 1])

with col1:
    st.header("📝 Invitation Preview")
    
    if names_display or event_date:
        st.subheader("📋 Card Content Preview:")
        
        preview_text = []
        if names_display:
            preview_text.append(f"**{names_display}**")
        
        if event_date:
            date_str = event_date.strftime("%B %d, %Y")
            time_str = event_time.strftime("%I:%M %p") if event_time else ""
            preview_text.append(f"📅 {date_str}" + (f" at {time_str}" if time_str else ""))
        
        if venue_name:
            preview_text.append(f"📍 {venue_name}")
        
        if venue_address:
            preview_text.append(f"🏠 {venue_address}")
        
        if dress_code:
            preview_text.append(f"👔 Dress Code: {dress_code}")
        
        if rsvp_info:
            preview_text.append(f"📞 RSVP: {rsvp_info}")
        
        if special_notes:
            preview_text.append(f"📝 {special_notes}")
        
        for text in preview_text:
            st.markdown(text)
        
        st.markdown(f"**Style:** {style_preference}")
        st.markdown(f"**Theme:** {color_theme}")
        
    else:
        st.info("👈 Fill in the event details in the sidebar to see a preview of your invitation content!")
    
    can_generate = bool(names_display and event_date)
    
    if not can_generate:
        st.warning("⚠️ Please fill in at least the event name/names and date to generate your invitation.")
    
    if st.button("🎨 Generate Invitation", type="primary", use_container_width=True, disabled=not can_generate):
        prompt_parts = []
        
        prompt_parts.append(f"{event_type} invitation")
        if names_display:
            prompt_parts.append(f"for {names_display}")
        
        date_str = event_date.strftime("%B %d, %Y")
        time_str = event_time.strftime("%I:%M %p") if event_time else ""
        prompt_parts.append(f"on {date_str}")
        if time_str:
            prompt_parts.append(f"at {time_str}")
        
        if venue_name:
            prompt_parts.append(f"at {venue_name}")
        if venue_address:
            prompt_parts.append(f"located at {venue_address}")
        
        prompt_parts.append(f"{style_preference.lower()} style")
        prompt_parts.append(f"{color_theme.lower()} theme")
        
        if dress_code:
            prompt_parts.append(f"dress code: {dress_code}")
        if rsvp_info:
            prompt_parts.append(f"RSVP: {rsvp_info}")
        if special_notes:
            prompt_parts.append(special_notes)
        
        final_prompt = ", ".join(prompt_parts)
        
        with st.spinner("Generating your personalized invitation... This may take a few moments."):
            try:
                payload = {
                    "prompt": final_prompt,
                    "width": width,
                    "height": height,
                    "steps": steps,
                    "guidance_scale": guidance_scale
                }
                
                response = requests.post(
                    f"{api_url}/generate",
                    json=payload,
                    timeout=120
                )
                
                if response.status_code == 200:
                    image = Image.open(BytesIO(response.content))
                    st.session_state['generated_image'] = image
                    st.session_state['card_details'] = {
                        'event_type': event_type,
                        'names': names_display,
                        'date': date_str,
                        'time': time_str,
                        'venue': venue_name,
                        'style': style_preference,
                        'theme': color_theme
                    }
                    st.success("Invitation generated successfully!")
                else:
                    st.error(f"Error generating invitation: {response.status_code}")
                    if response.text:
                        st.error(f"Details: {response.text}")
                        
            except requests.exceptions.ConnectionError:
                st.error("❌ Cannot connect to the FastAPI backend. Please make sure it's running!")
                st.info("Start your FastAPI server with: `uvicorn main_demo:app --host 0.0.0.0 --port 8000`")
            except requests.exceptions.Timeout:
                st.error("⏰ Request timed out. The generation is taking too long.")
            except Exception as e:
                st.error(f"An unexpected error occurred: {str(e)}")

with col2:
    st.header("🎉 Generated Invitation")
    
    if 'generated_image' in st.session_state:
        image = st.session_state['generated_image']
        st.image(image, caption="Your personalized invitation", use_column_width=True)
        
        if 'card_details' in st.session_state:
            details = st.session_state['card_details']
            st.subheader("📊 Your Invitation Details")
            
            col_details1, col_details2 = st.columns(2)
            
            with col_details1:
                st.metric("Event Type", details['event_type'])
                st.metric("Names/Title", details['names'] or "Not specified")
                st.metric("Date", details['date'])
            
            with col_details2:
                st.metric("Time", details['time'] or "Not specified")
                st.metric("Style", details['style'])
                st.metric("Theme", details['theme'])
        
        st.subheader("📋 Technical Specifications")
        col_tech1, col_tech2 = st.columns(2)
        
        with col_tech1:
            st.metric("Dimensions", f"{image.size[0]} × {image.size[1]} px")
            st.metric("Format", "PNG")
        
        with col_tech2:
            st.metric("Quality", "Print Ready")
            st.metric("File Size", f"{len(BytesIO().getvalue()) // 1024} KB (approx)")
        
        buf = BytesIO()
        image.save(buf, format="PNG")
        buf.seek(0)
        
        filename = f"invitation_{event_type.lower()}_{event_date.strftime('%Y%m%d')}.png"
        
        st.download_button(
            label="📥 Download Your Invitation",
            data=buf.getvalue(),
            file_name=filename,
            mime="image/png",
            use_container_width=True
        )
        
    else:
        st.info("👈 Fill in your event details and click 'Generate Invitation' to create your personalized card!")
        
        st.markdown("### 🎨 Sample Layout Preview:")
        st.markdown("""
        ```
        ╔══════════════════════════════════════╗
        ║                                      ║
        ║            INVITATION                ║
        ║            ─────────                 ║
        ║                                      ║
        ║     [Your Event Name/Names]          ║
        ║     [Date and Time]                  ║
        ║     [Venue Information]              ║
        ║     [Additional Details]             ║
        ║                                      ║
        ║         • • • • •                    ║
        ║                                      ║
        ║      You are cordially invited       ║
        ║                                      ║
        ╚══════════════════════════════════════╝
        ```
        """)

st.sidebar.markdown("---")
st.sidebar.markdown("### Backend Status")

try:
    health_response = requests.get(f"{api_url}/", timeout=5)
    if health_response.status_code == 200:
        st.sidebar.success("✅ Backend connected")
        if "Demo Mode" in health_response.text:
            st.sidebar.info("🎯 Running in Demo Mode")
    else:
        st.sidebar.error("❌ Backend error")
except:
    st.sidebar.error("❌ Backend not reachable")
    st.sidebar.info("Make sure FastAPI is running on the specified URL")