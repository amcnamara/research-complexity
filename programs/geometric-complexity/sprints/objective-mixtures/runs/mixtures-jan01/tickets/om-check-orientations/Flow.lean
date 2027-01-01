import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Data.Fintype.BigOperators

namespace OrientationReview
open Finset

/-- Rows of B are the coefficients of the comparison variables in each
branch slack. The branch flow equations say Bᵀ s is the all-ones vector.
This identity also works on signed auxiliary directions. -/
theorem flow_gap {I J : Type*} [Fintype I] [Fintype J]
    (B : I → J → ℝ) (s L : I → ℝ) (u : J → ℝ)
    (balance : ∀ j, ∑ i, s i * B i j = 1) :
    ∑ i, s i * ((∑ j, B i j * u j) - L i) =
    (∑ j, u j) - ∑ i, s i * L i := by
  simp only [mul_sub, sum_sub_distrib, mul_sum, ← mul_assoc]
  rw [sum_comm]
  congr 1
  exact sum_congr rfl fun j _ => by rw [← sum_mul, balance, one_mul]

/-- At a tie, change just that branch of a deterministic flow. The two
flows have the same projection and the same tail. Their earlier totals
p, q may differ. The two current branch readings are l, r on the
auxiliary witness, d records its earlier selected slacks. -/
def Flip (a : ℕ) (c e : ℕ → ℝ) : Prop :=
  ∃ (m l r : ℝ) (p q d : ℕ → ℝ),
    0 < m ∧ (∀ j < a, |d j| ≤ c j) ∧
    m*l + (∑ j ∈ range a, p j * d j) =
      m*r + (∑ j ∈ range a, q j * d j) ∧
    c a + e a ≤ l - r

theorem flip_zero {a : ℕ} {c e : ℕ → ℝ}
    (hc : 0 ≤ c a) (he : 0 ≤ e a)
    (before : ∀ j < a, c j = 0) (flip : Flip a c e) :
    c a = 0 ∧ e a = 0 := by
  obtain ⟨m, l, r, p, q, d, hm, hd, eq, upper⟩ := flip
  have vanishes (b : ℕ → ℝ) : ∑ j ∈ range a, b j * d j = 0 := by
    refine sum_eq_zero fun j hj => ?_
    have hj' := mem_range.mp hj
    have hz : d j = 0 := abs_nonpos_iff.mp ((hd j hj').trans_eq (before j hj'))
    rw [hz, mul_zero]
  rw [vanishes p, vanishes q, add_zero, add_zero] at eq
  have same := mul_left_cancel₀ hm.ne' eq
  constructor <;> linarith

/-- c is the selected branch slack, e the other one. For a strict
winner the coupling gives c = 0. Every tie supplies a flip. -/
theorem selected_zero (g : ℕ) (c e : ℕ → ℝ)
    (pos : ∀ a < g, 0 ≤ c a ∧ 0 ≤ e a)
    (step : ∀ a < g, c a = 0 ∨ Flip a c e) :
    ∀ a < g, c a = 0 ∧ (Flip a c e → e a = 0) := by
  intro a
  induction a using Nat.strong_induction_on with
  | h a ih =>
    intro ha
    have earlier : ∀ j < a, c j = 0 :=
      fun j hj => (ih j hj (hj.trans ha)).1
    have both := flip_zero (pos a ha).1 (pos a ha).2 earlier
    exact ⟨(step a ha).elim id (fun h => (both h).1), fun h => (both h).2⟩

/-- A common price for finitely many nonnegative capacities. Values
at zero capacity must already be nonpositive. The weights may depend
on the desired row, and need not sum to one. -/
theorem weighted_allowance {I : Type*} [Fintype I] (v g : I → ℝ)
    (hn : ∀ i, 0 ≤ g i) (hz : ∀ i, g i = 0 → v i ≤ 0) :
    ∃ K : ℝ, 1 ≤ K ∧ ∀ w : I → ℝ, (∀ i, 0 ≤ w i) →
      (∑ i, w i * v i) ≤ K * (∑ i, w i * g i) := by
  let cost (i : I) := |v i| / g i
  have pos (i) : 0 ≤ cost i := div_nonneg (abs_nonneg _) (hn i)
  let K := 1 + ∑ i, cost i
  have hK : 1 ≤ K := le_add_of_nonneg_right (sum_nonneg fun i _ => pos i)
  refine ⟨K, hK, ?_⟩
  intro w hw
  rw [mul_sum]
  refine sum_le_sum fun i _ => ?_
  rw [mul_left_comm K]
  refine mul_le_mul_of_nonneg_left ?_ (hw i)
  rcases (hn i).eq_or_lt with zero | hp
  · simpa [← zero] using hz i zero.symm
  have bound : cost i ≤ ∑ j, cost j :=
    single_le_sum (fun j _ => pos j) (mem_univ i)
  have hi : |v i| / g i ≤ K :=
    bound.trans (le_add_of_nonneg_left zero_le_one)
  exact (le_abs_self _).trans ((div_le_iff₀ hp).mp hi)

/-- The rows are the corner-indexed affine witnesses and the columns
are flow vertices. Interpolate both with a single gap allowance.
Several lift rows or slots can be included in the first index by
assigning weight zero to those not under test. -/
theorem two_interpolations {I J : Type*} [Fintype I] [Fintype J]
    (v g : I → J → ℝ) (hn : ∀ i j, 0 ≤ g i j)
    (hz : ∀ i j, g i j = 0 → v i j ≤ 0) :
    ∃ K : ℝ, 1 ≤ K ∧ ∀ (p : I → ℝ) (q : J → ℝ),
      (∀ i, 0 ≤ p i) → (∀ j, 0 ≤ q j) →
      (∑ i, p i * (∑ j, q j * v i j)) ≤
        K * (∑ i, p i * (∑ j, q j * g i j)) := by
  obtain ⟨K, one, bound⟩ := weighted_allowance
    (fun z : I × J => v z.1 z.2) (fun z => g z.1 z.2)
    (fun z => hn z.1 z.2) (fun z => hz z.1 z.2)
  refine ⟨K, one, fun p q hp hq => ?_⟩
  have result := bound (fun z => p z.1 * q z.2)
    (fun z => mul_nonneg (hp _) (hq _))
  simpa only [Fintype.sum_prod_type, mul_sum, mul_assoc] using result

/-- A valid row on a whole flow face cannot have a positive scaled
violation at a preimage of an excluded point. -/
theorem exclusion {I : Type*} (v : I → ℝ) (guard gap K : ℝ)
    (nonneg : 0 ≤ guard) (touch : gap = 0)
    (violated : ∃ j, 0 < v j)
    (bound : ∀ j, guard * v j ≤ K * gap) :
    guard = 0 := by
  obtain ⟨j, hj⟩ := violated
  have hn := bound j
  rw [touch, mul_zero] at hn
  exact le_antisymm (nonpos_of_mul_nonpos_left hn hj) nonneg

#print axioms flow_gap
#print axioms flip_zero
#print axioms selected_zero
#print axioms weighted_allowance
#print axioms two_interpolations
#print axioms exclusion
end OrientationReview
