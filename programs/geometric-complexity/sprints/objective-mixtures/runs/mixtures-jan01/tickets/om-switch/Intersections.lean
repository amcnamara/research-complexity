import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ConeIntersections
open Finset

/-- The two graph projections are transverse. -/
theorem shift {V : Type} [AddCommGroup V] [Module ℝ V] (P : V →ₗ[ℝ] V)
    {m d j : ℕ} (hP : ∀ v, (P^m) v = -v) (hd : d * j = m)
    {v : V} (h : (P^d) v = v) : v = 0 := by
  have hh : ∀ k : ℕ, ((P^d)^k) v = v := by
    intro k
    induction k with
    | zero => simp
    | succ k ih => rw [pow_succ, Module.End.mul_apply, h, ih]
  have e := hh j
  rw [← pow_mul, hd, hP] at e
  have hv : (2 : ℝ) • v = 0 := by
    rw [two_smul, ← neg_eq_iff_add_eq_zero]
    exact e
  exact (smul_eq_zero.mp hv).resolve_left (by norm_num)

/-- A fixed index may occur in every certificate. Its contribution to the
    second moment counts every ordered pair, including the diagonal. -/
theorem overlap {t n : ℕ} (f : Fin t → Fin n → ℝ) (k : ℝ)
    (tot : ∀ j, ∑ i, f j i = k) (charges : Fin t → Fin t → ℝ)
    (pay : ∀ j l, ∑ i, f j i * f l i ≤ charges j l) :
    ((t : ℝ) * k)^2 ≤ n * ∑ j, ∑ l, charges j l := by
  let r := fun i => ∑ j, f j i
  have a : (t : ℝ) * k = ∑ i, r i := by
    unfold r
    rw [sum_comm]
    simp [tot]
  rw [a]
  have h : (∑ i, r i)^2 ≤ (n : ℝ) * ∑ i, r i^2 := by
    simpa using sq_sum_le_card_mul_sum_sq (s := univ) (f := r)
  apply h.trans
  apply mul_le_mul_of_nonneg_left _ (Nat.cast_nonneg n)
  calc
    ∑ i, r i^2 = ∑ j, ∑ l, ∑ i, f j i * f l i := by
      simp only [r, sq, sum_mul, mul_sum]
      rw [sum_comm]
      apply sum_congr rfl
      intro j _
      rw [sum_comm]
      apply sum_congr rfl
      intro l _
      apply sum_congr rfl
      intro i _
      exact mul_comm _ _
    _ ≤ _ := sum_le_sum (fun j _ => sum_le_sum (fun l _ => pay j l))

open Module
/-- On the common rows A the entire rank is witnessed on K up to twice
    the codimension error. S is the sum of the two lifted graph spaces. -/
theorem common_rank {M C : Type} [AddCommGroup M] [Module ℝ M]
    [AddCommGroup C] [Module ℝ C] [FiniteDimensional ℝ M]
    (A : M →ₗ[ℝ] C) (K S : Submodule ℝ M)
    (hz : S ≤ LinearMap.ker A) (hd : Disjoint K S)
    {k e : ℕ} (hw : finrank ℝ M ≤ 2*k + finrank ℝ K)
    (hs : 2*k ≤ finrank ℝ S + 2*e) :
    finrank ℝ (LinearMap.range A) ≤ finrank ℝ (K.map A) + 2*e := by
  obtain ⟨T,hT⟩ := Submodule.exists_isCompl (K ⊔ S)
  have hdim := Submodule.finrank_sup_add_finrank_inf_eq K S
  rw [hd.eq_bot, finrank_bot, add_zero] at hdim
  have hdim' := Submodule.finrank_sup_add_finrank_inf_eq (K ⊔ S) T
  rw [hT.sup_eq_top, finrank_top, hT.inf_eq_bot, finrank_bot, add_zero] at hdim'
  have he : LinearMap.range A = K.map A ⊔ T.map A := by
    have h := congrArg (Submodule.map A) hT.sup_eq_top
    rw [Submodule.map_sup, Submodule.map_sup, LinearMap.le_ker_iff_map.mp hz,
        sup_bot_eq, Submodule.map_top] at h
    exact h.symm
  rw [he]
  have hb := Submodule.finrank_sup_add_finrank_inf_eq (K.map A) (T.map A)
  have ht := Submodule.finrank_map_le A T
  omega

#print axioms shift
#print axioms overlap
#print axioms common_rank
end ConeIntersections
