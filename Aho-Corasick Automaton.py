#Implementation of Aho-Corasick Automaton in Python
from collections import deque

class AhoCorasick:
    def __init__(self, keywords):
        self.trie = {}          # Root node (dictionary-based trie)
        self.output = {}        # Output dictionary: node -> list of words
        self.fail = {}          # Failure links
        self._build_trie(keywords)
        self._build_failure_links()

    def _build_trie(self, keywords):
        """ Step 1: Build Trie from all keywords """
        for word in keywords:
            node = self.trie
            for char in word:
                node = node.setdefault(char, {})
            node['$'] = word  # Mark end of word

    def _build_failure_links(self):
        """ Step 2: Build failure links using BFS """
        queue = deque()
        self.fail[id(self.trie)] = self.trie

        for key, node in self.trie.items():
            if key != '$':
                self.fail[id(node)] = self.trie
                queue.append(node)

        while queue:
            current = queue.popleft()
            for key, child in current.items():
                if key == '$':
                    continue
                queue.append(child)

                # Failure link for this child
                fallback = self.fail[id(current)]
                while fallback is not self.trie and key not in fallback:
                    fallback = self.fail[id(fallback)]
                self.fail[id(child)] = fallback[key] if key in fallback else self.trie

    def search(self, text):
        """ Step 3: Search all patterns in the given text """
        node = self.trie
        results = []

        for i, char in enumerate(text):
            while node is not self.trie and char not in node:
                node = self.fail[id(node)]

            node = node[char] if char in node else self.trie

            # Check matches
            temp = node
            while temp is not self.trie:
                if '$' in temp:
                    results.append((i - len(temp['$']) + 1, temp['$']))
                temp = self.fail[id(temp)]

        return results


# Example Usage
patterns = ["he", "she", "his", "hers"]
text = "ahishers"
automaton = AhoCorasick(patterns)
matches = automaton.search(text)

print("Text:", text)
print("Patterns:", patterns)
print("Matches found:")
for pos, word in matches:
    print(f"Found '{word}' at index {pos}")
