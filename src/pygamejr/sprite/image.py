import math
import pathlib
import pygame
from .base import BaseSprite


def _crop_alpha(surface):
    """
    Обрезает прозрачные области вокруг изображения.
    Возвращает новый Surface, содержащий только видимую часть.
    """
    rect = surface.get_bounding_rect()
    cropped = surface.subsurface(rect)
    # Делаем копию, чтобы получить независимый Surface
    return cropped.copy()


def _make_original_surface(
    filename: str | pathlib.Path | None,
    image: pygame.Surface | str | pathlib.Path | None,
    crop_alpha: bool,
) -> pygame.Surface:
    if filename:
        surf = pygame.image.load(filename).convert_alpha()
    elif image is not None:
        if isinstance(image, pygame.Surface):
            surf = image
        else:
            surf = pygame.image.load(image).convert_alpha()
    else:
        raise ValueError("ImageSprite requires either filename or image")
    if crop_alpha:
        surf = _crop_alpha(surf)
    return surf


class ImageSprite(BaseSprite):
    def __init__(
            self,
            filename: str | pathlib.Path = None,
            image: pygame.Surface = None,
            crop_alpha: bool = True,
            sprite_angle: float = 0,
            scene=None,
            *args):
        super().__init__(sprite_angle, scene=scene, *args)
        self._original_image = _make_original_surface(filename, image, crop_alpha)
        self._scaled_image = self._original_image
        self._scale = 1.0
        self._sync_display_image(preserve_center=False)

    def _sync_display_image(self, preserve_center: bool):
        self.image = pygame.transform.rotate(self._scaled_image, self._angle)
        if preserve_center:
            self.rect = self.image.get_frect(center=self.rect.center)
        else:
            self.rect = self.image.get_frect()
        self.mask = pygame.mask.from_surface(self.image)

    def set_image(
            self,
            filename: str | pathlib.Path = None,
            image: pygame.Surface = None,
            crop_alpha: bool = True):
        """
        Replace the sprite texture, resetting the scale and keeping its center and rotation.
        Pass either filename or image, the same as for the constructor.
        """
        self._original_image = _make_original_surface(filename, image, crop_alpha)
        self._scaled_image = self._original_image
        self._scale = 1.0
        self._sync_display_image(preserve_center=True)

    @property
    def scale(self) -> float:
        """Scale relative to the original image. Setting it keeps the center and rotation."""
        return self._scale

    @scale.setter
    def scale(self, factor: float) -> None:
        width, height = self._original_image.get_size()
        if not math.isfinite(factor) or width * factor < 1 or height * factor < 1:
            raise ValueError("Scale factor must be finite and produce an image at least one pixel wide and high")
        if factor == 1:
            self._scaled_image = self._original_image
        elif self._original_image.get_bitsize() < 24:
            self._scaled_image = pygame.transform.scale_by(self._original_image, factor)
        else:
            self._scaled_image = pygame.transform.smoothscale_by(self._original_image, factor)
        self._scale = factor
        self._sync_display_image(preserve_center=True)

    def rotate(self, angle: float):
        super().rotate(angle)
        self._sync_display_image(preserve_center=True)

    def turn_left(self, angle: float = 1):
        self.rotate(-angle)

    def turn_right(self, angle: float = 1):
        self.rotate(angle)
