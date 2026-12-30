import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.RankNullity
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Selected algebraic steps for the exact Hamming comparison.
The LP, volume and packing arguments are in the accompanying notes. -/

namespace HammingWidth

open Finset Module Submodule

/-- Old primal and dual positives survive a strict complementary choice
when the old and new choices are mutually complementary. -/
theorem complete (f g u v : ℝ)
    (h : 0 < u+v) (a : f*v = 0) (b : u*g = 0) :
    (0 < f → 0 < u) ∧ (0 < g → 0 < v) := by
  constructor
  · intro p
    have z := (mul_eq_zero.mp a).resolve_left p.ne'
    linarith
  · intro p
    have z := (mul_eq_zero.mp b).resolve_right p.ne'
    linarith

/-- Multiplicative cost of an antipodal parity crossing on two edges.
The residual has positive leg sum x, endpoint y and maximum ratio r. -/
theorem ratio (x y r t : ℝ) (ht : 0 < t) (hx : 0 < x)
    (legs : x ≤ 2*(1-t)) (mass : x + 2*t ≤ y) (cost : y ≤ r*x) :
    1 ≤ r*(1-t) := by
  have hr : 0 ≤ r-1 := by
    by_contra h
    have z := mul_neg_of_neg_of_pos (lt_of_not_ge h) hx
    nlinarith
  nlinarith [mul_le_mul_of_nonneg_left legs hr]

section Cut

variable {X I : Type} [Fintype X] [Fintype I]

/-- Form of (15) before restriction to the projected space. -/
theorem projectedCut (c : X → I → ℝ) (w : I → ℝ)
    (d H : X → X → ℝ) (P : X → X → ℝ)
    (paid : ∀ x y, d x y = H x y + ∑ i, w i * c x i * (1-c y i))
    (constant : ∀ y, ∑ z, P y z = 0)
    (distance : ∀ x y, ∑ z, P y z * d x z = 0) (a b : X) :
    ∑ x, P a x * (∑ y, P b y * H x y) =
      ∑ i, w i * (∑ x, P a x * c x i) * (∑ y, P b y * c y i) := by
  have key (x : X) :
      ∑ y, P b y * H x y = ∑ i, w i * c x i * (∑ y, P b y * c y i) := by
    have h := distance x b
    simp_rw [paid, mul_add, mul_sum] at h
    rw [sum_add_distrib, sum_comm (f := fun y i => P b y * (w i * c x i * (1-c y i)))] at h
    have neg (i : I) :
        ∑ y, P b y * (w i * c x i * (1-c y i)) =
          -(w i * c x i * (∑ y, P b y * c y i)) := by
      calc
        _ = w i * c x i * ((∑ y, P b y) - ∑ y, P b y * c y i) := by
          rw [← sum_sub_distrib, mul_sum]
          exact sum_congr rfl fun y _ => by ring
        _ = _ := by rw [constant]; ring
    simp_rw [neg, sum_neg_distrib] at h
    exact sub_eq_zero.mp (by rw [sub_eq_add_neg]; exact h)
  simp_rw [key]
  rw [show (∑ x, P a x * ∑ i, w i * c x i * (∑ y, P b y * c y i)) =
      ∑ i, ∑ x, P a x * (w i * c x i * (∑ y, P b y * c y i)) by
        simp only [mul_sum]; rw [sum_comm]]
  refine sum_congr rfl (fun i _ => ?_)
  have h : w i * (∑ x, P a x * c x i) = ∑ x, w i * (P a x * c x i) := by rw [mul_sum]
  rw [h, sum_mul]
  exact sum_congr rfl fun x _ => by ring

end Cut

section Space

variable {K E F : Type} [Field K] [AddCommGroup E] [Module K E]
  [FiniteDimensional K E] [AddCommGroup F] [Module K F]

private theorem quotientDimension (p : E →ₗ[K] F) (A : Submodule K E) :
    finrank K (A.map p) + finrank K (A ⊓ LinearMap.ker p : Submodule K E) = finrank K A := by
  have a := (p.domRestrict A).finrank_range_add_finrank_ker
  rw [LinearMap.range_domRestrict, LinearMap.ker_domRestrict, ← finrank_map_subtype_eq,
      map_comap_eq, range_subtype] at a
  exact a

