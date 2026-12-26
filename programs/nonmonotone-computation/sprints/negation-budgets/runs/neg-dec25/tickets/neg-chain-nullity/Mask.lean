import Std

/-! Scalar score on B = graphic nullity + address weight.
p is feasibility and h the feasibility-gated answer. -/
namespace Mask

def rank (b p h : Nat) := (b+p-1-h)/2
def score (b p h : Nat) := 2 * rank b p h + h

theorem bounded {b p h L : Nat} (small : b ≤ L) (bit : p ≤ 1)
    (top : b = L → p = 1 → h = 1) :
    rank b p h ≤ (L-1)/2 := by
  unfold rank
  omega

/-- The comparison wires may be arbitrary off the feasible level j. -/
theorem cut {b j p h : Nat} (pos : 1 ≤ j) (bit : p ≤ 1) (gate : h ≤ p)
    (bottom : b = 0 → h = 0) (one two yes no : Prop)
    (single : one ↔ j < b ∨ (j ≤ b ∧ p = 1))
    (pair : two ↔ j+1 < b ∨ (j ≤ b ∧ p = 1))
    (hit : b = j → p = 1 → (yes ↔ h = 1))
    (miss : b = j → p = 1 → (no ↔ h = 0)) :
    (if j%2 = 0 then j < b ∨ (one ∧ no) else two ∧ (j < b ∨ yes)) ↔
      j ≤ score b p h := by
  unfold score rank
  rw [single, pair]
  by_cases eq : b = j ∧ p = 1
  · rw [hit eq.1 eq.2, miss eq.1 eq.2]
    split <;> omega
  · split <;> by_cases y : yes <;> by_cases n : no <;> omega

/-- OR a positive bypass back into the answer, keeping the same rank. -/
theorem restore {j r h z : Nat} (bit : h ≤ 1) (bypass : z ≤ 1) :
    (j ≤ 2*r+h ∨ (j%2 = 1 ∧ z = 1 ∧ j-1 ≤ 2*r+h)) ↔
      j ≤ 2*r+max h z := by omega

end Mask

#print axioms Mask.bounded
#print axioms Mask.cut
#print axioms Mask.restore
