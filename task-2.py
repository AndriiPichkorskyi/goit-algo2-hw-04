from trie import Trie, TrieNode

class Homework(Trie):
    def count_words_with_suffix(self, pattern) -> int:
        key = pattern
        if not isinstance(key, str) or not key:
            raise TypeError(f"Illegal argument for put: key = {key} must be a non-empty string")

        current = self.root
        count = 0
        length = len(key)

        def _check_if_word_with_suffix(node: TrieNode, letter, cursor):
            nonlocal count
            if letter == key[cursor]:
                if cursor + 1 == length and node.value is not None:
                    count += 1
                    return
                if cursor + 1 < length:
                    for next_char in node.children:
                        _check_if_word_with_suffix(node.children[next_char], next_char, cursor + 1)

        def _recurtion_loop(char: TrieNode):
            for next_char in char.children:
                _check_if_word_with_suffix(char.children[next_char], next_char, 0)
                _recurtion_loop(char.children[next_char])
    
        _recurtion_loop(current)
        return count

    def has_prefix(self, prefix) -> bool:
       key = prefix
       if not isinstance(key, str) or not key:
            raise TypeError(f"Illegal argument for put: key = {key} must be a non-empty string")

       current = self.root
       for char in key:
           if char not in current.children:
               return False
           current = current.children[char]
       return True


if __name__ == "__main__":
    trie = Homework()
    words = ["apple", "application", "banana", "cat"]
    for i, word in enumerate(words):
        trie.put(word, i)

    # Перевірка кількості слів, що закінчуються на заданий суфікс
    assert trie.count_words_with_suffix("e") == 1  # apple
    assert trie.count_words_with_suffix("ion") == 1  # application
    assert trie.count_words_with_suffix("a") == 1  # banana
    assert trie.count_words_with_suffix("at") == 1  # cat

    # Перевірка наявності префікса
    assert trie.has_prefix("app") == True  # apple, application
    assert trie.has_prefix("bat") == False
    assert trie.has_prefix("ban") == True  # banana
    assert trie.has_prefix("ca") == True  # cat
