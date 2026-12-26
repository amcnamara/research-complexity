import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Topology.MetricSpace.Pseudo.Defs
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Powerset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
noncomputable section
namespace Drift

variable {I X : Type} [Fintype I] [Fintype X]

/-- Index i chooses a term T i on positive mass w i. Distinct indices may
choose the same term. K i j is the normalized intersection moment. -/
theorem rowBound (T : I → Finset ℕ) (w : I → ℝ) (z τ : ℝ)
    (hz : 0 ≤ z) (i : I)
    (spread : ∀ A ∈ (T i).powerset, A ≠ ∅ →
      (∑ j, if A ⊆ T j then w j else 0) ≤ τ ^ A.card)
    (small : (∑ j, w j) + (1 + z * τ) ^ (T i).card - 1 ≤ 1) :
    (∑ j, w j * (1 + z) ^ (T i ∩ T j).card) ≤ 1 := by
  classical
  have expand (S : Finset ℕ) (r : ℝ) :
      (1 + r) ^ S.card = ∑ A ∈ S.powerset, r ^ A.card := by
    simpa using prod_one_add (f := fun _ => r) S
  let f (A : Finset ℕ) := (∑ j, if A ⊆ T j then w j else 0) * z ^ A.card
  have eq : (∑ j, w j * (1 + z) ^ (T i ∩ T j).card) =
      ∑ A ∈ (T i).powerset, f A := by
    unfold f
    simp only [sum_mul]
    rw [sum_comm (s := (T i).powerset)]
    refine sum_congr rfl fun j _ => ?_
    have sets : (T i ∩ T j).powerset = (T i).powerset.filter (· ⊆ T j) := by
      ext A
      simp [subset_inter_iff]
    rw [expand,sets, sum_filter,mul_sum]
    refine sum_congr rfl fun A _ => ?_
    by_cases h : A ⊆ T j <;> simp [h]
  have nil : ∅ ∈ (T i).powerset := by simp
  rw [eq, ← add_sum_erase _ _ nil]
  rw [expand, ← add_sum_erase _ _ nil] at small
  have le : (∑ A ∈ (T i).powerset.erase ∅, f A) ≤
      ∑ A ∈ (T i).powerset.erase ∅, (z * τ) ^ A.card := by
    refine sum_le_sum fun A hA => ?_
    rw [mul_pow,mul_comm (z ^ A.card)]
    exact mul_le_mul_of_nonneg_right (spread A (mem_erase.mp hA).2
      (mem_erase.mp hA).1) (pow_nonneg hz _)
  have zero : f ∅ = ∑ j, w j := by simp [f]
  rw [zero]
  simp only [card_empty,pow_zero] at small
  linarith

/-- The moment of each normalized term is one. Its joint moments with
other terms are bounded in weighted sum by rowBound. A Boolean test F
covering every term has mass at least the selected positive mass. -/
theorem dominate (w : I → ℝ) (p : X → ℝ) (V : I → X → ℝ) (F : X → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hp : ∀ x, 0 ≤ p x)
    (bit : ∀ x, F x = 0 ∨ F x = 1)
    (cover : ∀ i x, F x = 0 → V i x = 0)
    (norm : ∀ i, (∑ x, p x * V i x) = 1)
    (rows : ∀ i, (∑ j, w j * ∑ x, p x * V i x * V j x) ≤ 1) :
    (∑ i, w i) ≤ ∑ x, p x * F x := by
  let W (x : X) := ∑ j, w j * V j x
  have first : (∑ x, p x * W x) = ∑ i, w i := by
    unfold W
    simp only [mul_sum]
    rw [sum_comm]
    refine sum_congr rfl fun i _ => ?_
    simp_rw [mul_left_comm (p _) (w i)]
    rw [← mul_sum,norm,mul_one]
  have cross (i : I) : (∑ x, p x * V i x * W x) ≤ 1 := by
    apply le_trans _ (rows i)
    unfold W
    simp only [mul_sum]
    rw [sum_comm]
    exact le_of_eq (sum_congr rfl fun j _ =>
      sum_congr rfl fun x _ => mul_left_comm _ _ _)
  have second : (∑ x, p x * W x * W x) ≤ ∑ i, w i := by
    calc
      _ = ∑ i, w i * ∑ x, p x * V i x * W x := by
        simp only [mul_sum]
        rw [sum_comm (s := (univ : Finset I))]
        refine sum_congr rfl fun x _ => ?_
        unfold W
        rw [mul_sum]
        refine sum_congr rfl fun i _ => ?_
        ring
      _ ≤ ∑ i, w i := sum_le_sum fun i _ => mul_le_of_le_one_right (hw i) (cross i)
  have le : (∑ x, 2 * (p x * W x)) ≤ ∑ x, (p x * W x * W x + p x * F x) := by
    refine sum_le_sum fun x _ => ?_
    rcases bit x with h | h
    · have zero : W x = 0 := by simp [W, fun i => cover i x h]
      simp [zero,h]
    · rw [h]
      nlinarith [mul_nonneg (hp x) (sq_nonneg (W x - 1))]
  rw [← mul_sum, first, sum_add_distrib] at le
  linarith

