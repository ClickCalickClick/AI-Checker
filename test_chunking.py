#!/usr/bin/env python3
# Test the chunking logic
import re

class TestTextChunker:
    CHUNK_SIZE = 8000
    MIN_CHUNK_SIZE = 2000

    @staticmethod
    def chunk_text(text):
        if len(text) <= TestTextChunker.CHUNK_SIZE:
            return [text]

        chunks = []
        remaining_text = text
        chunk_index = 0

        while len(remaining_text) > 0:
            if len(remaining_text) <= TestTextChunker.CHUNK_SIZE:
                chunks.append(remaining_text)
                break

            # Find the best split point near the chunk size limit
            split_point = TestTextChunker.find_optimal_split_point(remaining_text, TestTextChunker.CHUNK_SIZE)

            # Ensure minimum chunk size
            if split_point < TestTextChunker.MIN_CHUNK_SIZE and chunk_index > 0:
                split_point = TestTextChunker.find_optimal_split_point(remaining_text, TestTextChunker.MIN_CHUNK_SIZE)

            chunk = remaining_text[:split_point]
            chunks.append(chunk)
            remaining_text = remaining_text[split_point:]
            chunk_index += 1

        return chunks

    @staticmethod
    def find_optimal_split_point(text, target_length):
        # Look for sentence boundaries within a reasonable range
        search_range = min(target_length + 500, len(text))
        search_text = text[:search_range]

        # Find all sentence endings
        sentence_endings = []
        regex = r'[.!?]\s+'
        for match in re.finditer(regex, search_text):
            sentence_endings.append(match.end())

        # If no sentence endings found, look for paragraph breaks
        if not sentence_endings:
            para_breaks = []
            para_regex = r'\n\s*\n'
            for match in re.finditer(para_regex, search_text):
                para_breaks.append(match.start())

            if para_breaks:
                # Find the paragraph break closest to target length
                closest_break = min(para_breaks, key=lambda x: abs(x - target_length))
                return max(closest_break, TestTextChunker.MIN_CHUNK_SIZE)

        # Find sentence ending closest to target length (but not exceeding it)
        best_split = target_length
        for ending in sentence_endings:
            if ending <= target_length and target_length - ending < abs(best_split - target_length):
                best_split = ending

        # If no suitable sentence ending found, look for word boundaries
        if best_split == target_length:
            word_boundary = search_text.rfind(' ', 0, target_length)
            if word_boundary > target_length * 0.8:  # Accept if within 80% of target
                best_split = word_boundary

        return max(best_split, TestTextChunker.MIN_CHUNK_SIZE)

# Test with a long text
long_text = '''This is the first sentence. It contains some information about artificial intelligence and its applications in modern society. The development of AI has been remarkable in recent years.

This is another paragraph. It discusses various aspects of machine learning and deep learning technologies. These technologies have transformed many industries including healthcare, finance, and transportation.

Here we have a third paragraph that continues the discussion. The impact of AI on employment and the workforce is a topic of significant debate among experts and policymakers alike. Some predict massive job displacement while others see new opportunities emerging.

Finally, this is the concluding paragraph. It summarizes the key points made throughout this text and emphasizes the importance of responsible AI development and deployment in our society. The future of AI looks promising but requires careful consideration of ethical implications.''' * 50  # Repeat to make it long

print(f'Original text length: {len(long_text)} characters')
chunks = TestTextChunker.chunk_text(long_text)
print(f'Number of chunks: {len(chunks)}')
print(f'Chunk sizes: {[len(chunk) for chunk in chunks]}')
print(f'All chunks within limits: {all(len(chunk) <= TestTextChunker.CHUNK_SIZE for chunk in chunks)}')
print(f'First chunk ends with: ...{chunks[0][-50:]}')
print(f'Second chunk starts with: {chunks[1][:50]}...' if len(chunks) > 1 else 'Only one chunk')