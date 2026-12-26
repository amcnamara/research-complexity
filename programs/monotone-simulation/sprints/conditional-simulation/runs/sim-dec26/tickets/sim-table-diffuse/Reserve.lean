import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Successive draws from a weighted reserve, removing the drawn edge.
   The price of a set of distinct requests includes each edge only once. -/
namespace Diffuse
open Finset
variable {E : Type} [DecidableEq E] (p : E → ℝ) (T : Finset E)
noncomputable def avoid : ℕ → Finset E → ℝ
  | 0, _ => 1
  | n+1, S =>
      (∑ i ∈ S \ T, p i * avoid n (S.erase i)) / ∑ i ∈ S, p i

theorem reserve (c F e : ℝ) (hf : 0 < F) (hc : 0 ≤ c)
    (he : 0 ≤ e) (heF : e ≤ F)
    (hp : ∀ i, 0 ≤ p i) (cap : ∀ i, p i ≤ c)
    (cost : ∑ i ∈ T, p i ≤ e)
    (n : ℕ) (S : Finset E) (room : F + n*c ≤ ∑ i ∈ S, p i) :
    (1-e/F)^n ≤ avoid p T n S := by
  induction n generalizing S with
  | zero => simp [avoid]
  | succ n ih =>
    rw [Nat.cast_succ] at room
    have large : F ≤ ∑ i ∈ S, p i := by
      nlinarith [mul_nonneg (Nat.cast_nonneg (α := ℝ) n) hc]
    have total := lt_of_lt_of_le hf large
    have ok : (∑ i ∈ S, p i) - e ≤ ∑ i ∈ S \ T, p i := by
      have one : ∑ i ∈ S ∩ T, p i ≤ e :=
        le_trans (sum_le_sum_of_subset_of_nonneg inter_subset_right
          (fun i _ _ => hp i)) cost
      have two := sum_sdiff (inter_subset_left (s₁ := S) (s₂ := T)) (f := p)
      have diff : S \ (S ∩ T) = S \ T := by ext; simp +contextual
      rw [diff] at two
      linarith
    have one : (1 - e/F) * (∑ i ∈ S, p i) ≤ ∑ i ∈ S \ T, p i := by
      have h := mul_le_mul_of_nonneg_left large (div_nonneg he hf.le)
      rw [div_mul_cancel₀ e hf.ne'] at h
      linarith
    have step (i : E) (hi : i ∈ S \ T) :
        p i * (1-e/F)^n ≤ p i * avoid p T n (S.erase i) := by
      apply mul_le_mul_of_nonneg_left _ (hp i)
      apply ih
      have h := sum_erase_add _ p (mem_sdiff.mp hi).1
      linarith [cap i]
    have pos : 0 ≤ (1-e/F)^n :=
      pow_nonneg (sub_nonneg.mpr ((div_le_one hf).mpr heF)) n
    rw [avoid, le_div_iff₀ total]
    calc
      _ = ((1-e/F)*(∑ i ∈ S, p i)) * (1-e/F)^n := by ring
      _ ≤ (∑ i ∈ S \ T, p i) * (1-e/F)^n := mul_le_mul_of_nonneg_right one pos
      _ ≤ _ := by rw [sum_mul]; exact sum_le_sum step

/-- For the absent data bits, once the positive locations have been
revealed, these are the individual conditional collision probabilities. -/
theorem hits {I : Type} (A : Finset I) (U : I → Finset E)
    (disj : (↑A : Set I).PairwiseDisjoint U)
    (b e : ℝ) (hb : 0 < b)
    (mass : ∀ i ∈ A, b ≤ ∑ j ∈ U i, p j)
    (hp : ∀ j, 0 ≤ p j) (cost : ∑ j ∈ T, p j ≤ e) :
    (∑ i ∈ A, (∑ j ∈ U i ∩ T, p j) / ∑ j ∈ U i, p j) ≤ e / b := by
  have disj' : (↑A : Set I).PairwiseDisjoint (fun i => U i ∩ T) := by
    intro i hi j hj h
    exact (disj hi hj h).mono inter_subset_left inter_subset_left
  have sub : A.biUnion (fun i => U i ∩ T) ⊆ T := by
    intro x hx
    obtain ⟨i, _, hs⟩ := mem_biUnion.mp hx
    exact (mem_inter.mp hs).2
  calc
    _ ≤ ∑ i ∈ A, (∑ j ∈ U i ∩ T, p j) / b := by
      exact sum_le_sum fun i hi => div_le_div_of_nonneg_left
        (sum_nonneg fun j _ => hp j) hb (mass i hi)
    _ = (∑ j ∈ A.biUnion (fun i => U i ∩ T), p j) / b := by
      simp only [sum_biUnion disj', div_eq_mul_inv, sum_mul]
    _ ≤ _ := div_le_div_of_nonneg_right
      (le_trans (sum_le_sum_of_subset_of_nonneg sub (fun j _ _ => hp j)) cost) hb.le

#print axioms reserve
#print axioms hits
end Diffuse
