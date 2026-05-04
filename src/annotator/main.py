import tkinter as tk
from tkinter import filedialog
import pygame
import sys
from typing import Optional


def get_image_path_user() -> Optional[str]:
  """
  Opens a native file dialog to let the user select an image file.

  Returns:
    str | None: The absolute path to the selected image file, or None if cancelled.
  """
  # Hide Tkinter root windows
  root = tk.Tk()
  root.withdraw()

  # Open file dialog
  image_path = filedialog.askopenfilename(
    title="Select an image",
    filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp")]
  )

  # Close hidden root window after selection
  root.destroy()

  return image_path

def run_pygame_module(image_path: str) -> None:
  """
  Initialized Pygame, loads the specified image, and enters the main display loop.

  Args:
    image_path (str): Path to the image file to load and display
  
  Note:
    This function blocks execution until the user closes the window or presses ESC
  """
  #Launch Pygame with selected file
  pygame.init()

  try:
    image = pygame.image.load(image_path)
  except pygame.error as e:
    print(f"Error loading image: {e}")
    pygame.quit()
    sys.exit()
  
  img_width, img_height = image.get_size()

  screen = pygame.display.set_mode((img_width+10, img_height+10))
  pygame.display.set_caption("Image Annotator Preview")

  # image = image.convert()

  running = True

  clock = pygame.time.Clock()

  while running:
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        running = False
      elif event.type == pygame.KEYDOWN:
        if event.key == pygame.K_ESCAPE:
          running = False
    
    screen.blit(image, (0, 0))

    pygame.display.flip()

    clock.tick(60)
  

  pygame.quit()
  sys.exit()


def main() -> None:
  """
  Orchestrates the workflow: gets user input, then launces the Pygame viewer
  """
  image_path = get_image_path_user()
  run_pygame_module(image_path)


if __name__ == "__main__":
  main()