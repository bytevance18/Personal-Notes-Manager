from pathlib import Path
import customtkinter as ctk
import cv2
import numpy as np
from PIL import Image


class AssetLoader:
    """Loads theme-specific UI illustrations, removes backgrounds and caches CTkImages."""

    # key -> (dark_filename, light_filename, default_size)
    ASSET_SPECS: dict[str, tuple[str, str, tuple[int, int]]] = {
        "header_wave": ("header-wave-dark.png", "header-wave-light.png", (800, 160)),
        "hero": ("hero-illustration-dark.png", "hero-illustration-light.png", (180, 180)),
        "add": ("add-illustration-dark.png", "add-illustration-light.png", (160, 160)),
        "view": ("view-illustration-dark.png", "view-illustration-light.png", (160, 160)),
        "search": ("search-illustration-dark.png", "search-illustration-light.png", (160, 160)),
        "delete": ("delete-illustration-dark.png", "delete-illustration-light.png", (160, 160)),
        "clear": ("clear-illustration-dark.png", "clear-illustration-light.png", (160, 160)),
        "home_empty": ("home-empty-dark.png", "home-empty-light.png", (130,130)),
        "search_icon": ("search-icon-dark.png", "search-icon-light.png", (22,22)),
    }

    def __init__(self, assets_dir: str | Path = "assets"):
        base_dir = Path(__file__).resolve().parent
        path = Path(assets_dir)

        self.assets_dir = path if path.is_absolute() else base_dir / path
        self.current_theme = "dark"

        self._cache: dict[tuple, ctk.CTkImage] = {}

    # Change active theme
    def set_theme(self, theme: str):
        if theme not in ("dark", "light"):
            raise ValueError("Theme must be either 'dark' or 'light'.")

        self.current_theme = theme

    # Remove Gemini watermark
    def remove_gemini_watermark(self, img: Image.Image) -> Image.Image:
        image = np.array(img.convert("RGB"))
        height, width = image.shape[:2]

        x1, x2 = int(width * 0.85), int(width * 0.98)
        y1, y2 = int(height * 0.85), int(height * 0.98)

        roi = image[y1:y2, x1:x2]
        gray = cv2.cvtColor(roi, cv2.COLOR_RGB2GRAY)

        bg_gray = int(np.median(gray))
        roi_mask = np.where(
            np.abs(gray.astype(int) - bg_gray) > 12,
            255,
            0
        ).astype(np.uint8)

        kernel = np.ones((3, 3), np.uint8)
        roi_mask = cv2.dilate(roi_mask, kernel, iterations=1)

        mask = np.zeros((height, width), dtype=np.uint8)
        mask[y1:y2, x1:x2] = roi_mask

        result = cv2.inpaint(image, mask, 7, cv2.INPAINT_TELEA)

        return Image.fromarray(result).convert("RGBA")

    # Load and process individual image
# Load and process individual image
    def _load_variant(
        self,
        filename: str,
        tolerance: int = 18,
        feather: int = 12,
        remove_watermark: bool = True,
        wave_alpha: float = 0.3,
    ) -> Image.Image | None:

        img_path = self.assets_dir / filename

        if not img_path.exists():
            return None

        img = Image.open(img_path).convert("RGBA")

        if remove_watermark:
            img = self.remove_gemini_watermark(img)

        rgba = np.array(img, dtype=np.float32)

        rgb = rgba[:, :, :3]
        alpha = rgba[:, :, 3]

        # Sample background colour
        if filename == "search-icon-dark.png":
            bg = np.array([0, 0, 0], dtype=np.float32)
            tolerance = 55
            feather = 30
        else:
            bg_r, bg_g, bg_b, _ = img.getpixel((4, 4))
            bg = np.array([bg_r, bg_g, bg_b], dtype=np.float32)

        dist = np.linalg.norm(rgb - bg, axis=2)

        max_dist = tolerance + feather

        new_alpha = np.where(
            dist <= tolerance,
            0.0,
            np.where(
                dist < max_dist,
                alpha * np.clip(
                    (dist - tolerance) / max(feather, 1),
                    0.0,
                    1.0
                ),
                alpha
            )
        )

        # Reduce header wave transparency
        if filename.startswith("header-wave"):
            new_alpha = new_alpha * wave_alpha

        rgba[:, :, 3] = np.clip(new_alpha, 0, 255)

        return Image.fromarray(rgba.astype(np.uint8), mode="RGBA")
    # Retrieve theme-specific image
    def get(
        self,
        asset_key: str,
        size: tuple[int, int] | None = None,
        tolerance: int = 18,
        feather: int = 12,
        remove_watermark: bool = True,
    ) -> ctk.CTkImage:

        if asset_key not in self.ASSET_SPECS:
            valid_keys = ", ".join(self.ASSET_SPECS.keys())
            raise KeyError(
                f"Unknown asset key '{asset_key}'. Valid keys: {valid_keys}"
            )

        dark_file, light_file, default_size = self.ASSET_SPECS[asset_key]

        target_size = size or default_size

        # Select filename according to active theme
        filename = light_file if self.current_theme == "light" else dark_file
        fallback = dark_file if self.current_theme == "light" else light_file

        cache_key = (
            asset_key,
            self.current_theme,
            target_size,
            tolerance,
            feather,
            remove_watermark
        )

        if cache_key in self._cache:
            return self._cache[cache_key]

        # Load selected variant
        img = self._load_variant(
            filename,
            tolerance=tolerance,
            feather=feather,
            remove_watermark=remove_watermark
        )

        # Fallback if selected variant is missing
        if img is None:
            img = self._load_variant(
                fallback,
                tolerance=tolerance,
                feather=feather,
                remove_watermark=remove_watermark
            )

        if img is None:
            raise FileNotFoundError(
                f"Neither '{dark_file}' nor '{light_file}' found in {self.assets_dir}"
            )

        # Use the same image for both appearance modes
        ctk_img = ctk.CTkImage(
            light_image=img,
            dark_image=img,
            size=target_size
        )

        self._cache[cache_key] = ctk_img

        return ctk_img