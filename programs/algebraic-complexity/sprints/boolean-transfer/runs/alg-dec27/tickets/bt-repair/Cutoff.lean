import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Two implications in the counting argument of cutoff.md.
The sign bound and the construction of the fixed list of test points
are separate hand arguments. -/
namespace ShiftCutoff

variable {I W X Y : Type} [Fintype W]

/-- The cone test recovers the entire labeling. An omitted point
would violate the very equation indexed by that point. -/
theorem recover (S : Set I) (G : I → I → ℝ) (q t : ℝ)
    (diag : ∀ i, G i i = q) (below : t < q)
    (u v : I → W → ℝ)
    (rows : ∀ i ∈ S, ∀ a, 0 ≤ u i a)
    (cols : ∀ j ∉ S, ∀ a, 0 ≤ v j a)
    (prod : ∀ i ∈ S, ∀ j ∉ S, (∑ a, u i a * v j a) = t - G i j)
    (i : I) :
    i ∈ S ↔ ∃ z : W → ℝ, (∀ a, 0 ≤ z a) ∧
      ∀ j ∉ S, (∑ a, z a * v j a) = t - G i j := by
  constructor
  · intro hi
    exact ⟨u i, rows i hi, prod i hi⟩
  · rintro ⟨z, hz, he⟩
    by_contra hi
    have nn : 0 ≤ ∑ a, z a * v i a :=
      Finset.sum_nonneg fun a _ => mul_nonneg (hz a) (cols i hi a)
    rw [he i hi, diag] at nn
    exact (not_le.mpr below) (sub_nonneg.mp nn)

/-- Pay for exactly two signs per coordinate. The same row weights
work with both b and -b. -/
theorem pay (first : W) (a : X → W → ℝ) (b : Y → W → ℝ) (t : ℝ)
    (ha : ∀ x, (∑ k, |a x k|) ≤ t) (hb : ∀ y k, |b y k| ≤ 1) :
    (∀ y k, 0 ≤ 1 - b y k ∧ 0 ≤ 1 + b y k) ∧
    ∃ l r : X → W → ℝ, (∀ x k, 0 ≤ l x k ∧ 0 ≤ r x k) ∧
      ∀ x y, (∑ k, (l x k * (1 - b y k) + r x k * (1 + b y k))) =
        t - ∑ k, a x k * b y k := by
  classical
  let m (x : X) (k : W) := |a x k| + if k = first then t - ∑ j, |a x j| else 0
  have bound (x : X) (k : W) : |a x k| ≤ m x k := by
    unfold m
    split
    · exact le_add_of_nonneg_right (sub_nonneg.mpr (ha x))
    · simp
  have total (x : X) : ∑ k, m x k = t := by
    simp [m, Finset.sum_add_distrib]
  constructor
  · intro y k
    constructor <;> linarith [(abs_le.mp (hb y k)).1, (abs_le.mp (hb y k)).2]
  refine ⟨fun x k => (m x k + a x k) / 2, fun x k => (m x k - a x k) / 2, ?_, ?_⟩
  · intro x k
    change 0 ≤ (m x k + a x k) / 2 ∧ 0 ≤ (m x k - a x k) / 2
    refine ⟨div_nonneg ?_ zero_le_two, div_nonneg ?_ zero_le_two⟩
    · exact neg_le_iff_add_nonneg.mp ((neg_le_abs _).trans (bound x k))
    · exact sub_nonneg.mpr (abs_le.mp (bound x k)).2
  · intro x y
    calc
      _ = ∑ k, (m x k - a x k * b y k) := by
        apply Finset.sum_congr rfl
        intro k _
        ring
      _ = _ := by rw [Finset.sum_sub_distrib, total]

#print axioms recover
#print axioms pay
end ShiftCutoff
