import unittest
from local_assistant.pdf import Page
from local_assistant.text import split_pages
from local_assistant.retrieval import retrieve
from local_assistant.assistant import answer, NOT_FOUND
from local_assistant.config import CONFIGS


class PipelineTests(unittest.TestCase):
    def test_chunks_keep_physical_page_and_overlap(self):
        chunks = split_pages([Page(9, "alpha " * 30)], size=40, overlap=10)
        self.assertGreater(len(chunks), 1)
        self.assertTrue(all(c.page == 9 for c in chunks))
        self.assertTrue(set(chunks[0].text.split()) & set(chunks[1].text.split()))

    def test_retrieval_ranks_matching_passage(self):
        chunks = split_pages([Page(2, "The MAP function establishes context and frames risks."),
                              Page(7, "Unrelated section about privacy." )], size=100, overlap=0)
        hits = retrieve("What does MAP establish?", chunks, top_k=2)
        self.assertEqual(hits[0][1].page, 2)

    def test_unanswerable_low_retrieval_abstains_without_model(self):
        chunks = split_pages([Page(3, "MAP establishes context and frames risks." )], size=100, overlap=0)
        result = answer("What is the university's cafeteria menu?", chunks, CONFIGS["A"],
                        generator=lambda *args, **kwargs: self.fail("model should not be called"))
        self.assertEqual(result["answer"], NOT_FOUND)
        self.assertEqual(result["sources"], [])


if __name__ == "__main__":
    unittest.main()
