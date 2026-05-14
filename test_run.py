# test_run.py
from src.pipeline import Pipeline
from pathlib import Path

# Ensure test data exists
Path("data").mkdir(exist_ok=True)
Path("data/sample.txt").write_text("Hello world!\nTest pipeline.", encoding="utf-8")
Path("data/config.json").write_text('{"model": "gpt-4", "temp": 0.7}', encoding="utf-8")

# Run pipeline
pipeline = Pipeline(input_dir=Path("data"))
results = pipeline.run()

# Print results
print("\n📦 Pipeline Results:")
for r in results:
    print(f"  • {r['source_file']}: {r.get('type')} | words: {r.get('word_count')} | keys: {r.get('top_level_keys')}")