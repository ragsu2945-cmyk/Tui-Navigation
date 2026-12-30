# Tui-Navigation

A simple Python program for TUI navigation.

## Usage

Usage is pretty simple. These are the arguments you pass to `TuiNavigation.Tuiprogram()`:

| Argument | Description |
|---|---|
| `["example1", "example2", "example3"]` | Names for your "apps". |
| `[example1_func, example2_func, example3_func]` | Functions that TUI Navigation will run when selected. |
| `"bold green"` | Arrow decoration. |
| `"bold white"` | Unselected text decoration. |
| `"bold blue"` | Selected text decoration. |

### Example

```python
TuiNavigation.Tuiprogram(
    ["example1", "example2", "example3"],
    [example1_func, example2_func, example3_func],
    "bold green",
    "bold white",
    "bold blue"
)
```

## Running the navigation

To run it, use:

```python
Example.navigation()
```

## Exiting

To exit, make a function that returns `True`:

```python
def exit():
    return True
```
