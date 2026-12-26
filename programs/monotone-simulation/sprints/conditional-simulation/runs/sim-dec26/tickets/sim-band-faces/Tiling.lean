import Std

namespace BandFaces

/-- j charged signed blocks all at most w, with R mixed weights.
    A caps the number of tests per block. M is a uniform run bound. -/
def slots (R w L A M j : Nat) : Nat :=
  (R - j*w) + j*M - min (j*A) ((j*w - R)/L)

/-- The total reserve and per-block cap bound the sum of discounts. -/
theorem discount (G y : Nat → Nat) (w L A j : Nat) (pos : 0 < L)
    (fits : ∀ i, i < j → y (i+1) ≤ y i + w)
    (base : y 0 = 0 ∧ G 0 = 0)
    (price : ∀ i, i < j → G (i+1) * L + y (i+1) ≤ G i * L + y i + w)
    (cap : ∀ i, i < j → G (i+1) ≤ G i + A) :
    y j ≤ j*w ∧ G j ≤ min (j*A) ((j*w-y j)/L) := by
  suffices y j ≤ j*w ∧ G j * L + y j ≤ j*w ∧ G j ≤ j*A by
    refine ⟨this.1, Nat.le_min.mpr ⟨this.2.2, ?_⟩⟩
    apply (Nat.le_div_iff_mul_le pos).mpr
    omega
  induction j with
  | zero => simp [base.1, base.2]
  | succ j ih =>
    have last := ih (fun i hi => fits i (by omega))
      (fun i hi => price i (by omega)) (fun i hi => cap i (by omega))
    have width := fits j (by omega)
    have charge := price j (by omega)
    have limit := cap j (by omega)
    rw [Nat.succ_mul, Nat.succ_mul]
    omega

/-- Once the j blocks could cover the whole interval, a further block
    cannot help if M*L covers w. This includes all nonbinding caps. -/
theorem more (R w L A M j : Nat) (pos : 0 < L)
    (full : R ≤ j*w) (big : w ≤ M*L) (hm : A ≤ M) :
    slots R w L A M j ≤ slots R w L A M (j+1) := by
  have one : (j*w - R + w)/L ≤ (j*w - R)/L + M := by
    have b : j*w - R < ((j*w - R)/L + 1)*L :=
      (Nat.div_lt_iff_lt_mul pos).mp (by omega)
    apply Nat.le_of_lt_succ
    apply (Nat.div_lt_iff_lt_mul pos).mpr
    rw [Nat.succ_mul, Nat.add_mul]
    rw [Nat.add_mul, Nat.one_mul] at b
    omega
  unfold slots
  rw [Nat.succ_mul, Nat.succ_mul, Nat.succ_mul]
  rw [show j*w+w-R = j*w-R+w by omega]
  omega

#print axioms discount
#print axioms more
end BandFaces
