import Std

namespace EndTrial

/-- Deterministic first-bit guard. Blocks which cannot be read reject. -/
def untilHeader (D : Nat → Prop) (i n : Nat) : Prop :=
  D (i+n) ∧ ∀ j, j < n → ¬D (i+j)

theorem bound {D : Nat → Prop} {i n r : Nat}
    (scan : untilHeader D i n) (le : i ≤ r) (last : D r) : i+n ≤ r := by
  apply Nat.le_of_not_gt
  intro tooLate
  apply scan.2 (r-i) (by omega)
  rwa [Nat.add_sub_of_le le]

/-- P searches from p, T from zero, L stays at r. -/
theorem capture {D : Nat → Prop} {p r k s : Nat}
    (start : p ≤ r) (stop : D r) (seek : untilHeader D p k)
    (trailer : untilHeader D 0 s) :
    s ≤ p+k ∧ p+k ≤ r ∧
    (s = r → p+k = r ∧ p+k+s = 2*r) ∧
    (∀ t ≤ s, max r (p+k+t) - t ≤ r) := by
  have a := bound seek start stop
  have b := bound trailer (Nat.zero_le _) seek.1
  refine ⟨by omega, a, fun _ => by omega, fun t _ => ?_⟩
  omega

/-- A positive displacement cannot consume a second D. -/
theorem second {D : Nat → Prop} {h r n : Nat}
    (lt : h < r) (stop : D r)
    (only : ∀ j, 0 < j → j < n → ¬D (h+j)) : h+n ≤ r := by
  apply Nat.le_of_not_gt
  intro tooLate
  apply only (r-h) (by omega) (by omega)
  rwa [Nat.add_sub_of_le (Nat.le_of_lt lt)]

/-- T pauses after u common steps, P takes v additional steps.
    Even the case s=h is allowed. -/
theorem order {D : Nat → Prop} {r s h u v : Nat}
    (early : h < r) (stop : D r) (header : D h)
    (trailer : untilHeader D 0 s)
    (only : ∀ j, 0 < j → j < u+v → ¬D (h+j)) :
    s+u ≤ h+u+v ∧ h+u+v ≤ r+(s+u) ∧ h+u+v ≤ r := by
  have := bound trailer (Nat.zero_le _) header
  have := second early stop only
  omega

def atWord {α : Type} (x w : Nat → α) (j a : Nat) :=
  ∀ k, k < j → x (a+k) = w k

theorem avoid {α : Type} {x w : Nat → α} {s h u j r : Nat}
    (different : s < h) (inside : h+u ≤ r)
    (matchTrack : ∀ i, i < u → x (s+i) = x (h+i))
    (unique : ∀ a b, a+j ≤ r → b+j ≤ r →
      atWord x w j a → atWord x w j b → a = b)
    (i : Nat) (fits : i+j ≤ u) : ¬atWord x w j (s+i) := by
  intro marked
  have other : atWord x w j (h+i) := by
    intro k small
    rw [Nat.add_assoc, ← matchTrack (i+k) (by omega), ← Nat.add_assoc]
    exact marked k small
  have := unique _ _ (by omega) (by omega) marked other
  omega

#print axioms capture
#print axioms order
#print axioms avoid

end EndTrial
