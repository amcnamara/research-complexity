import Mathlib.FieldTheory.ChevalleyWarning

/-! Any transcript cheaper than a bank leaves two promised inputs of
opposite colour. The polynomials below are restrictions to the two axes. -/
namespace IntersectionDegree

open MvPolynomial
abbrev F := ZMod 2
variable {σ ι : Type} [Fintype σ] [DecidableEq σ] [Fintype ι]

theorem nonzero_collision (f : ι → MvPolynomial σ F)
    (h : (∑ i, (f i).totalDegree) < Fintype.card σ) :
    ∃ x : σ → F, x ≠ 0 ∧ ∀ i, eval x (f i) = eval 0 (f i) := by
  let g := fun i => f i - C (eval 0 (f i))
  have bound : (∑ i, (g i).totalDegree) < Fintype.card σ := by
    refine lt_of_le_of_lt (Finset.sum_le_sum ?_) h
    intro i _
    exact (totalDegree_sub _ _).trans (by simp)
  have even := char_dvd_card_solutions_of_fintype_sum_lt 2 bound
  let sol := {x : σ → F // ∀ i, eval x (g i) = 0}
  have eq (x : σ → F) (i : ι) :
      eval x (g i) = 0 ↔ eval x (f i) = eval 0 (f i) := by
    simp [g, sub_eq_zero]
  by_contra hbad
  let z : sol := ⟨0, fun i => (eq 0 i).mpr rfl⟩
  have uniq (x : sol) : x = z := by
    apply Subtype.ext
    by_contra hne
    exact hbad ⟨x.val, hne, fun i => (eq _ i).mp (x.property i)⟩
  have one : Fintype.card sol = 1 := Fintype.card_eq_one_iff.mpr ⟨z, uniq⟩
  change 2 ∣ Fintype.card sol at even
  rw [one] at even
  exact (by decide : ¬ 2 ∣ 1) even

-- The transcript at zero is fixed. Equal answers along this list imply
-- that the writer followed it and produced the same output.
theorem transcript_bound {Y : Type}
    (left right : ι → MvPolynomial σ F) (price : ι → ℕ)
    (lc : ∀ i, (left i).totalDegree ≤ price i)
    (rc : ∀ i, (right i).totalDegree ≤ price i)
    (a b : (σ → F) → Y) (empty : Y)
    (left_same : ∀ x, (∀ i, eval x (left i) = eval 0 (left i)) → a x = empty)
    (right_same : ∀ y, (∀ i, eval y (right i) = eval 0 (right i)) → b y = empty)
    (opposite : ∀ x y, x ≠ 0 → y ≠ 0 → a x ≠ b y) :
    Fintype.card σ ≤ ∑ i, price i := by
  by_contra! small
  obtain ⟨x, hx, vx⟩ := nonzero_collision left
    (lt_of_le_of_lt (Finset.sum_le_sum fun i _ => lc i) small)
  obtain ⟨y, hy, vy⟩ := nonzero_collision right
    (lt_of_le_of_lt (Finset.sum_le_sum fun i _ => rc i) small)
  exact opposite x y hx hy ((left_same x vx).trans (right_same y vy).symm)

#print axioms nonzero_collision
#print axioms transcript_bound
end IntersectionDegree
