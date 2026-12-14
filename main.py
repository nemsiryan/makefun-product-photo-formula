"""Write and print the product photo formula and its example."""

from pathlib import Path


text = 'Formula: "Studio product photo of [product + material + color] on [surface], [background color] seamless backdrop, [angle: 45-degree hero / top-down flat lay / eye-level], [lens: 85mm f/8], [lighting: large softbox camera-left at 45 degrees, white bounce card right, rim light behind], [props: max 2, same palette], [style: premium e-commerce, true color, sharp label], no text, no hands, no watermark." Example: "Studio product photo of a matte black stainless-steel water bottle with brushed cap on wet dark slate, deep charcoal seamless backdrop, 45-degree hero angle, 85mm f/8, large softbox camera-left at 45 degrees, white bounce card right, thin rim light behind to separate the silhouette, two water droplets and one eucalyptus leaf as props, premium e-commerce style, true color, sharp label, no text, no hands, no watermark."'
output_path = Path("/output/entry.txt")

try:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text)
except OSError:
    output_path = Path("entry.txt")
    output_path.write_text(text)

print(text)
