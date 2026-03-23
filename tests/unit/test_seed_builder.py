import pytest
import json
import os
import tempfile
from backend.mirothinker_seed.seed_builder import SeedBuilder


class TestSeedBuilder:
    def test_build_text_seed(self, sample_research_result):
        builder = SeedBuilder()
        text = builder.build_text_seed(sample_research_result)

        assert "# Research Report: Fed rate decision" in text
        assert "Federal Reserve" in text
        assert "Jerome Powell" in text
        assert "Inflation above 2%" in text
        assert "0.85" in text

    def test_build_seed_document(self, sample_research_result):
        with tempfile.TemporaryDirectory() as tmpdir:
            builder = SeedBuilder(output_dir=tmpdir)
            result = builder.build_seed_document(sample_research_result)

            assert "file_path" in result
            assert "metadata" in result
            assert os.path.exists(result["file_path"])

            with open(result["file_path"]) as f:
                doc = json.load(f)

            assert doc["metadata"]["source"] == "mirothinker"
            assert doc["metadata"]["confidence_score"] == 0.85
            assert len(doc["content"]["entities"]) == 1

    def test_text_seed_handles_empty_entities(self):
        from backend.mirothinker_seed.researcher import ResearchResult

        result = ResearchResult(
            topic="Test",
            raw_findings="Some findings",
            entities=[],
            relationships=[],
            key_facts=[],
        )
        builder = SeedBuilder()
        text = builder.build_text_seed(result)

        assert "# Research Report: Test" in text
        assert "Some findings" in text
        assert "Key Actors" not in text
