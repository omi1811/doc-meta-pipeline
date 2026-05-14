from dataclasses import dataclass
from importlib.resources import files
from pathlib import Path
from typing import Dict, Any, Optional, List
import json
import logging

#logging setup
logging.basicConfig(level=logging.INFO, format='%(asctime)s | %(levelname)s | %(message)s')

@dataclass
class Document:
    path: Path
    content: str
    metadata:Dict[str, Any]

@dataclass
class MetaDataExtractor:
    def extract(self, doc: Document) -> Dict[str, Any]:
        raise NotImplementedError("Must implement extract()")
        
class TextExtractor(MetaDataExtractor):
    def extract(self, doc: Document) -> Dict[str, Any]:
        logging.info(f"Extracting text from {doc.path.name}")

        word_count = len(doc.content.split())
        line_count = len(doc.content.splitlines())
        file_size_bytes = doc.path.stat().st_size
        file_size_kb = round(file_size_bytes / 1024, 2)

        return {
            "type": "text",
            "word_count": word_count,
            "line_count": line_count,
            "file_size_bytes": file_size_bytes,
            "file_size_kb": file_size_kb
        }
    
class JsonMetaDataExtractor(MetaDataExtractor):
    def extract(self, doc: Document) -> Dict[str, Any]:
        logging.info(f"Extracting JSON metadata from {doc.path.name}")
        try:
            data = json.loads(doc.content)
            top_level_keys = list(data.keys())

            return {
                "type": "json",
                "top_level_keys": top_level_keys,
                "is_valid_json": True
            }
        except json.JSONDecodeError as e:
            logging.error(f"Failed to decode JSON from {doc.path.name}: {e}")
            return {
                "type": "json",
                "is_valid_json": False
            }

class PDFMetaDataExtractor(MetaDataExtractor):
    def extract(self, doc: Document) -> Dict[str, Any]:
        logging.info(f"Extracting PDF metadata from {doc.path.name}")
        # Placeholder for actual PDF metadata extraction logic
        return {
            "type": "pdf",
            "word_count": 0,  # Placeholder
            "page_count": 0   # Placeholder
        }
    
#Factory Function
def get_extractor(file_path: Path):
    """Factory: returns the right extractor for a file extension."""
    if file_path.suffix.lower() == ".txt":
        return TextExtractor()
    elif file_path.suffix.lower() == ".json":
        return JsonMetaDataExtractor()
    elif file_path.suffix.lower() == ".pdf":
        return PDFMetaDataExtractor()
    else:
        
        raise ValueError(f"Unsupported file type: {file_path.suffix}")
    
class Pipeline:
    def __init__(self, input_dir: Path):
        self.input_dir = input_dir
        self.results: List[Dict[str, Any]] = []
        logging.info("Initializing pipeline with input directory: %s", self.input_dir)
    
    def _scan_files(self) -> List[Path]:
        files = []
        for ext in ['*.txt', '*.json', '*.pdf']:
            files.extend(self.input_dir.glob(ext))
        logging.info(f"Found {len(files)} files to process.")
        return files

    def _process_file(self, file_path: Path) -> Dict[str, Any]:
        """Read file, select extractor, run extraction."""
        # Read content
        content = file_path.read_text(encoding="utf-8")
        doc = Document(path=file_path, content=content, metadata={})
        
        # Factory: get the right extractor
        extractor = get_extractor(file_path)
        
        # Run extraction
        meta = extractor.extract(doc)
        meta["source_file"] = str(file_path)  # Add source for traceability
        return meta
    
    def run(self) -> List[Dict[str, Any]]:
        "Final pipeline run method: scan, process, collect results."
        files = self._scan_files()
        logging.info("Starting file processing...")
        
        for files in files:
            try:
                result = self._process_file(files)
                self.results.append(result)
                logging.info(f"Processed {files.name} successfully.")
            except Exception as e:
                logging.error(f"Error processing {files.name}: {e}")

        logging.info("Pipeline run complete.")
        return self.results