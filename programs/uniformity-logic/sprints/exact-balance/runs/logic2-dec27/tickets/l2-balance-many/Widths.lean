import Mathlib.Data.Nat.Basic

/-! Upper width u = 2y - r, r = x - h. The two-isolate charge makes
some widths of two or three exceptional. -/
namespace BalanceMany

def clear (R : ℕ → ℕ → Prop) (u : ℕ) :=
  ∀ j a : ℕ, j < u → a ≤ 2 →
    (if a = 2 then 1 else 0) + (if j+2 = u then 1 else 0) ≤ j → ¬ R j a

variable {y l U : ℕ} {R : ℕ → ℕ → Prop}

/-- Decreasing a clear width can introduce a hit only when starting at two
or three. The latter always implies that one is clear. -/
theorem shrink {u : ℕ} (noHit : clear R U) (le : u ≤ U)
    (step : 4 ≤ U ∨ (u = 1 ∧ U = 3)) : clear R u := by
  intro j a ju ha cost
  apply noHit j a (by omega) ha
  split_ifs at cost ⊢ <;> omega

/-- Either choose r between zero and l, or use h=x+1, t=v-1 at y=1.
This last choice keeps u=3 when u=2 would admit a hit. -/
theorem select (pos : 1 ≤ y) (budget : 2*y ≤ l+U) (noHit : clear R U) :
    (∃ r : ℕ, r ≤ l ∧ r ≤ 2*y ∧ clear R (2*y-r)) ∨ (y = 1 ∧ clear R 3) := by
  by_cases small : U ≤ 2*y
  · left
    refine ⟨2*y-U,by omega,by omega,?_⟩
    rwa [show 2*y-(2*y-U) = U by omega]
  · by_cases large : 4 ≤ U
    · exact Or.inl ⟨0,by omega,by omega,shrink noHit (by omega) (Or.inl large)⟩
    · exact Or.inr ⟨by omega,by rwa [show (3:ℕ) = U by omega]⟩

/-- Decomposition of the upper charge into distance from the top count
and the exact width where two vertices remain. -/
theorem cost {x p s j a u : ℕ} (hi : s+j = x+p) (width : u+p = x+1) :
    (2*p ≤ s ∧ s+(if a = 2 then 1 else 0)+(if s = 2*p+1 then 1 else 0) ≤ x+p) ↔
    (j < u ∧ (if a = 2 then 1 else 0)+(if j+2 = u then 1 else 0) ≤ j) := by
  split_ifs <;> omega

/-- At a positive lower count, the only exceptional isolate case has
h=0 and s=1. The unused votes already cover this exception. -/
theorem costLower {x h s j a : ℕ} (large : 3 ≤ x) (pos : 1 ≤ s)
    (hi : s+j+h = x) :
    (h+s+(if a = 2 then 1 else 0)+(if 2*h+s+1 = 2 then 1 else 0) ≤ x) ↔
    (if a = 2 then 1 else 0) ≤ j := by
  split_ifs <;> omega

#print axioms shrink
#print axioms select
#print axioms cost
#print axioms costLower
end BalanceMany
