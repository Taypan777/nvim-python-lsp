# nvim-python-lsp

A Python Language Server Protocol (LSP) implementation for Neovim.

## Features

- **Basic completions**: Provides Python keyword and built-in function completions
- **Hover information**: Shows documentation and information on hover
- **Incremental text sync**: Efficient document synchronization
- **Extensible architecture**: Easy to add new LSP features

## Installation

### From source

```bash
git clone https://github.com/user/nvim-python-lsp.git
cd nvim-python-lsp
pip install -e .
```

### Development installation

```bash
pip install -e ".[dev]"
```

## Usage

### With Neovim

Add to your Neovim configuration:

```lua
require'lspconfig'.nvim_python_lsp.setup{
  cmd = {"nvim-python-lsp"},
  filetypes = {"python"},
  root_dir = require'lspconfig'.util.root_pattern(".git", "setup.py", "setup.cfg", "pyproject.toml"),
}
```

### Standalone

You can run the server directly:

```bash
nvim-python-lsp
```

## Development

### Running tests

```bash
pytest
```

### Code formatting

```bash
black src/
```

### Type checking

```bash
mypy src/
```

### Linting

```bash
flake8 src/
```

## Configuration

The server can be configured through LSP initialization options. Currently, it supports basic configuration with plans for more advanced features.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

MIT License - see LICENSE file for details.

## Roadmap

- [ ] Advanced Python completions with Jedi
- [ ] Go to definition
- [ ] Find references
- [ ] Rename symbols
- [ ] Format code with black
- [ ] Linting integration
- [ ] Type checking integration
- [ ] Workspace symbols
- [ ] Code actions
