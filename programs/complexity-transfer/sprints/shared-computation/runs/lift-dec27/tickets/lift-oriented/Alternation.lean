import Std

/-! Length of the alternating subsequence after two changes of reference. -/
namespace Alternation

def jump (x y : Bool) : Nat := if x = y then 0 else 1

def after (x : Bool) : List Bool → Nat
  | [] => 0
  | y :: ys => jump x y + after y ys

def runs : List Bool → Nat
  | [] => 0
  | x :: xs => 1 + after x xs

/-- One child pair per input bit, opposite colors within the pair.
    The second coloring switches both colors in every other pair. -/
def expand (b step : Bool) : List Bool → List Bool
  | [] => []
  | x :: xs => (x ^^ b) :: (!(x ^^ b)) :: expand (b ^^ step) step xs

theorem oneBoundary : ∀ x y b : Bool,
    jump (!x) y + jump (!(x ^^ b)) (y ^^ (!b)) = 1 := by decide

theorem pair : ∀ x : Bool, jump x (!x) = 1 := by decide

theorem tail (xs : List Bool) (x b : Bool) :
    after (!x) (expand false false xs) +
    after (!(x ^^ b)) (expand (!b) true xs) = 3 * xs.length := by
  induction xs generalizing x b with
  | nil => rfl
  | cons y ys ih =>
    have h := ih y (!b)
    have h' := oneBoundary x y b
    simp only [expand, Bool.xor_false, Bool.xor_true, after, pair, List.length_cons]
    omega

theorem growth (x : Bool) (xs : List Bool) :
    3 * (xs.length+1) + 1 ≤ 2 * max (runs (expand false false (x::xs)))
      (runs (expand false true (x::xs))) := by
  have h := tail xs x false
  simp only [expand, Bool.xor_false, Bool.xor_true, runs, after, pair] at *
  omega

/-- Each starting position reaches either designated residue in three rows. -/
theorem shift (i r : Nat) (hr : r < 4) :
    ∃ j : Nat, i ≤ j ∧ j ≤ i+3 ∧ j % 4 = r := by
  by_cases h : i % 4 ≤ r
  · exact ⟨i - (i % 4) + r, by omega⟩
  · exact ⟨i - (i % 4) + r + 4, by omega⟩

#print axioms oneBoundary
#print axioms pair
#print axioms tail
#print axioms growth
#print axioms shift
end Alternation
