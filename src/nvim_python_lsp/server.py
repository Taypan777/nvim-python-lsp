"""LSP server implementation for nvim-python-lsp."""

import logging
from typing import Any

from pygls.lsp.server import LanguageServer
from pygls.protocol import LanguageServerProtocol
from lsprotocol.types import (
    InitializeParams,
    InitializeResult,
    ServerCapabilities,
    TextDocumentSyncKind,
    DidOpenTextDocumentParams,
    DidChangeTextDocumentParams,


)
#
# Logging 
#

"""
Logging configuration for the nvim-python-lsp server.
Configures INFO level logging with the module name as logger name.
"""

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

#
# Language Server
#

class NvimPythonLsp(LanguageServer):
    """Custom Language Server for Python in Neovim."""

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)



server = NvimPythonLsp(
    name="nvim-python-lsp",
    version="0.1.0" ,
    protocol_cls=LanguageServerProtocol,
)

#
#LSP Handlers
#
@server.feature("initialize")
def on_initialize(
    server: NvimPythonLsp,
    params: InitializeParams
) -> InitializeResult:
    
    logger.info("Server initialized")
    
    capabilities = ServerCapabilities(
            text_document_sync=TextDocumentSyncKind.INCREMENTAL,
            
    )
        
    return InitializeResult(capabilities=capabilities)


@server.feature("textDocument/didOpen")
def on_did_open(
    server: NvimPythonLsp,
    params: DidOpenTextDocumentParams,
) -> None:
    uri = params.text_document.uri
    text = params.text_document.text

    logger.info(f"Document opened: {uri}")
    logger.debug(f"Text length: {len(text)}")
    # TODO: Implement document handling logic here


@server.feature("textDocument/didChange")
def _did_change(
    _server: NvimPythonLsp, params: DidChangeTextDocumentParams
) -> None:
    uri = params.text_document.uri
    logger.info(f"Document changed: {uri}")

#
# Entry point 
# TODO:
#



def main() -> None:
    """Main entry point for the LSP server."""
    logger.info("Starting nvim-python-lsp server")
    server.start_io()


if __name__ == "__main__":
    main()
