from urllib.parse import urlparse
import streamlit as st


def set_url_background(
    image_url: str,
    size: str = "cover",
    position: str = "center",
    repeat: str = "no-repeat",
    fixed: bool = True,
    overlay_opacity: float = 0.50,
) -> None:
  """Mengatur background gambar URL dengan lapisan gelap transparan agar teks jelas terbaca.

  Args:
      image_url: URL lengkap gambar (http:// atau https://).
      size: Nilai CSS background-size (mis. "cover", "contain", "70% auto").
      position: Nilai CSS background-position (default "center").
      repeat: Nilai CSS background-repeat (default "no-repeat").
      fixed: Jika True, background tetap diam saat di-scroll ("fixed").
      overlay_opacity: Tingkat kegelapan lapisan di atas gambar (0.0 = tanpa
        lapisan, 0.45 = cukup gelap untuk teks terang).
  """
  parsed = urlparse(image_url.strip())
  if parsed.scheme not in ("http", "https") or not parsed.netloc:
    raise ValueError(
        f"URL tidak valid: '{image_url}'. Gunakan URL http:// atau https://"
    )

  opacity = max(0.0, min(0.95, float(overlay_opacity)))
  attachment = "fixed" if fixed else "scroll"

  # Menumpuk lapisan gelap RGBA di atas gambar background
  overlay_layer = f"linear-gradient(rgba(0, 0, 0, {opacity}), rgba(0, 0, 0, {opacity}))"

  css = f"""
    <style>
    [data-testid="stAppViewContainer"] {{
        background-image: {overlay_layer}, url("{image_url.strip()}");
        background-size: {size};
        background-position: {position};
        background-repeat: {repeat};
        background-attachment: {attachment};
    }}

    [data-testid="stHeader"] {{
        background: rgba(0, 0, 0, 0);
    }}

    /* Memastikan warna teks utama kontras di atas lapisan gelap */
    [data-testid="stMainBlockContainer"] h1,
    [data-testid="stMainBlockContainer"] h2,
    [data-testid="stMainBlockContainer"] h3,
    [data-testid="stMainBlockContainer"] p {{
        color: #FFFFFF;
    }}
    </style>
    """
  st.markdown(css, unsafe_allow_html=True)