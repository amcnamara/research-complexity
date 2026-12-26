import Std

namespace Unmasked.Boundary

/-- s pays for every change of the Boolean answer on comparable inputs. -/
theorem ordered (s t h g : Nat) (h0 : h ≤ 1) (g0 : g ≤ 1)
    (start : h ≤ s) (order : h ≤ g) (weak : s ≤ t)
    (rise : h < g → s < t) :
    s - h ≤ t - g := by omega

theorem odd (s h i j : Nat) (h0 : h ≤ 1) (has : h ≤ s) :
    (2 * (s - h + j) + h ≥ 2*i+1) ↔ (i+1 ≤ s+j) := by omega

theorem necessity (r v h g : Nat) (ordered : r ≤ v) (edge : h < g) :
    r + h < v + g := by omega

/-- On a later interval a cheap lower guard pays for the loss of one
unit of the score, so the clipped computation may return anything. -/
theorem even (s h i j : Nat) (h0 : h ≤ 1) (has : h ≤ s)
    (clip : Nat → Prop)
    (before : ∀ l, j < l → ¬clip l)
    (here : clip j ↔ i ≤ s - h + j) :
    (∃ l, i ≤ s + l ∧ clip l) ↔ i ≤ s - h + j := by
  constructor
  · rintro ⟨l, guard, hit⟩
    by_cases a : j < l
    · exact False.elim (before l a hit)
    by_cases b : l = j
    · exact here.mp (b ▸ hit)
    omega
  · intro ok
    exact ⟨j, by omega, here.mpr ok⟩

/-- Strict separation on a one-bit boundary follows from the
tests only at its two ends, regardless of other errors. -/
theorem inside (base lower upper : Nat) (miss : lower = 0) (hit : upper = 1) :
    base + lower < base + upper := by omega

theorem across (i j lower upper : Nat) (gap : i < j) (bit : lower ≤ 1) :
    2*i + lower < 2*j + upper := by omega

#print axioms ordered
#print axioms odd
#print axioms necessity
#print axioms even
#print axioms inside
#print axioms across
end Unmasked.Boundary
