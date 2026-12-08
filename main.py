# Mousetrap Journal
# 11/12/26
__author__ = "Deven Surana"

import os
import subprocess
import sys

from rich import print, console
from rich.console import Console
from pick import pick
from PIL import Image, ImageOps
from pathlib import Path
from rich.markdown import Markdown


def main():
    console = Console()
    BASE_DIR = Path(__file__).resolve().parent
    BASE_DIR = BASE_DIR/"Days"

    while True:
        day = pick(["Day 1", "Day 2", "Day 3", "Day 4"], title="Choose a journal day:",
                   indicator="=>", default_index=0)

        match day[0]:
            case "Day 1":
                print()

                md_file = Path(BASE_DIR/"Day1/Day1Journal.md").resolve()
                md_text = md_file.read_text(encoding="utf-8")
                console.print(Markdown(md_text))

                input("Press Enter to continue...")

                selection = 0
                while True:
                    pictures = ["A top-down diagram of the draft mousetrap cart",
                                "Diagram depicting how the mousetrap itself is operated",
                                "Diagram of how pulling/releasing the mousetrap arm pulls the dowel axle and causes the car to move forward", "Exit"]
                    image = pick(pictures, title="Choose an image, or choose exit to move on:", indicator="=>",
                                 default_index=selection)
                    selection = int(image[1])
                    match image[1]:
                        case 0:
                            Image.open(BASE_DIR/"Day1/TopView.jpeg").show()
                        case 1:
                            Image.open(BASE_DIR/"Day1/MousetrapTensionPhysics.jpeg").show()
                        case 2:
                            Image.open(BASE_DIR/"Day1/FrontAxleSetup.jpeg").show()
                        case 3:
                            console.print("Exiting...")
                            break
            case "Day 2":
                print()

                md_file = Path(BASE_DIR/"Day2/Day2Journal.md").resolve()
                md_text = md_file.read_text(encoding="utf-8")
                console.print(Markdown(md_text))

                input("Press Enter to continue...")

                selection = 0
                while True:
                    pictures = ["A picture of our intial cutout template on cardboard",
                                "Toaks and Eshaan working together to cut the carboard out",
                                "Toaks trimming taping after taping two layers together",
                                "Straw axles glued on! plus an example of how an axle would fit into it.",
                                "First wheel connected to the axle with a bottle cap for support",
                                "Exit"]
                    image = pick(pictures, title="Choose an image, or choose exit to move on:", indicator="=>",
                                 default_index=selection)
                    selection = int(image[1])
                    match image[1]:
                        case 0:
                            img = Image.open(BASE_DIR / "Day2/CutoutTemplate.jpeg")
                            img = ImageOps.exif_transpose(img)
                            img.show()
                        case 1:
                            img = Image.open(BASE_DIR / "Day2/ToaksEshaanCutting.jpeg")
                            img = ImageOps.exif_transpose(img)
                            img.show()
                        case 2:
                            img = Image.open(BASE_DIR / "Day2/ToaksCutting.jpeg")
                            img = ImageOps.exif_transpose(img)
                            img.show()
                        case 3:
                            img = Image.open(BASE_DIR / "Day2/CarboardBasewStrawAxles.jpeg")
                            img = ImageOps.exif_transpose(img)
                            img.show()
                        case 4:
                            img = Image.open(BASE_DIR / "Day2/FirstWheelOnAxle.jpeg")
                            img = ImageOps.exif_transpose(img)
                            img.show()
                        case 5:
                            console.print("Exiting...")
                            break
            case "Day 3":
                print()

                md_file = Path(BASE_DIR/"Day3/Day3Journal.md")
                md_text = md_file.read_text(encoding="utf-8")
                console.print(Markdown(md_text))

                input("Press Enter to continue...")

                selection = 0

                while True:
                    pictures = ["Eshaan and Toaks attaching the dowel to the mousetrap with zipties",
                                "Eshaan meauring and cutting the blue string to pull the front axle",
                                "The front axle gaurds I designed to hopefully prevent the string from catching and not propelling the car",
                                "Exit"]
                    image = pick(pictures, title="Choose an image, or choose exit to move on:", indicator="=>",
                                 default_index=selection)
                    selection = int(image[1])
                    match image[1]:
                        case 0:
                            img = Image.open(BASE_DIR / "Day3/AttatchingDoweltoMouseTrap.jpeg")
                            img = ImageOps.exif_transpose(img)
                            img.show()
                        case 1:
                            img = Image.open(BASE_DIR / "Day3/CuttingString.jpeg")
                            img = ImageOps.exif_transpose(img)
                            img.show()
                        case 2:
                            img = Image.open(BASE_DIR / "Day3/FrontAxleThreadGuards.jpeg")
                            img = ImageOps.exif_transpose(img)
                            img.show()
                        case 3:
                            console.print("Exiting...")
                            break
            case "Day 4":
                print()

                md_file = Path(BASE_DIR/"Day4/Day4Journal.md").resolve()
                md_text = md_file.read_text(encoding="utf-8")
                console.print(Markdown(md_text))

                input("Press Enter to continue...")
                selection = 0
                while True:
                    pictures = ["Final view of the top of the cart",
                                "Final view of the side of the cart",
                                "First testing video",
                                "First video analyzation",
                                "Second testing video",
                                "Second video analyzation",
                                "Exit"]
                    image = pick(pictures, title="Choose an image/video, or choose exit to move on:",
                                 indicator="=>", default_index=selection)
                    selection = int(image[1])

                    match image[1]:
                        case 0:
                            img = Image.open(BASE_DIR/"Day4/FinalTopView.jpeg")
                            img = ImageOps.exif_transpose(img)
                            img.show()
                        case 1:
                            img = Image.open(BASE_DIR / "Day4/FinalSideView.jpeg")
                            img = ImageOps.exif_transpose(img)
                            img.show()
                        case 2:
                            path = Path(BASE_DIR/"Day4/mousetrap-test1.MOV")
                            subprocess.run(['open', path])
                        case 3:
                            path = Path(BASE_DIR/"Day4/mousetrap-analyze1.pdf")
                            subprocess.run(['open', path])
                        case 4:
                            path = Path(BASE_DIR/"Day4/mousetrap-test2.mov")
                            subprocess.run(['open', path])
                        case 5:
                            path = Path(BASE_DIR/"Day4/mousetrap-analyze2.pdf")
                            subprocess.run(['open', path])
                        case 6:
                            console.print("Exiting...")
                            break

        if input("Would you like to look at another journal day (y/n) ").lower() == "y":
            subprocess.run(["clear"], check=False)
            continue
        else:
            print("I hope you enjoyed!")
            break


if __name__ == "__main__":
    main()