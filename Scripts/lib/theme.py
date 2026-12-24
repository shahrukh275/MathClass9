"""Design tokens for the SSC 2027 General Mathematics deck system."""
from pptx.dml.color import RGBColor

# Palette (navy / white / teal / light grey + restrained accents)
NAVY = RGBColor(0x0F, 0x2A, 0x44)
NAVY_2 = RGBColor(0x17, 0x3B, 0x5C)
TEAL = RGBColor(0x0E, 0x7C, 0x86)
TEAL_LIGHT = RGBColor(0xE3, 0xF2, 0xF3)
AMBER = RGBColor(0xD9, 0x8E, 0x2B)
AMBER_LIGHT = RGBColor(0xFB, 0xF1, 0xDF)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT = RGBColor(0xF4, 0xF6, 0xF9)
LINE = RGBColor(0xD3, 0xDA, 0xE2)
GRAY = RGBColor(0x5B, 0x67, 0x70)
DARK = RGBColor(0x1C, 0x24, 0x2B)
GREEN = RGBColor(0x1E, 0x7B, 0x4F)
GREEN_LIGHT = RGBColor(0xE6, 0xF2, 0xEB)
RED = RGBColor(0xA9, 0x32, 0x2A)
RED_LIGHT = RGBColor(0xF8, 0xE8, 0xE6)

# Bengali needs a font with full conjunct coverage; Nirmala UI ships with
# Windows 10/11. Noto Sans Bengali is the documented alternative.
FONT_BN = "Nirmala UI"
FONT_EN = "Calibri"
FONT_MATH = "Cambria Math"

SLIDE_W = 13.333
SLIDE_H = 7.5

LANG_LABEL = {"bn": "বাংলা", "en": "English"}
SUBJECT = {"bn": "সাধারণ গণিত · নবম–দশম শ্রেণি · এসএসসি ২০২৭",
           "en": "General Mathematics · Class 9–10 · SSC 2027"}
MUTED_ON_NAVY = RGBColor(0x9F, 0xC3, 0xCE)
DECK_LABEL = {"bn": "বাংলা সংস্করণ", "en": "English Edition"}
