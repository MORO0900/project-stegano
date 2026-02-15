from stegano import lsb
from PIL import Image
import io
import streamlit as st


st.set_page_config(page_title='stegano project', layout='centered')

menu = st.sidebar.selectbox('chosse your option',
                            ('hiding text', 'reveal text'))



if menu == 'hiding text':
    uploaded_file = st.file_uploader('upload your pic', type=['png', 'jpg','jpeg'])
    secret_msg = st.text_area('enter your text')

    if uploaded_file and secret_msg:
        image = Image.open(uploaded_file)
        secret_msg = lsb.hide(image, secret_msg)

        buffer = io.BytesIO()
        secret_msg.save(buffer, format='png')
        st.success('hifing operation done successfully')

        st.download_button(
            label= 'download new image',
            data=buffer.getvalue(),
            mime='image/pnj',
            file_name='secret_image.png'
        )

elif menu == 'reveal text':
    secret_file_uploaded = st.file_uploader('chosse new picture', type=['png'])
    image = Image.open(secret_file_uploaded)

    if st.button('extract'):

        hide_msg = lsb.reveal(image)

        if hide_msg:
            st.success('message extracet successfully')
            st.code(hide_msg)

        else:
            st.error('picture not found')
            