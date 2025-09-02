# MechUNRI Lab

**MechUNRI Lab** — Toolkit Interaktif Teknik Mesin Universitas Riau (UNRI)  
Revisi/ganti dari MechLab  
Dikembangkan oleh Mahasiswa Teknik Mesin Universitas Riau (UNRI)  
Pengembang: Abdillah Taqiyuddin — NIM: 2007113863

---

## Overview

MechUNRI Lab is an all-in-one interactive toolkit for Mechanical Engineering students and engineers, covering statics, vibrations, probabilistic analysis, fluid mechanics, heat transfer, materials, optimization, and more.

---

## Project Structure

- `main.py`: Main Streamlit app entry point.
- `modules/`: Streamlit UI modules for each feature (BeamLab, ShakeScope, ProbLab, etc.).
- `solvers/`: Backend solver functions for numerical computations.
- `assets/`: Static assets like logos and CSS.
- `tests/`: Unit tests for solvers.
- `docs/`: Documentation and developer guides.

---

## Installation

1. Create a virtual environment (recommended):

```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
streamlit run main.py
```

---

## Adding New Modules

1. Create a new Python file in `modules/` with a `render()` function.
2. Add corresponding solver functions in `solvers/`.
3. Import and add the module in `main.py` sidebar and main logic.
4. Include docstrings with branding and developer info.
5. Add unit tests in `tests/`.

---

## Testing

Run tests with:

```bash
pytest tests/
```

---

## Notes

- Unit system support (SI/Imperial) is integrated.
- Export reports to CSV and Word formats.
- Login gimmick in sidebar records user info in session state.
- All files include docstrings stating revision from MechLab.

---

## Contact

For questions or contributions, contact Abdillah Taqiyuddin (NIM: 2007113863).
