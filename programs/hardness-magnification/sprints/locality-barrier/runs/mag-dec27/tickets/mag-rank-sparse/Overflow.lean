import Expansion

/-! A common selection of cubic entries per label on an equal-flag rectangle.
A buffer of n slots between the row cap and column overflow pays one
disagreement with no enumeration of entire tuples. -/
namespace SparseOverflow
open EditedTrees SharedParity Finset
variable {X Y I L : Type} [Fintype I] [Fintype L] [DecidableEq L]

def neq (l k : L) : ℝ := if l = k then 0 else 1

theorem overflow (u : X → I → L) (v : Y → I → L) (count : I → L → ℝ)
    (n cap : ℝ) (hn : 0 < n) (hc : ∀ i l, 0 ≤ count i l ∧ count i l ≤ n)
    (hx : ∀ x, ∑ i, count i (u x i) ≤ cap)
    (hy : ∀ y, cap + n ≤ ∑ i, count i (v y i)) :
    Factors (((I × L) ⊕ Unit) ⊕ Unit)
      (fun x y => (∑ i, neq (u x i) (v y i)) - 1) := by
  let g (i : I) (l : L) (y : Y) :=
    n * neq l (v y i) - (count i (v y i) - count i l)
  have ng (i : I) (l : L) (y : Y) : 0 ≤ g i l y := by
    by_cases e : l = v y i
    · simp [g, neq, e]
    · simp only [g, neq, if_neg e, mul_one]
      linarith [(hc i l).1, (hc i (v y i)).2]
  have a := sumFactors (fun i x y => g i (u x i) y)
    (fun i => rowTypes (fun x => u x i) (g i) (ng i))
  have b := singleFactor (fun x => cap - ∑ i, count i (u x i)) (fun _ : Y => (1:ℝ))
    (fun x => sub_nonneg.mpr (hx x)) (fun _ => zero_le_one)
  have c := singleFactor (fun _ : X => (1:ℝ)) (fun y => (∑ i, count i (v y i)) - (cap+n))
    (fun _ => zero_le_one) (fun y => sub_nonneg.mpr (hy y))
  convert scale (addFactors (addFactors a b) c) n⁻¹ (inv_nonneg.mpr hn.le) using 1
  funext x y
  simp only [g, sum_sub_distrib, ← mul_sum, one_mul, mul_one]
  rw [← mul_right_inj' hn.ne', ← mul_assoc, mul_inv_cancel₀ hn.ne', one_mul]
  ring

#print axioms overflow
end SparseOverflow
