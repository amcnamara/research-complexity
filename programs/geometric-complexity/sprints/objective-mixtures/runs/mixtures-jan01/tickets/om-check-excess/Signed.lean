import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.Data.Real.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Accounting for incomplete spans during signed identification.
The bounds below are deterministic, applied to conditional averages
with all earlier signs and coordinates fixed. -/
namespace ExcessReview
open Module Finset
variable {I K W : Type*} [Fintype I] [AddCommGroup K] [Module ℝ K]
  [FiniteDimensional ℝ K] [AddCommGroup W] [Module ℝ W]

theorem total_rank (A : I → K →ₗ[ℝ] W) :
    finrank ℝ K ≤ (∑ i, finrank ℝ (LinearMap.range (A i))) +
      finrank ℝ (⨅ i, LinearMap.ker (A i) : Submodule ℝ K) := by
  let T := LinearMap.pi fun i => (A i).rangeRestrict
  have h := (LinearMap.range T).finrank_le
  rw [Module.finrank_pi_fintype] at h
  have k : LinearMap.ker T = ⨅ i, LinearMap.ker (A i) := by
    unfold T
    simp only [LinearMap.ker_pi, LinearMap.ker_rangeRestrict]
  have e := T.finrank_range_add_finrank_ker
  rw [k] at e
  omega

