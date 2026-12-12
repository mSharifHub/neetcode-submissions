class PrefixTree:

    def __init__(self):
        self.root = TrieNode()
        self.has_words = False

        

    def insert(self, word: str) -> None:
        self.has_words = True
        node = self.root

        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]

        node.is_word = True


    def _find(self,text:str):
        node = self.root


        for char in text:
            if char not in node.children:
                return None

            node = node.children[char]

        return node



    def search(self, word: str) -> bool:
        node = self._find(word)
        if node is not None and node.is_word:
            return True
        return False
        

    def startsWith(self, prefix: str) -> bool:
        return self.has_words and self._find(prefix) is not None
        


class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_word = False

