import Mathlib.Data.Fintype.Perm
import Mathlib.GroupTheory.Perm.Finite
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

/-! The finite step from charges on independent sets to (4).
    No bound on the degree and no assumption on how a graph is generated. -/
namespace PairReads
open Finset Equiv

variable {ι : Type} [Fintype ι] [LinearOrder ι]

/-- Each member of a closed neighborhood receives the same total weight
    as its earliest vertex, when summed over all orders. -/
theorem firstMass (S : Finset ι) (i : ι) (hi : i ∈ S) (w : ℝ) :
    (∑ σ : Perm ι, if ∀ k ∈ S, σ i ≤ σ k then w else 0)
      = (Fintype.card (Perm ι) : ℝ) * (w / S.card) := by
  let a (j : ι) (σ : Perm ι) := if ∀ k ∈ S, σ j ≤ σ k then w else 0
  have equal (j) (hj : j ∈ S) : (∑ σ, a i σ) = ∑ σ, a j σ := by
    have stay (k) (hk : k ∈ S) : Equiv.swap i j k ∈ S := by
      by_cases hk₁ : k = i
      · simpa [hk₁] using hj
      by_cases hk₂ : k = j
      · simpa [hk₂] using hi
      rwa [Equiv.swap_apply_of_ne_of_ne hk₁ hk₂]
    apply Fintype.sum_equiv (Equiv.mulRight (Equiv.swap i j))
    intro σ
    change a i σ = a j (σ * Equiv.swap i j)
    simp only [a, Perm.mul_apply, Equiv.swap_apply_right]
    have iff : (∀ k ∈ S, σ i ≤ σ k) ↔ ∀ k ∈ S, σ i ≤ σ (Equiv.swap i j k) := by
      constructor
      · exact fun h k hk => h _ (stay k hk)
      intro h k hk
      simpa using h _ (stay k hk)
    simp only [iff]
  have unique (σ : Perm ι) : (∑ j ∈ S, a j σ) = w := by
    obtain ⟨k, hk, low⟩ := S.exists_min_image σ ⟨i, hi⟩
    rw [sum_eq_single k]
    · exact if_pos low
    · intro j hj ne
      exact if_neg (fun also => ne (σ.injective (le_antisymm (also k hk) (low j hj))))
    · exact fun h => (h hk).elim
  have size : 0 < (S.card : ℝ) := by
    exact_mod_cast card_pos.mpr (show S.Nonempty from ⟨i, hi⟩)
  change (∑ σ, a i σ) = _
  rw [← mul_div_assoc, eq_div_iff size.ne', mul_comm]
  calc
    _ = ∑ _j ∈ S, ∑ σ, a i σ := by rw [sum_const, nsmul_eq_mul]
    _ = ∑ j ∈ S, ∑ σ, a j σ := sum_congr rfl equal
    _ = _ := by rw [sum_comm]; simp only [unique, sum_const, card_univ, nsmul_eq_mul]

/-- Apply this to each transcript with vertex charge g and independent-set
    budget K. Neighborhoods contain their centers. -/
theorem independentCharge (N : ι → Finset ι) (self : ∀ i, i ∈ N i)
    (symm : ∀ i j, j ∈ N i → i ∈ N j) (g : ι → ℝ) (K : ℝ)
    (budget : ∀ S : Finset ι, (∀ i ∈ S, ∀ j ∈ S, j ∈ N i → i = j) →
      ∑ i ∈ S, g i ≤ K) :
    ∑ i, g i / (N i).card ≤ K := by
  have one (σ : Perm ι) :
      (∑ i, if ∀ k ∈ N i, σ i ≤ σ k then g i else 0) ≤ K := by
    rw [← sum_filter]
    apply budget
    intro i hi j hj hit
    exact σ.injective (le_antisymm ((mem_filter.mp hi).2 j hit)
      ((mem_filter.mp hj).2 i (symm i j hit)))
  have both := sum_le_sum (s := univ) (fun σ _ => one σ)
  rw [sum_comm, sum_const, card_univ, nsmul_eq_mul] at both
  have pos : 0 < (Fintype.card (Perm ι) : ℝ) := by exact_mod_cast Fintype.card_pos
  apply le_of_mul_le_mul_left _ pos
  rw [mul_sum]
  refine le_trans (le_of_eq (sum_congr rfl ?_)) both
  exact fun i _ => (firstMass (N i) i (self i) (g i)).symm

/-- Minimum number of distinguishing edges per complete round, anchor included. -/
theorem cut (b s : ℕ) (lo : 1 ≤ s) (hi : s ≤ b) :
    b ≤ s * (b + 1 - s) := by
  have h : (b : ℤ) + 1 - s = (↑(b + 1 - s : ℕ) : ℤ) := by omega
  have e : (b : ℤ) ≤ (s : ℤ) * ((b : ℤ) + 1 - s) := by
    nlinarith [mul_nonneg (show (0 : ℤ) ≤ s - 1 by omega)
      (show (0 : ℤ) ≤ (b : ℤ) - s by omega)]
  rw [h] at e
  exact_mod_cast e


open Real

/-- The two Jensen steps in (4)–(5) as one finite implication.
    Take u = absolute signed score times log 3 and y = 1 + degree,
    with the distribution over a uniform position and the experiment. -/
theorem extract {Ω : Type} (s : Finset Ω) (w u y : Ω → ℝ) (A D : ℝ)
    (ha : 0 < A) (hd : 0 < D) (hw : ∀ z ∈ s, 0 ≤ w z)
    (hy : ∀ z ∈ s, 0 < y z) (mass : ∑ z ∈ s, w z = 1)
    (budget : ∑ z ∈ s, w z * (exp (-u z) / y z) ≤ A)
    (degrees : ∑ z ∈ s, w z * y z ≤ D) :
    -log A - log D ≤ ∑ z ∈ s, w z * u z := by
  have tan (x a : ℝ) (hx : 0 < x) (ha' : 0 < a) :
      log x - log a ≤ x / a - 1 := by
    rw [← log_div hx.ne' ha'.ne']
    exact log_le_sub_one_of_pos (div_pos hx ha')
  have point (z) (hz : z ∈ s) :
      w z * (-log A - log D) ≤ w z * u z +
        (w z * (exp (-u z) / y z) / A - w z) + (w z * y z / D - w z) := by
    have a := tan _ A (div_pos (exp_pos (-u z)) (hy z hz)) ha
    rw [log_div (exp_pos _).ne' (hy z hz).ne', log_exp] at a
    have h := mul_le_mul_of_nonneg_left (add_le_add a (tan _ D (hy z hz) hd)) (hw z hz)
    simp only [div_eq_mul_inv] at h ⊢
    linarith only [h]
  have agg := sum_le_sum point
  rw [← sum_mul, mass, one_mul, sum_add_distrib, sum_add_distrib,
    sum_sub_distrib, sum_sub_distrib, mass] at agg
  simp_rw [div_eq_mul_inv _ A, div_eq_mul_inv _ D] at agg
  rw [← sum_mul, ← sum_mul, ← div_eq_mul_inv _ A, ← div_eq_mul_inv _ D] at agg
  linarith only [agg, (div_le_one ha).mpr budget, (div_le_one hd).mpr degrees]

#print axioms firstMass
#print axioms independentCharge
#print axioms cut
#print axioms extract
end PairReads
