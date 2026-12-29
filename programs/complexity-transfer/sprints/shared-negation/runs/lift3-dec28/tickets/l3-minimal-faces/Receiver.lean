import Mathlib.Data.Nat.Basic
import Mathlib.Order.Monotone.Basic

namespace Receiver

/-- At a genuine segment boundary the complete history is enough
to complement the strict word test, even if the score is flat elsewhere. -/
theorem upper (code hist : ℕ → ℕ) (cm : Monotone code) (hm : Monotone hist)
    (occ : ∀ i j, hist i = hist j → code i = code j)
    {p last : ℕ} (jump : code last < code (last+1)) :
    hist p ≤ hist last ↔ p ≤ last := by
  constructor
  · intro h
    by_contra hz
    have big : last + 1 ≤ p := by omega
    have eq := occ p last (le_antisymm h (hm (by omega)))
    have ge := cm big
    omega
  exact fun le => hm le

/-- The chosen segment decodes all ranks, including off-promise values. -/
theorem bucket (code : ℕ → ℕ) {R total low high p : ℕ}
    (width0 : total = code p + R)
    (flat : ∀ x, low ≤ x → x ≤ high → code x = code low)
    (lower : low ≤ p) (higher : p ≤ high) :
    total - code low = R := by
  rw [width0, flat p lower higher]
  omega

/-- Only the pivot may be of both signs. -/
theorem pivot {word cut : ℕ} (answer : Prop)
    (left : word < cut → ¬ answer) (right : cut < word → answer) :
    (word > cut ∨ (word = cut ∧ answer)) ↔ answer := by
  constructor
  · rintro (h | h)
    · exact right h
    · exact h.2
  · intro yes
    by_cases eq : word = cut
    · exact Or.inr ⟨eq, yes⟩
    have hn : ¬word < cut := fun h => left h yes
    exact Or.inl (by omega)

/-- If both summands reach their requested lower cuts on a true
total flag, their exact individual flags have been recovered. -/
theorem sumFlags {x y i j : ℕ} (flag : x+y = i+j) (a : i ≤ x) (b : j ≤ y) :
    x = i ∧ y = j := by omega

theorem clip {n v b c : ℕ} (rank : n+c = v)
    (rho : ℕ) (scale : rho = (n + b + 1) - v) :
    (0 < rho ↔ c ≤ b) ∧ (0 < rho → n + b + 1 = v + rho) := by omega

/-- Moving a single defect to another vertex cancels the old one
and changes no other vertex. -/
theorem move {V : Type*} [DecidableEq V] (old new i : V) :
    xor (decide (i = old)) (xor (decide (i = old)) (decide (i = new))) =
      decide (i = new) := by
  by_cases h : i = old <;> simp [h]

#print axioms upper
#print axioms bucket
#print axioms pivot
#print axioms sumFlags
#print axioms clip
#print axioms move
end Receiver
