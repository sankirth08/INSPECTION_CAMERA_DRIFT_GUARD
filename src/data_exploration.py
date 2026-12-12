from pathlib import Path
import pandas as pd

from src.data_loader import find_images


def explore_dataset(data_dir):

    data_dir = Path(data_dir)

    if not data_dir.exists():
        raise FileNotFoundError(data_dir)

    rows = []

    for folder in sorted(data_dir.rglob("*")):

        if folder.is_dir():

            images = find_images(folder)

            if images:
                rows.append({
                    "Folder": str(folder.relative_to(data_dir)),
                    "Image Count": len(images)
                })

    return pd.DataFrame(rows)


if __name__ == "__main__":

    project_dir = Path(__file__).resolve().parents[1]

    data_dir = project_dir / "data" / "raw"

    result = explore_dataset(data_dir)

    print(result)

    print("\nTotal images:", result["Image Count"].sum())