/-- For 2r equiprobable choices, common nullity at most r*d
pays just d/2 in the conditional mean, including defective spans. -/
theorem surviving (A : I → K →ₗ[ℝ] W) (r d : ℕ)
    (size : Fintype.card I = 2*r) (hr : 0 < r)
    (cost : finrank ℝ (⨅ i, LinearMap.ker (A i) : Submodule ℝ K) ≤ r*d) :
    (∑ i, (finrank ℝ (LinearMap.ker (A i)) : ℝ)) / (2*r) ≤
      (1 - 1 / (2*(r : ℝ))) * finrank ℝ K + d/2 := by
  have h := total_rank A
  have e : ∑ i, finrank ℝ (LinearMap.range (A i)) +
      ∑ i, finrank ℝ (LinearMap.ker (A i)) = 2*r*finrank ℝ K := by
    rw [← sum_add_distrib]
    simp only [LinearMap.finrank_range_add_finrank_ker, sum_const, card_univ,
      size, smul_eq_mul]
  have n : finrank ℝ K + ∑ i, finrank ℝ (LinearMap.ker (A i)) ≤
      2*r*finrank ℝ K + r*d := by omega
  have n' : (finrank ℝ K : ℝ) + ∑ i, (finrank ℝ (LinearMap.ker (A i)) : ℝ) ≤
      2*r*finrank ℝ K + (r : ℝ)*d := by exact_mod_cast n
  have hr' : (0 : ℝ) < r := by exact_mod_cast hr
  rw [div_le_iff₀ (by positivity)]
  have eq : (1 - 1 / (2*(r : ℝ))) * (2*r) = 2*r-1 := by
    rw [sub_mul, one_mul, div_mul_cancel₀ _ (by positivity)]
  linarith only [n', congrArg (fun x : ℝ => x * finrank ℝ K) eq]

omit [FiniteDimensional ℝ K] in
/-- Opposite sign equations can have arbitrary common earlier terms.
If a form survives all signs, its rows are invisible to the tested span. -/
theorem invisible {X J : Type*} [Fintype J] [AddCommGroup X] [Module ℝ X]
    [FiniteDimensional ℝ X] (A : J × Bool → K →ₗ[ℝ] W)
    (B : K →ₗ[ℝ] (J → X)) (G : X →ₗ[ℝ] W) (inj : Function.Injective B)
    (diff : ∀ b j, A (j,true) b - A (j,false) b = (2 : ℝ) • G (B b j)) :
    finrank ℝ (⨅ i, LinearMap.ker (A i) : Submodule ℝ K) ≤
      Fintype.card J * finrank ℝ (LinearMap.ker G) := by
  let C : Submodule ℝ K := ⨅ i, LinearMap.ker (A i)
  have h (b : C) (j : J) : B b.val j ∈ LinearMap.ker G := by
    have a (i : J × Bool) := LinearMap.mem_ker.mp
      ((Submodule.mem_iInf (fun l => LinearMap.ker (A l))).mp b.property i)
    have k := diff b.val j
    rw [a, a, sub_zero] at k
    exact LinearMap.mem_ker.mpr ((smul_eq_zero.mp k.symm).resolve_left (by norm_num))
  let F : C →ₗ[ℝ] (J → LinearMap.ker G) :=
    { toFun := fun b j => ⟨B b.val j,h b j⟩
      map_add' := by intros; ext; simp
      map_smul' := by intros; ext; simp }
  have hf : Function.Injective F := by
    intro x y eq
    apply Subtype.ext
    apply inj
    exact funext fun j => congrArg Subtype.val (congrFun eq j)
  have v := LinearMap.finrank_le_finrank_of_injective hf
  simpa only [finrank_pi_fintype,sum_const,card_univ,smul_eq_mul] using v

#print axioms invisible

/-- A repeated mean bound permits losses correlated across steps. -/
theorem iterate_bound (f : ℕ → ℝ) (ρ b c : ℝ) (L : ℕ)
    (hρ : 0 ≤ ρ) (h1 : ρ ≤ 1) (hc : 0 ≤ c) (init : f 0 ≤ b)
    (step : ∀ i < L, f (i+1) ≤ ρ * f i + c) :
    f L ≤ b * ρ^L + L*c := by
  induction L with
  | zero => simpa
  | succ n ih =>
    have h := ih fun i hi => step i (by omega)
    have h' := mul_le_mul_of_nonneg_left h hρ
    have h'' := mul_le_mul_of_nonneg_right h1 (show 0 ≤ (n : ℝ)*c by positivity)
    rw [pow_succ, Nat.cast_succ]
    linarith [step n (by omega)]

theorem decay (r N : ℝ) (L : ℕ) (hr : 1 ≤ r) (hn : 0 < N)
    (len : 2*r*Real.log (4*N^3) ≤ L) :
    (1 - 1 / (2*r))^L ≤ 1 / (4*N^3) := by
  have hp : 0 < 2*r := by linarith
  have h0 : 0 ≤ 1 - 1 / (2*r) := sub_nonneg.mpr ((div_le_iff₀ hp).mpr (by linarith))
  have h1 : 1 - 1 / (2*r) ≤ Real.exp (-(1/(2*r))) := by
    linarith [Real.add_one_le_exp (-(1/(2*r)))]
  have h2 : (L : ℝ)*(-(1/(2*r))) ≤ -Real.log (4*N^3) := by
    rw [mul_neg,neg_le_neg_iff,← mul_div_assoc,mul_one,le_div_iff₀ hp]
    linarith
  calc
    _ ≤ Real.exp (-(1/(2*r)))^L := pow_le_pow_left₀ h0 h1 L
    _ ≤ Real.exp (-Real.log (4*N^3)) := by
      rw [← Real.exp_nat_mul]
      exact Real.exp_le_exp.mpr h2
    _ = _ := by rw [Real.exp_neg,Real.exp_log (by positivity), one_div]

theorem room_for_signs (r N : ℝ) (L : ℕ) (hr : 1 ≤ r) (hn : 2 ≤ N)
    (rN : r ≤ N) (lN : (L : ℝ) ≤ N)
    (len : 2*r*Real.log (4*N^3) ≤ L) :
    (r^2 + L*r/2 + 2*r)*(1 - 1 / (2*r))^L < 1 := by
  have hn' : 0 < N := by linarith
  have hr' : 0 < r := by linarith
  have h := mul_le_mul_of_nonneg_left (decay r N L hr hn' len)
    (show 0 ≤ r^2 + L*r/2 + 2*r by positivity)
  apply lt_of_le_of_lt h
  rw [← mul_div_assoc, mul_one, div_lt_iff₀ (by positivity)]
  have sq := mul_le_mul rN rN hr'.le hn'.le
  have lr := mul_le_mul lN rN hr'.le hn'.le
  nlinarith [mul_le_mul_of_nonneg_right hn (sq_nonneg N)]

#print axioms total_rank
#print axioms surviving
#print axioms iterate_bound
#print axioms decay
#print axioms room_for_signs

end ExcessReview
