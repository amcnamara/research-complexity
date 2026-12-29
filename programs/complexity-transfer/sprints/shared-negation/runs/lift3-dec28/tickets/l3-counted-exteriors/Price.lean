import Mathlib.Tactic

namespace LiftThree.Guard.Price

/-- A complete row of cuts contributes its count plus the answer at equality. -/
theorem row (r x : ℕ) (a : ℕ → ℕ) (hx : x ≤ r)
    (h : ∀ i, i < x → a i = 1) (h' : ∀ i, x < i → a i = 0) :
    (∑ i ∈ Finset.range (r+1), a i) = x + a x := by
  induction r, hx using Nat.le_induction with
  | base =>
    rw [Finset.sum_range_succ]
    have eq : (∑ i ∈ Finset.range x, a i) = ∑ _i ∈ Finset.range x, (1 : ℕ) :=
      Finset.sum_congr rfl (fun i hi => h i (Finset.mem_range.mp hi))
    simp [eq]
  | succ n hn ih =>
    rw [Finset.sum_range_succ, ih, h' (n+1) (by omega), add_zero]

/-- Sum the rows with a partition of the input count. -/
theorem tally {ι : Type} (D : Finset ι) (r x : ι → ℕ) (w : ℕ)
    (a : ι → ℕ → ℕ) (hx : ∀ j ∈ D, x j ≤ r j)
    (part : ∑ j ∈ D, x j = w)
    (h : ∀ j ∈ D, ∀ i, i < x j → a j i = 1)
    (h' : ∀ j ∈ D, ∀ i, x j < i → a j i = 0) :
    (∑ j ∈ D, ∑ i ∈ Finset.range (r j+1), a j i) =
      w + ∑ j ∈ D, a j (x j) := by
  calc
    _ = ∑ j ∈ D, (x j + a j (x j)) :=
      Finset.sum_congr rfl fun j hj => row (r j) (x j) (a j) (hx j hj) (h j hj) (h' j hj)
    _ = _ := by rw [Finset.sum_add_distrib, part]

/-- A single threshold works with adversarial correlated mistakes. -/
theorem threshold (M g q u v s t e f : ℕ)
    (hw : M ≤ u) (hw' : v < M+g) (hs : q ≤ s+e) (ht : t ≤ f)
    (he : e+f+g ≤ q) : v+t < M+q-e ∧ M+q-e ≤ u+s := by
  omega

/-- Fewer than g exact rows fail for the two extreme weights at this readout. -/
theorem tooFew (M g q : ℕ) (h : q < g) : M+q ≤ M+g-1 := by
  omega

/-- When the lower guard is active and the upper guard is absent,
    a deleted present input cannot make a false answer true. -/
theorem cleared (z a b : ℕ) (F D : Prop) (pos : 0 < z)
    (width : z < a+b+1) (antitoneOnDeletion : D → F) (hf : ¬F) :
    ¬ (a+b ≤ z-1 ∨ (a ≤ z-1 ∧ D)) := by
  rintro (h | ⟨_, hd⟩)
  · omega
  · exact hf (antitoneOnDeletion hd)

#print axioms row
#print axioms tally
#print axioms threshold
#print axioms tooFew
#print axioms cleared

end LiftThree.Guard.Price
