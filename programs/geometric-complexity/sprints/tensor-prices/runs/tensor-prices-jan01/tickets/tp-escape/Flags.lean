import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local lemmas for flags.md. Real positive entries are covered by rectangles.
    We use color indices for row functions and vertex labels for the simplices. -/
namespace ContactFlags
open Finset

/-- A weak sign for a whole cell is inherited from an interior point.
    For a boundary point of the cell there is an extension past the interior point. -/
theorem oneSide {x y z t : ℝ} (h : 0 ≤ x) (ht : 0 < t) (ht' : t ≤ 1)
    (line : x = t * y + (1 - t) * z)
    (sign : (0 ≤ y ∧ 0 ≤ z) ∨ (y ≤ 0 ∧ z ≤ 0)) : 0 ≤ y := by
  rcases sign with pos | neg
  · exact pos.1
  · have hy : 0 ≤ t*y := by
      linarith [mul_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr ht') neg.2]
    exact nonneg_of_mul_nonneg_right hy ht

/-- Paired residuals at any two points in a fixed successful graph.
    If the tested integer is nonzero, its sign governs both points.
    If it vanishes, agreement propagates up from the next pair of residuals. -/
theorem pairStep (u v a b r s q : ℝ) (z : ℤ)
    (hq : 0 < q) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hu : q*u = a*(z : ℝ)+r) (hv : q*v = b*(z : ℝ)+s)
    (hr : |r| ≤ a/4) (hs : |s| ≤ b/4)
    (nextPair : 0 ≤ r*s) : 0 ≤ u*v := by
  apply nonneg_of_mul_nonneg_right _ (mul_pos hq hq)
  rw [show q*q*(u*v) = q*u*(q*v) by ring, hu, hv]
  rcases lt_trichotomy z 0 with neg | zero | pos
  · have hz : (z : ℝ) ≤ -1 := by exact_mod_cast (show z ≤ -1 by omega)
    exact mul_nonneg_of_nonpos_of_nonpos
      (by linarith [(abs_le.mp hr).2, mul_le_mul_of_nonneg_left hz ha])
      (by linarith [(abs_le.mp hs).2, mul_le_mul_of_nonneg_left hz hb])
  · simpa [zero] using nextPair
  · have hz : 1 ≤ (z : ℝ) := by exact_mod_cast (show 1 ≤ z by omega)
    exact mul_nonneg
      (by linarith [(abs_le.mp hr).1, mul_le_mul_of_nonneg_left hz ha])
      (by linarith [(abs_le.mp hs).1, mul_le_mul_of_nonneg_left hz hb])

/-- The digit update preserves zero coordinates and kills every largest coordinate. -/
theorem pivot (u a r : ℝ) (q v : ℤ) (ha : 0 < a)
    (upd : r = (q : ℝ)*u - a*(v : ℝ)) (hr : |r| < a)
    (p : u = 0 ∨ u = a ∨ u = -a) : r = 0 := by
  obtain ⟨z, hz⟩ : ∃ z : ℤ, r = a * (z : ℝ) := by
    rcases p with h | h | h
    · use -v
      rw [upd, h, Int.cast_neg]
      ring
    · use q-v
      rw [upd, h, Int.cast_sub]
      ring
    · use -q-v
      rw [upd, h, Int.cast_sub, Int.cast_neg]
      ring
  rw [hz, abs_mul, abs_of_pos ha] at hr
  have less : |(z : ℝ)| < 1 := lt_of_mul_lt_mul_left (by simpa using hr : a * |(z : ℝ)| < a*1) ha.le
  have zero : z = 0 := by
    have h1 : -1 < z := by exact_mod_cast (abs_lt.mp less).1
    have h2 : z < 1 := by exact_mod_cast (abs_lt.mp less).2
    omega
  simp [hz, zero]

/-- On a shared face, the local coefficients and points agree at every
    used color. The arbitrary choice of a containing simplex then drops out.
    The reference coefficient vector has no dependence on the column label. -/
theorem glued {I W Q V X : Type*} [Fintype I]
    (active : W → Q → Prop) (alpha : W → I → ℝ)
    (corner : W → I → V) (vertex : Q → I → V)
    (loss : V → X → ℝ) (target : W → X → ℝ)
    (nonneg : ∀ w i, 0 ≤ alpha w i) (valid : ∀ v x, 0 ≤ loss v x)
    (eval : ∀ w x, target w x = ∑ i, alpha w i * loss (corner w i) x)
    (compat : ∀ w q, active w q → ∀ i, 0 < alpha w i → corner w i = vertex q i) :
    ∃ H : I → Q × X → ℝ, (∀ i j, 0 ≤ H i j) ∧
      ∀ w q, active w q → ∀ x, target w x = ∑ i, alpha w i * H i (q,x) := by
  refine ⟨fun i j => loss (vertex j.1 i) j.2, fun _ _ => valid _ _, ?_⟩
  intro w q h x
  rw [eval]
  refine sum_congr rfl ?_
  intro i _
  rcases eq_or_lt_of_le (nonneg w i) with e | hpos
  · simp [← e]
  · rw [compat w q h i hpos]

/-- The diagonal of a triangular contact family forces the same cost even
    for fractional rectangle covers. Rows and columns are restricted to marks. -/
theorem marks {d : ℕ} {J : Type*} [Fintype J] (wt : J → ℝ)
    (hw : ∀ j, 0 ≤ wt j) (A B : J → Fin d → Prop)
    [∀ j i, Decidable (A j i)] [∀ j i, Decidable (B j i)]
    (legal : ∀ j i k, i < k → A j i → B j k → False)
    (cover : ∀ i, 1 ≤ ∑ j, if A j i ∧ B j i then wt j else 0) :
    (d : ℝ) ≤ ∑ j, wt j := by
  have h := sum_le_sum (s := univ) (fun i _ => cover i)
  rw [sum_comm] at h
  -- Only the double sum can be transposed.
  simp only [sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one] at h
  refine h.trans (sum_le_sum ?_)
  intro j _
  by_cases ex : ∃ i, A j i ∧ B j i
  · obtain ⟨i, ha, hb⟩ := ex
    rw [sum_eq_single i]
    · simp [ha, hb]
    · intro k _ ne
      apply if_neg
      intro hk
      rcases lt_or_gt_of_ne ne with lt | gt
      · exact legal j k i lt hk.1 hb
      · exact legal j i k gt ha hk.2
    · simp
  · simp only [not_exists] at ex
    simpa [ex] using hw j

/-- The discarded matrix is nonnegative, zero at ties and uniformly
    dominated by the actual losing deficit with a size-dependent constant. -/
theorem residue {M H T C L : ℝ} (ht : 0 ≤ T) (hl : C ≤ L)
    (hb : |M-H| ≤ C*T) :
    let E := M-H+C*T
    H + (L-C)*T + E = M+L*T ∧ 0 ≤ E ∧ E ≤ 2*C*T ∧ 0 ≤ (L-C)*T := by
  obtain ⟨lo,hi⟩ := abs_le.mp hb
  exact ⟨by ring, by linarith, by linarith, mul_nonneg (sub_nonneg.mpr hl) ht⟩

#print axioms oneSide
#print axioms pairStep
#print axioms pivot
#print axioms glued
#print axioms marks
#print axioms residue
end ContactFlags
