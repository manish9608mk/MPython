# Concept answer key

1. int, float, bool, NoneType, str.
2. True: a nonempty string is truthy; it is not parsed as a boolean.
3. -3, 2, 512, -4 respectively. Floor division rounds downward; exponentiation associates right to left.
4. Binary floating point represents many decimal fractions approximately. Use math.isclose or Decimal from strings when exact decimal arithmetic is needed.
5. "yh", "nohtyp".
6. input returns str; convert to int or float before numeric addition.
7. [1,2,3]; a and b refer to the same list.
8. [[1,3],[2]]; a shallow copy shares the inner lists.
9. All three rows reference the same inner list. Use a comprehension to create distinct rows.
10. The comma creates the single-element tuple.
11. No: a list is unhashable, so a tuple containing it is unhashable.
12. list.sort mutates in place and returns None. sorted returns a new list.
13. {1,2,3}, {2}, {1,3}.
14. No. pop removes an arbitrary element, not a uniformly random one.
15. The keys view reflects the change.
16. The two keys share the same list. Use a comprehension for separate mutable values.
17. 9: or returns the first truthy operand, or the last operand.
18. No, the second operand is skipped.
19. The loop else is skipped.
20. [5,3,1].
21. Two pairs; use zip(..., strict=True) to reject unequal lengths.
22. True and False respectively.
23. map is an iterator; its items have already been consumed.
24. List search is O(n); set membership is average O(1), worst O(n), assuming ordinary hashes/comparisons.
25. O(1), O(log n), O(n) respectively. bisect finds the position logarithmically but insertion shifts items.
