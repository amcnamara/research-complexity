import Std

/-!
Integer weights with common denominator M. The excess over two thirds is
r/(3M). Multiplication of inequalities by nonnegative circuit sizes and
the passage to real probabilities are separate hand arguments.
-/
namespace Support

theorem heavyThree (M a b c r : Nat) (total : a + b + c = M)
    (ha : b ≤ a) (hb : c ≤ a) (gap : 0 < r) :
    M ≤ 3 * a ∧ M < 3 * a + r := by omega

-- Order need not be fixed. The distinguished single and pair are arbitrary.
theorem lightFour (M a b c d r : Nat) (total : a + b + c + d = M)
    (hb : 3 * b + r ≤ M) (hc : 3 * c + r ≤ M) (hd : 3 * d + r ≤ M)
    (gap : 0 < r) :
    r ≤ a ∧ M < 3 * (a + b) + r := by omega

-- Four equal choices, at most one error. The successful fresh block
-- obeys the small-increment condition in Three.slice with M = 4.
theorem fourCut (L U Y : Nat) (f : Bool) (bot : L ≤ U)
    (small : f = false → 3 * U ≤ 3 * L + 4)
    (yes : f = true → 3 ≤ Y) (no : f = false → Y ≤ 1) :
    decide (L + 3 ≤ U + Y) = f := by
  cases f <;> simp at * <;> omega

-- The width-one version of Three.oddCut above three quarters.
theorem single (M v w : Nat) (f : Bool) (cap : v ≤ M)
    (yes : f = true → 3 * M < 4 * w)
    (no : f = false → 4 * w < M) :
    decide (5 * M < 4 * (v + w) ∨
      (3 * M < 4 * (v + w) ∧ 2 * v < M)) = f := by
  cases f <;> simp at * <;> omega

-- Failure of the odd-cut rule if the weak inequalities are allowed.
example : ¬(2 * 3 < 3 * (0 + 2)) := by decide
example : 4 * 3 ≤ 3 * (3 + 1) := by decide

#print axioms heavyThree
#print axioms lightFour
#print axioms fourCut
#print axioms single

end Support
