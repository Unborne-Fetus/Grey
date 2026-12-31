#!/usr/bin/env python3
"""Grey's independent read-only preflight for the approved existing-species/move balance.
This tool does not build a ROM, modify data, expand the roster or verify engine integration.
"""
import argparse
from pathlib import Path
import json
import re

EXPECTED = [
  {
    "path": "data/pml/personal/012.yml",
    "fields": {
      "Base Special Attack": 90
    }
  },
  {
    "path": "data/pml/personal/015.yml",
    "fields": {
      "Base Attack": 90
    }
  },
  {
    "path": "data/pml/personal/018.yml",
    "fields": {
      "Base Speed": 101
    }
  },
  {
    "path": "data/pml/personal/024.yml",
    "fields": {
      "Base Attack": 95
    }
  },
  {
    "path": "data/pml/personal/025.yml",
    "fields": {
      "Base Defense": 40,
      "Base Special Defense": 50
    }
  },
  {
    "path": "data/pml/personal/026.yml",
    "fields": {
      "Base Speed": 110
    }
  },
  {
    "path": "data/pml/personal/031.yml",
    "fields": {
      "Base Attack": 92
    }
  },
  {
    "path": "data/pml/personal/034.yml",
    "fields": {
      "Base Attack": 102
    }
  },
  {
    "path": "data/pml/personal/036.yml",
    "fields": {
      "Base Special Attack": 95
    }
  },
  {
    "path": "data/pml/personal/040.yml",
    "fields": {
      "Base Special Attack": 85
    }
  },
  {
    "path": "data/pml/personal/045.yml",
    "fields": {
      "Base Special Attack": 110
    }
  },
  {
    "path": "data/pml/personal/051.yml",
    "fields": {
      "Base Attack": 100
    }
  },
  {
    "path": "data/pml/personal/062.yml",
    "fields": {
      "Base Attack": 95
    }
  },
  {
    "path": "data/pml/personal/065.yml",
    "fields": {
      "Base Special Defense": 95
    }
  },
  {
    "path": "data/pml/personal/071.yml",
    "fields": {
      "Base Special Defense": 70
    }
  },
  {
    "path": "data/pml/personal/076.yml",
    "fields": {
      "Base Attack": 120
    }
  },
  {
    "path": "data/pml/personal/083.yml",
    "fields": {
      "Base Attack": 90
    }
  },
  {
    "path": "data/pml/personal/085.yml",
    "fields": {
      "Base Speed": 110
    }
  },
  {
    "path": "data/pml/personal/101.yml",
    "fields": {
      "Base Speed": 150
    }
  },
  {
    "path": "data/pml/personal/103.yml",
    "fields": {
      "Base Special Defense": 75
    }
  },
  {
    "path": "data/pml/personal/164.yml",
    "fields": {
      "Base Special Attack": 86
    }
  },
  {
    "path": "data/pml/personal/168.yml",
    "fields": {
      "Base Special Defense": 70
    }
  },
  {
    "path": "data/pml/personal/181.yml",
    "fields": {
      "Base Defense": 85
    }
  },
  {
    "path": "data/pml/personal/182.yml",
    "fields": {
      "Base Defense": 95
    }
  },
  {
    "path": "data/pml/personal/184.yml",
    "fields": {
      "Base Special Attack": 60
    }
  },
  {
    "path": "data/pml/personal/189.yml",
    "fields": {
      "Base Special Defense": 95
    }
  },
  {
    "path": "data/pml/personal/211.yml",
    "fields": {
      "Base Defense": 85
    }
  },
  {
    "path": "data/pml/personal/219.yml",
    "fields": {
      "Base HP": 60,
      "Base Special Attack": 90
    }
  },
  {
    "path": "data/pml/personal/222.yml",
    "fields": {
      "Base HP": 65,
      "Base Defense": 95,
      "Base Special Defense": 95
    }
  },
  {
    "path": "data/pml/personal/226.yml",
    "fields": {
      "Base HP": 85
    }
  },
  {
    "path": "data/pml/personal/267.yml",
    "fields": {
      "Base Special Attack": 100
    }
  },
  {
    "path": "data/pml/personal/277.yml",
    "fields": {
      "Base Special Attack": 75
    }
  },
  {
    "path": "data/pml/personal/279.yml",
    "fields": {
      "Base Special Attack": 95
    }
  },
  {
    "path": "data/pml/personal/284.yml",
    "fields": {
      "Base Speed": 80,
      "Base Special Attack": 100
    }
  },
  {
    "path": "data/pml/personal/295.yml",
    "fields": {
      "Base Special Defense": 73
    }
  },
  {
    "path": "data/pml/personal/301.yml",
    "fields": {
      "Base Speed": 90
    }
  },
  {
    "path": "data/pml/personal/313.yml",
    "fields": {
      "Base Defense": 75,
      "Base Special Defense": 85
    }
  },
  {
    "path": "data/pml/personal/314.yml",
    "fields": {
      "Base Defense": 75,
      "Base Special Defense": 85
    }
  },
  {
    "path": "data/pml/personal/337.yml",
    "fields": {
      "Base HP": 90
    }
  },
  {
    "path": "data/pml/personal/338.yml",
    "fields": {
      "Base HP": 90
    }
  },
  {
    "path": "data/pml/personal/358.yml",
    "fields": {
      "Base HP": 75,
      "Base Defense": 80,
      "Base Special Defense": 90
    }
  },
  {
    "path": "data/pml/personal/398.yml",
    "fields": {
      "Base Special Defense": 60
    }
  },
  {
    "path": "data/pml/personal/407.yml",
    "fields": {
      "Base Defense": 65
    }
  },
  {
    "path": "data/pml/personal/488.yml",
    "fields": {
      "Base Defense": 110,
      "Base Special Defense": 120
    }
  },
  {
    "path": "data/pml/personal/508.yml",
    "fields": {
      "Base Attack": 110
    }
  },
  {
    "path": "data/pml/personal/521.yml",
    "fields": {
      "Base Attack": 115
    }
  },
  {
    "path": "data/pml/personal/526.yml",
    "fields": {
      "Base Special Defense": 80
    }
  },
  {
    "path": "data/pml/personal/527.yml",
    "fields": {
      "Base HP": 65
    }
  },
  {
    "path": "data/pml/personal/537.yml",
    "fields": {
      "Base Attack": 95
    }
  },
  {
    "path": "data/pml/personal/542.yml",
    "fields": {
      "Base Special Defense": 80
    }
  },
  {
    "path": "data/pml/personal/545.yml",
    "fields": {
      "Base Attack": 100
    }
  },
  {
    "path": "data/pml/personal/553.yml",
    "fields": {
      "Base Defense": 80
    }
  },
  {
    "path": "data/pml/personal/558.yml",
    "fields": {
      "Base Attack": 105
    }
  },
  {
    "path": "data/pml/personal/614.yml",
    "fields": {
      "Base Attack": 130
    }
  },
  {
    "path": "data/pml/personal/615.yml",
    "fields": {
      "Base HP": 80,
      "Base Defense": 50
    }
  },
  {
    "path": "data/pml/moves/014.yml",
    "fields": {
      "Base PP": 20
    }
  },
  {
    "path": "data/pml/moves/022.yml",
    "fields": {
      "Power": 45,
      "Base PP": 25
    }
  },
  {
    "path": "data/pml/moves/033.yml",
    "fields": {
      "Power": 40
    }
  },
  {
    "path": "data/pml/moves/042.yml",
    "fields": {
      "Power": 25,
      "Accuracy": 95
    }
  },
  {
    "path": "data/pml/moves/053.yml",
    "fields": {
      "Power": 90
    }
  },
  {
    "path": "data/pml/moves/056.yml",
    "fields": {
      "Power": 110
    }
  },
  {
    "path": "data/pml/moves/057.yml",
    "fields": {
      "Power": 90
    }
  },
  {
    "path": "data/pml/moves/058.yml",
    "fields": {
      "Power": 90
    }
  },
  {
    "path": "data/pml/moves/059.yml",
    "fields": {
      "Power": 110
    }
  },
  {
    "path": "data/pml/moves/066.yml",
    "fields": {
      "Base PP": 20
    }
  },
  {
    "path": "data/pml/moves/074.yml",
    "fields": {
      "Base PP": 20
    }
  },
  {
    "path": "data/pml/moves/085.yml",
    "fields": {
      "Power": 90
    }
  },
  {
    "path": "data/pml/moves/086.yml",
    "fields": {
      "Accuracy": 90
    }
  },
  {
    "path": "data/pml/moves/087.yml",
    "fields": {
      "Power": 110
    }
  },
  {
    "path": "data/pml/moves/105.yml",
    "fields": {
      "Base PP": 5
    }
  },
  {
    "path": "data/pml/moves/107.yml",
    "fields": {
      "Base PP": 10
    }
  },
  {
    "path": "data/pml/moves/112.yml",
    "fields": {
      "Base PP": 20
    }
  },
  {
    "path": "data/pml/moves/122.yml",
    "fields": {
      "Power": 30
    }
  },
  {
    "path": "data/pml/moves/123.yml",
    "fields": {
      "Power": 30
    }
  },
  {
    "path": "data/pml/moves/126.yml",
    "fields": {
      "Power": 110
    }
  },
  {
    "path": "data/pml/moves/130.yml",
    "fields": {
      "Power": 130,
      "Base PP": 10
    }
  },
  {
    "path": "data/pml/moves/135.yml",
    "fields": {
      "Base PP": 5
    }
  },
  {
    "path": "data/pml/moves/137.yml",
    "fields": {
      "Accuracy": 100
    }
  },
  {
    "path": "data/pml/moves/139.yml",
    "fields": {
      "Accuracy": 90
    }
  },
  {
    "path": "data/pml/moves/141.yml",
    "fields": {
      "Power": 80,
      "Base PP": 10
    }
  },
  {
    "path": "data/pml/moves/145.yml",
    "fields": {
      "Power": 40
    }
  },
  {
    "path": "data/pml/moves/149.yml",
    "fields": {
      "Accuracy": 100
    }
  },
  {
    "path": "data/pml/moves/151.yml",
    "fields": {
      "Base PP": 20
    }
  },
  {
    "path": "data/pml/moves/152.yml",
    "fields": {
      "Power": 100
    }
  },
  {
    "path": "data/pml/moves/156.yml",
    "fields": {
      "Base PP": 5
    }
  },
  {
    "path": "data/pml/moves/168.yml",
    "fields": {
      "Power": 60,
      "Base PP": 25
    }
  },
  {
    "path": "data/pml/moves/173.yml",
    "fields": {
      "Power": 50
    }
  },
  {
    "path": "data/pml/moves/207.yml",
    "fields": {
      "Accuracy": 85
    }
  },
  {
    "path": "data/pml/moves/208.yml",
    "fields": {
      "Base PP": 5
    }
  },
  {
    "path": "data/pml/moves/210.yml",
    "fields": {
      "Power": 40
    }
  },
  {
    "path": "data/pml/moves/229.yml",
    "fields": {
      "Power": 50
    }
  },
  {
    "path": "data/pml/moves/237.yml",
    "fields": {
      "Power": 60
    }
  },
  {
    "path": "data/pml/moves/248.yml",
    "fields": {
      "Power": 120
    }
  },
  {
    "path": "data/pml/moves/257.yml",
    "fields": {
      "Power": 95
    }
  },
  {
    "path": "data/pml/moves/261.yml",
    "fields": {
      "Accuracy": 85
    }
  },
  {
    "path": "data/pml/moves/265.yml",
    "fields": {
      "Power": 70
    }
  },
  {
    "path": "data/pml/moves/282.yml",
    "fields": {
      "Power": 65
    }
  },
  {
    "path": "data/pml/moves/295.yml",
    "fields": {
      "Power": 95
    }
  },
  {
    "path": "data/pml/moves/296.yml",
    "fields": {
      "Power": 95
    }
  },
  {
    "path": "data/pml/moves/303.yml",
    "fields": {
      "Base PP": 5
    }
  },
  {
    "path": "data/pml/moves/309.yml",
    "fields": {
      "Power": 90,
      "Accuracy": 90
    }
  },
  {
    "path": "data/pml/moves/314.yml",
    "fields": {
      "Power": 60
    }
  },
  {
    "path": "data/pml/moves/315.yml",
    "fields": {
      "Power": 130
    }
  },
  {
    "path": "data/pml/moves/317.yml",
    "fields": {
      "Power": 60,
      "Accuracy": 95,
      "Base PP": 15
    }
  },
  {
    "path": "data/pml/moves/326.yml",
    "fields": {
      "Base PP": 20
    }
  },
  {
    "path": "data/pml/moves/330.yml",
    "fields": {
      "Power": 90
    }
  },
  {
    "path": "data/pml/moves/343.yml",
    "fields": {
      "Base PP": 25
    }
  },
  {
    "path": "data/pml/moves/355.yml",
    "fields": {
      "Base PP": 5
    }
  },
  {
    "path": "data/pml/moves/358.yml",
    "fields": {
      "Power": 70
    }
  },
  {
    "path": "data/pml/moves/366.yml",
    "fields": {
      "Base PP": 15
    }
  },
  {
    "path": "data/pml/moves/372.yml",
    "fields": {
      "Power": 60
    }
  },
  {
    "path": "data/pml/moves/375.yml",
    "fields": {
      "Accuracy": 100
    }
  },
  {
    "path": "data/pml/moves/389.yml",
    "fields": {
      "Power": 70
    }
  },
  {
    "path": "data/pml/moves/396.yml",
    "fields": {
      "Power": 80
    }
  },
  {
    "path": "data/pml/moves/403.yml",
    "fields": {
      "Base PP": 15
    }
  },
  {
    "path": "data/pml/moves/406.yml",
    "fields": {
      "Power": 85
    }
  },
  {
    "path": "data/pml/moves/408.yml",
    "fields": {
      "Power": 80
    }
  },
  {
    "path": "data/pml/moves/412.yml",
    "fields": {
      "Power": 90
    }
  },
  {
    "path": "data/pml/moves/434.yml",
    "fields": {
      "Power": 130
    }
  },
  {
    "path": "data/pml/moves/437.yml",
    "fields": {
      "Power": 130
    }
  },
  {
    "path": "data/pml/moves/441.yml",
    "fields": {
      "Accuracy": 80
    }
  },
  {
    "path": "data/pml/moves/448.yml",
    "fields": {
      "Power": 65
    }
  },
  {
    "path": "data/pml/moves/463.yml",
    "fields": {
      "Power": 100
    }
  },
  {
    "path": "data/pml/moves/464.yml",
    "fields": {
      "Accuracy": 50
    }
  },
  {
    "path": "data/pml/moves/480.yml",
    "fields": {
      "Power": 60
    }
  },
  {
    "path": "data/pml/moves/485.yml",
    "fields": {
      "Power": 120,
      "Base PP": 10
    }
  },
  {
    "path": "data/pml/moves/490.yml",
    "fields": {
      "Power": 65
    }
  },
  {
    "path": "data/pml/moves/506.yml",
    "fields": {
      "Power": 65
    }
  },
  {
    "path": "data/pml/moves/510.yml",
    "fields": {
      "Power": 60
    }
  },
  {
    "path": "data/pml/moves/518.yml",
    "fields": {
      "Power": 80
    }
  },
  {
    "path": "data/pml/moves/519.yml",
    "fields": {
      "Power": 80
    }
  },
  {
    "path": "data/pml/moves/520.yml",
    "fields": {
      "Power": 80
    }
  },
  {
    "path": "data/pml/moves/522.yml",
    "fields": {
      "Power": 50
    }
  },
  {
    "path": "data/pml/moves/524.yml",
    "fields": {
      "Power": 60
    }
  },
  {
    "path": "data/pml/moves/533.yml",
    "fields": {
      "Base PP": 15
    }
  },
  {
    "path": "data/pml/moves/542.yml",
    "fields": {
      "Power": 110
    }
  },
  {
    "path": "data/pml/moves/546.yml",
    "fields": {
      "Power": 120
    }
  }
]

def check(root):
    errors = []
    checked = 0
    for row in EXPECTED:
        path = root / row["path"]
        if not path.is_file():
            errors.append(f"Missing: {row['path']}")
            continue
        content = path.read_text(encoding="utf-8")
        for field, expected in row["fields"].items():
            values = re.findall(r"^\s*- " + re.escape(field) + r": ([0-9]+)\s*$", content, re.M)
            if len(values) != 1 or int(values[0]) != expected:
                errors.append(f"{row['path']} {field}: expected {expected}, found {values}")
            checked += 1
    return {"files": len(EXPECTED), "fields": checked, "errors": errors,
            "native_build_verified": False, "roster_engine_verified": False}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    result = check(args.root)
    print(json.dumps(result, indent=2))
    return bool(result["errors"])

if __name__ == "__main__":
    raise SystemExit(main())
