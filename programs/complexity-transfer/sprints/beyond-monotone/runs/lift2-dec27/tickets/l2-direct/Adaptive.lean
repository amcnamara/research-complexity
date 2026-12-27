import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-!
Adaptive rank tests. Work with rational masses. The path law, its reversal
and the two graph realizations are separate hand arguments.
-/
namespace Direct.Adaptive
open Finset

/-- Hits halve each summand. Relative mass at least 2δ on hits suffices.
This also applies to a traversal with the two signs reversed. -/
theorem one_step {ι : Type} (S : Finset ι) (mass : ι → ℚ)
    (hit : ι → Prop) [DecidablePred hit] (δ z : ℚ) (hz : 0 ≤ z)
    (enough : 2 * δ * (∑ i ∈ S, mass i) ≤
      ∑ i ∈ S, if hit i then mass i else 0) :
    (∑ i ∈ S, mass i * (if hit i then z/2 else z)) ≤
      (1-δ) * (∑ i ∈ S, mass i) * z := by
  have eq : (∑ i ∈ S, mass i * (if hit i then z/2 else z)) =
      (∑ i ∈ S, mass i) * z -
      (∑ i ∈ S, if hit i then mass i else 0) * (z/2) := by
    rw [sum_mul, sum_mul, ← sum_sub_distrib]
    refine sum_congr rfl ?_
    intro i _
    by_cases hh : hit i <;> simp only [hh, if_true, if_false] <;> ring
  rw [eq]
  linarith [mul_le_mul_of_nonneg_right enough hz]

/-- Persistence against the certificate implies one of the selected
partitions has accumulated fewer than g first-move hits. -/
theorem persistence {ι : Type} (S : Finset ι) (X : ι → ℕ) (g : ℕ)
    (low : ∃ i ∈ S, X i < g) :
    (1 : ℚ) ≤ ∑ i ∈ S, (2 : ℚ)^g / 2^(X i) := by
  obtain ⟨i, hi, h⟩ := low
  apply le_trans _ (single_le_sum (f := fun j => (2 : ℚ)^g / 2^(X j))
    (fun j _ => div_nonneg (pow_nonneg (show (0 : ℚ) ≤ 2 by norm_num) g)
      (pow_nonneg (show (0 : ℚ) ≤ 2 by norm_num) (X j))) hi)
  apply (le_div_iff₀ (by positivity : (0 : ℚ) < 2^(X i))).2
  rw [one_mul]
  exact pow_le_pow_right₀ (by norm_num) h.le

/-- A threshold T with Z(T) at most one leaves total expected lifetime at
most T+1/δ. Z is the sum of expected scaled moments, bad the survival
probability. Zero-extension beyond the remaining finite horizon is allowed. -/
theorem lifetime (Z bad : ℕ → ℚ) (δ : ℚ) (T P : ℕ)
    (pos : 0 < δ) (small : δ ≤ 1)
    (nn : ∀ i, 0 ≤ Z i) (unit : ∀ i, bad i ≤ 1)
    (bound : ∀ i, bad i ≤ Z i)
    (initial : Z 0 ≤ P)
    (step : ∀ i, Z (i+1) ≤ (1-δ) * Z i)
    (cutoff : (1-δ)^T * P ≤ 1) (L : ℕ) :
    δ * (∑ i ∈ range (T+L), bad i) ≤ δ*T + 1 := by
  have iterate : ∀ t, Z t ≤ (1-δ)^t * P := by
    intro t
    induction t with
    | zero => simpa using initial
    | succ t ih =>
      rw [pow_succ', mul_assoc]
      exact (step t).trans (mul_le_mul_of_nonneg_left ih (sub_nonneg.mpr small))
  have cut : Z T ≤ 1 := (iterate T).trans cutoff
  have first : (∑ i ∈ range T, bad i) ≤ (T : ℚ) := by
    calc
      _ ≤ ∑ _i ∈ range T, (1 : ℚ) := sum_le_sum fun i _ => unit i
      _ = _ := by simp
  have tail : δ * (∑ i ∈ range (T+L), bad i) + Z (T+L) ≤
      δ * (∑ i ∈ range T, bad i) + Z T := by
    induction L with
    | zero => simp
    | succ L ih =>
      rw [← Nat.add_assoc, sum_range_succ]
      linarith [step (T+L), mul_le_mul_of_nonneg_left (bound (T+L)) pos.le]
  linarith [nn (T+L), mul_le_mul_of_nonneg_left first pos.le]

/-- The final averaging step with the chain law represented by weights.
If every time on every chain were bad at some prefix, capacity would fail. -/
theorem agreement {Ω J A : Type} (paths : Finset Ω) (times : Finset J)
    (nodes : Finset A) (mass : Ω → ℚ) (bad : A → Ω → J → ℚ)
    (C : ℚ) (nn : ∀ w ∈ paths, 0 ≤ mass w)
    (prob : ∑ w ∈ paths, mass w = 1)
    (budget : ∀ a ∈ nodes, ∑ w ∈ paths, mass w * (∑ j ∈ times, bad a w j) ≤ C)
    (room : (nodes.card : ℚ) * C < times.card) :
    ∃ w ∈ paths, ∃ j ∈ times, (∑ a ∈ nodes, bad a w j) < 1 := by
  by_contra! h
  have exceed : (times.card : ℚ) ≤ (nodes.card : ℚ) * C := by
    calc
      _ = ∑ w ∈ paths, mass w * (∑ _j ∈ times, (1 : ℚ)) := by
        rw [← sum_mul, prob]; simp
      _ ≤ ∑ w ∈ paths, mass w * (∑ j ∈ times, ∑ a ∈ nodes, bad a w j) := by
        exact sum_le_sum fun w hw => mul_le_mul_of_nonneg_left
          (sum_le_sum fun j hj => h w hw j hj) (nn w hw)
      _ = ∑ a ∈ nodes, ∑ w ∈ paths, mass w * (∑ j ∈ times, bad a w j) := by
        rw [sum_comm (s := nodes)]
        apply sum_congr rfl
        intro w _
        rw [sum_comm, mul_sum]
      _ ≤ ∑ _a ∈ nodes, C := sum_le_sum budget
      _ = _ := by simp
  exact (not_le.mpr room) exceed

#print axioms one_step
#print axioms persistence
#print axioms lifetime
#print axioms agreement

end Direct.Adaptive
