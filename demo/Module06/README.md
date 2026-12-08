# Module07 demo: introduction to Python

Exercises for basic Python: variables and control flow, lists, dictionaries,
sets, functions and classes. Each file is one topic -- we will fill them in
during class.

## Setup

These exercises only use the Python standard library, so no packages need to
be installed. To practice the workflow from the lecture anyway:

```bash
uv venv                      # create the environment (.venv/)
source .venv/bin/activate    # turn it on (Windows: .venv\Scripts\activate)
python 0_basics.py           # run a script
```

## Files

- `0_basics.py`: variables, types, f-strings, if/elif/else, for loops
- `1_list.py`: indexing, slicing, modifying, list comprehensions
- `2_dictionary.py`: key-value lookup, looping, dict comprehensions
- `3_set.py`: unique values, membership, set algebra
- `4_function.py`: def, default arguments, multiple return values
- `5_class.py`: attributes, methods, putting it all together
- `6_data_science.ipynb`: the full pass -- numpy, pandas and matplotlib on
  `iris.csv`, redoing the Module 05 regression (load, explore, visualize,
  model, evaluate)

## Jupyter notebook (last lecture)

The data science demo is a Jupyter notebook. It needs the three packages from
the lecture plus Jupyter itself:

```bash
uv pip install numpy pandas matplotlib statsmodels jupyterlab
jupyter lab
```

then open `6_data_science.ipynb` in the browser tab that appears. Run a cell
with `Shift+Enter`.
