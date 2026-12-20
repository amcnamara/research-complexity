import Std

namespace ValueIntersections

/-- D is a common unit. P/D is the event density, B/D and G/D
are respectively true frequency and actual list mean times (r-1).
These are the asymmetric tolerances after scaling. -/
theorem asymmetricRepair (P B G D : Nat)
    (over : G ≤ B + P) (under : B + P ≤ G + D) :
    ∃ q : Nat, q ≤ D ∧ G + q = B + P := by
  exact ⟨B + P - G, by omega, by omega⟩

/-- Scale the positive and negative branch errors by 2048 r^3.
R = r², t = Kp. The clipping allowance uses r^(-5) ≤ 1/(2048 r³).
Uniform sampling contributes 256 units. -/
theorem margins (R t : Nat) (small : 1 ≤ t) (half : 2*t ≤ R) :
    t + 1 + 256 ≤ 2048*t ∧ R + 1 + 256 ≤ 2048*(R-t) := by
  omega

/-- Excess across all states used in the missed-event charge is bounded
by counting inclusions per label, after clearing denominators. -/
theorem weightedCharge (xs : List (Nat × Nat)) (F : Nat)
    (bound : ∀ z ∈ xs, z.1 ≤ F) :
    (xs.map fun z => z.1 * z.2).sum ≤ F * (xs.map Prod.snd).sum := by
  induction xs with
  | nil => simp
  | cons z zs ih =>
    have first := Nat.mul_le_mul_right z.2 (bound z (by simp))
    have rest := ih (fun a ha => bound a (by simp [ha]))
    simp only [List.map_cons, List.sum_cons, Nat.mul_add]
    exact Nat.add_le_add first rest

#print axioms asymmetricRepair
#print axioms margins
#print axioms weightedCharge
end ValueIntersections