noncomputable def gap (A B : Submodule K E) : ℕ :=
  finrank K A + finrank K B - 2*finrank K (A ⊓ B : Submodule K E)

/-- Splitting along any invariant subspace does not increase total
dimension lost. Use p with kernel Z, and B = D A in (19). -/
theorem splitting (p : E →ₗ[K] F) (A B : Submodule K E) :
    gap (A ⊓ LinearMap.ker p) (B ⊓ LinearMap.ker p) +
    gap (A.map p) (B.map p) ≤ gap A B := by
  have a := quotientDimension p A
  have b := quotientDimension p B
  have c := quotientDimension p (A ⊓ B)
  have d := finrank_mono (map_inf_le (p := A) (q := B) p)
  have e : (A ⊓ LinearMap.ker p) ⊓ (B ⊓ LinearMap.ker p) =
      A ⊓ B ⊓ LinearMap.ker p := by
    simp only [inf_assoc, inf_left_comm, inf_comm, inf_idem]
  have u (Y Z : Submodule K E) :
      2*finrank K (Y ⊓ Z : Submodule K E) ≤ finrank K Y + finrank K Z := by
    have h := finrank_mono (inf_le_left : Y ⊓ Z ≤ Y)
    have k := finrank_mono (inf_le_right : Y ⊓ Z ≤ Z)
    omega
  have g := u (A ⊓ LinearMap.ker p) (B ⊓ LinearMap.ker p)
  rw [e] at g
  have i := finrank_mono (inf_le_left : A.map p ⊓ B.map p ≤ A.map p)
  have j := finrank_mono (inf_le_right : A.map p ⊓ B.map p ≤ B.map p)
  unfold gap
  rw [e]
  omega

end Space


section Projection

/-- The rank-one determinant update in (20) forces a strict decrease
above the selected diagonal threshold. -/
theorem shrink (c v : ℝ) (hlt : c < 1) (large : 1 < (1+c)*v) :
    1 - (1-c*c)*v < c := by
  have h := mul_lt_mul_of_pos_left large (sub_pos.mpr hlt)
  linarith

variable {B I : Type} [Fintype B] [Fintype I]

/-- Given the squared block masses of a projection, the code separation
and Frobenius estimates imply the displacement bound on a sparse piece.
The type B here indexes ordered off-diagonal blocks. -/
theorem countedMass (weight : B → ℝ) (hit : I → B → ℝ) (loss : I → ℝ)
    (dim d : ℝ) (hd : 0 ≤ d) (positive : ∀ b, 0 ≤ weight b)
    (sep : ∀ b, d ≤ ∑ j, hit j b)
    (frob : ∀ j, 4 * ∑ b, hit j b * weight b ≤ loss j)
    (off : dim ≤ 2 * ∑ b, weight b) :
    2*d*dim ≤ ∑ j, loss j := by
  calc
    _ ≤ 4 * ∑ b, d * weight b := by
      rw [← mul_sum]
      linarith [mul_le_mul_of_nonneg_left off hd]
    _ ≤ 4 * ∑ b, (∑ j, hit j b) * weight b := by
      exact mul_le_mul_of_nonneg_left
        (sum_le_sum fun b _ => mul_le_mul_of_nonneg_right (sep b) (positive b))
        (by norm_num)
    _ = ∑ j, 4 * ∑ b, hit j b * weight b := by
      simp only [sum_mul, mul_sum]
      rw [sum_comm]
    _ ≤ _ := sum_le_sum fun j _ => frob j

/-- Recover (18) from the graph displacements. -/
theorem graphs (d v gapZ blockRank : ℝ) (move pos neg : I → ℝ)
    (hd : 0 ≤ d) (hv : 0 ≤ v)
    (bound : blockRank ≤ v*gapZ) (cost : 2*d*gapZ ≤ ∑ j, move j)
    (graph : ∀ j, move j = 2*(pos j + neg j)) :
    d*blockRank ≤ v * ∑ j, (pos j + neg j) := by
  simp_rw [graph, ← mul_sum] at cost
  linarith [mul_le_mul_of_nonneg_left bound hd, mul_le_mul_of_nonneg_left cost hv]

end Projection

#print axioms shrink
#print axioms countedMass
#print axioms graphs

#print axioms complete
#print axioms ratio
#print axioms projectedCut
#print axioms splitting

end HammingWidth