variable {m : ℕ}

def tail (p : Fin (m+1) → ℝ) (e i : ℕ) :=
  ∑ j, if i < j.val + e then p j else 0

def mean (p : Fin (m+1) → ℝ) := ∑ j, p j * j.val

private theorem tails (p : Fin (m+1) → ℝ) (norm : ∑ j, p j = 1)
    (e l : ℕ) (bound : m + e ≤ l) :
    (∑ i ∈ range l, tail p e i) = mean p + e := by
  unfold tail
  rw [sum_comm]
  calc
    _ = ∑ j, (p j * j.val + p j * (e:ℝ)) := by
      refine sum_congr rfl fun j _ => ?_
      have sets : (range l).filter (· < j.val + e) = range (j.val+e) := by
        ext k
        simp
        omega
      rw [← sum_filter,sets,sum_const,card_range,nsmul_eq_mul,Nat.cast_add]
      ring
    _ = mean p + e := by rw [sum_add_distrib,← sum_mul,norm,one_mul]; rfl

/-- Positive comparison errors on every clipped interval of e consecutive
weights force the mean weight on the no side to increase. -/
theorem advance (p q : Fin (m+1) → ℝ) (e : ℕ) (η : ℝ)
    (hp : ∑ j, p j = 1) (hq : ∑ j, q j = 1)
    (clips : ∀ i < m + e, tail p e i ≤ tail q 0 i + η) :
    e - ((m:ℝ)+e)*η ≤ mean q - mean p := by
  have le := sum_le_sum (s := range (m+e)) fun i hi => clips i (mem_range.mp hi)
  rw [tails p hp e _ le_rfl,sum_add_distrib,tails q hq 0 _ (by omega),
    sum_const, card_range,nsmul_eq_mul,Nat.cast_add,Nat.cast_zero] at le
  linarith

/-- Every designated link costs at least D. Other links can lose at most E. -/
theorem capacity {t : ℕ} (v : ℕ → ℝ) (tags : Finset ℕ) (D E M : ℝ)
    (sub : tags ⊆ range t) (cap : v t - v 0 ≤ M)
    (step : ∀ i < t, if i ∈ tags then D ≤ v (i+1) - v i else -E ≤ v (i+1) - v i) :
    tags.card * D ≤ M + ((t:ℝ) - tags.card) * E := by
  have le : ∑ i ∈ range t, ((if i ∈ tags then D+E else 0) - E) ≤
      ∑ i ∈ range t, (v (i+1) - v i) := by
    refine sum_le_sum fun i hi => ?_
    have h := step i (mem_range.mp hi)
    by_cases htag : i ∈ tags <;> simp [htag] at h ⊢ <;> exact h
  have eq : (range t).filter (· ∈ tags) = tags := by
    ext i
    simp only [mem_filter]
    exact and_iff_right_of_imp fun h => sub h
  rw [sum_sub_distrib,← sum_filter,eq,sum_const,sum_const,card_range,
      nsmul_eq_mul,nsmul_eq_mul,sum_range_sub] at le
  nlinarith

#print axioms rowBound
#print axioms dominate
#print axioms advance
#print axioms capacity

end Drift
end
