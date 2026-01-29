import mss 
import pytesseract
import deepl 
import json 
from PIL import Image
from functools import lru_cache

from overlay import Overlay
from config import DEEPL_AUTH_KEY

"""
Capture class to take screenshots, extract text using OCR, and translate it using DeepL API.
Currently translates to German, switch TARGET_LANG to your desired language code.
For other language codes, check out https://developers.deepl.com/docs/getting-started/supported-languages.
"""

class Capture:
    def __init__(self, monitor_number=1): 
      self.sct = mss.mss()
      self.monitor_number = monitor_number
      self.target_lang = "DE" 
      self.previous_text = ""
      self.translator = deepl.Translator(DEEPL_AUTH_KEY)
      
      with open('config.json', 'r') as f:
          cfg = json.load(f)["monitors"][str(self.monitor_number)]

      self.monitor = {
          "top": cfg["top"],
          "left": cfg["left"],
          "width": cfg["width"],
          "height": cfg["height"]
      }

    def __normalize_text(self, text: str) -> str:
      """
      Removes extra spaces and trims the text.
      Removes special characters that may interfere with translation (&, %, $, etc.)
      """
      return " ".join(text.split()).replace("&", "").replace("%", "").replace("$", "").replace("#", "").replace("@", "").replace("*", "").replace("^", "").replace("~", "").replace(">", "").replace("<", "").replace("`", "").replace("|", "")
    
    def capture(self) -> str:
      try: 
        sct_img = self.sct.grab(self.monitor) 
        img = Image.frombytes('RGB', sct_img.size, sct_img.rgb)
        # reject low confidence text by returning previous text
        text = pytesseract.image_to_data(img)
        lines = text.splitlines()[1:]  # Skip header line
        extracted_text = []
        for line in lines:
            parts = line.split('\t')
            if len(parts) >= 12:
                conf = float(parts[10])
                word = parts[11]
                if conf > 80:  # Confidence threshold
                    extracted_text.append(word)
        text = self.__normalize_text(" ".join(extracted_text))
      except Exception as e: 
          print(f"Capture error: {e}")
          text = ""
      if text and text.__len__() < 2:
        return self.previous_text
      return text if text else self.previous_text

    @lru_cache(maxsize=128)
    def translate(self, text) -> str: 
      try: 
         res = self.translator.translate_text(text, target_lang=self.target_lang)
      except deepl.DeepLException as e:
          print(f"Translation error: {e}")
          return ""
      return str(res)