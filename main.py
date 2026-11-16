# Mousetrap Journal
# 11/12/26
__author__ = "Deven Surana"

from rich import print, console
from rich.console import Console
from pick import pick
from PIL import Image
from pathlib import Path
from rich.markdown import Markdown



def main():
    console = Console()
    BASE_DIR = Path(__file__).resolve().parent


    day = pick(["Day 1"], title="Choose a journal day:", indicator="=>", default_index=0)

    match day[0]:
        case "Day 1":
            print()

            print(BASE_DIR)
            md_file = Path(BASE_DIR/"Day1/Day1Journal.md").resolve()
            md_text = md_file.read_text(encoding="utf-8")
            console.print(Markdown(md_text))

            input("Press Enter to continue...")

            selection = 0
            while True:
                pictures = ["A top-down diagram of the draft mousetrap cart", "Diagram depicting how the mousetrap itself is operated", "Diagram of how pulling/releasing the mousetrap arm pulls the dowel axle and causes the car to move forward", "Exit"]
                image = pick(pictures, title="Choose an image, or choose exit to move one:", indicator="=>", default_index=selection)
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
            pass
        case "Day 3":
            pass
        case "Day 4":
            pass


if __name__ == "__main__":
    main()