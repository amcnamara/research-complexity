import Std

namespace JointMerge

-- The live flag certifies the sum across all streams.
theorem exact_digit {rank others total : Nat} (h : total = rank + others) (p : Nat) :
    (p ≤ rank ∧ total - p ≤ others) ↔ p = rank := by
  omega

-- Each interlaced list of unary cuts has population 2 r + f.
def encoded (r : Nat) (b : Bool) : Nat := 2 * r + (if b then 1 else 0)

theorem combined_and (r s : Nat) (b d : Bool) :
    (2 * (r + s) + 2 ≤ encoded r b + encoded s d) ↔ (b && d) = true := by
  cases b <;> cases d <;> simp [encoded] <;> omega

theorem combined_or (r s : Nat) (b d : Bool) :
    (2 * (r + s) + 1 ≤ encoded r b + encoded s d) ↔ (b || d) = true := by
  cases b <;> cases d <;> simp [encoded] <;> omega

theorem joined_positive (p n far : Bool)
    (nTrue : n = true) (cert : p = true ∨ far = true) :
    (p || (n && far)) = true := by
  rcases cert with hp | hf
  · simp [hp]
  · simp [nTrue, hf]

theorem joined_negative (p n far : Bool)
    (pFalse : p = false) (cert : n = false ∨ far = false) :
    (p || (n && far)) = false := by
  rcases cert with hn | hf
  · simp [pFalse, hn]
  · simp [pFalse, hf]

#print axioms exact_digit
#print axioms combined_and
#print axioms combined_or
#print axioms joined_positive
#print axioms joined_negative

end JointMerge
