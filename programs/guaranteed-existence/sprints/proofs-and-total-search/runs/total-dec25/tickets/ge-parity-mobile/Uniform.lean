import Mathlib.LinearAlgebra.Matrix.GeneralLinearGroup.Card
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Quotient.Basic
import Mathlib.Algebra.Field.ZMod
import Mathlib.LinearAlgebra.FreeModule.Finite.Matrix
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.GCongr

/-! Averages of finite binary linear maps restrict uniformly. The
probability that a square map is invertible is uniformly bounded below. -/
namespace Mobile
open Module Finset
open scoped Classical
noncomputable section
attribute [local instance] Fintype.ofFinite

abbrev K := ZMod 2
abbrev Vec (j : ℕ) := Fin j → K
abbrev Maps (V : Type) [AddCommGroup V] [Module K V] (j : ℕ) := V →ₗ[K] Vec j

instance maps_finite (V : Type) [AddCommGroup V] [Module K V] [Finite V] (j : ℕ) :
    Finite (Maps V j) :=
  Finite.of_injective (fun f : Maps V j => (f : V → Vec j)) (fun _ _ e => LinearMap.ext (congrFun e))

def avg {X : Type} [Finite X] (f : X → ℝ) : ℝ :=
  (∑ x, f x) / (Fintype.card X : ℝ)

theorem push {X Y : Type} [AddCommGroup X] [Finite X] [AddCommGroup Y] [Finite Y]
    (p : X →+ Y) (onto : Function.Surjective p) (f : Y → ℝ) :
    avg (fun x => f (p x)) = avg f := by
  have e (y : Y) : (∑ x, f (p x + y)) = ∑ x, f (p x) := by
    obtain ⟨a,rfl⟩ := onto y
    simpa only [Equiv.coe_addRight,Function.comp_apply,map_add] using
      Equiv.sum_comp (Equiv.addRight a) (f ∘ p)
  have h (x : X) : (∑ y, f (p x + y)) = ∑ y, f y := Equiv.sum_comp (Equiv.addLeft (p x)) f
  have eq : (∑ y, ∑ x, f (p x + y)) = ∑ x, ∑ y, f (p x + y) := sum_comm
  simp only [e,h,sum_const,card_univ,nsmul_eq_mul] at eq
  unfold avg
  apply (div_eq_div_iff (by positivity) (by positivity)).mpr
  simpa only [mul_comm] using eq

variable {V W : Type} [AddCommGroup V] [Module K V] [Finite V]
    [AddCommGroup W] [Module K W] [Finite W]

theorem restriction (i : W →ₗ[K] V) (hi : Function.Injective i) {j : ℕ}
    (f : Maps W j → ℝ) : avg (fun p : Maps V j => f (p.comp i)) = avg f := by
  let r : Maps V j →+ Maps W j :=
    ⟨⟨fun p => p.comp i,rfl⟩,fun _ _ => rfl⟩
  obtain ⟨l,hl⟩ := i.exists_leftInverse_of_injective (LinearMap.ker_eq_bot.mpr hi)
  have onto : Function.Surjective r := by
    intro p
    exact ⟨p.comp l,show (p.comp l).comp i = p by rw [LinearMap.comp_assoc,hl,LinearMap.comp_id]⟩
  exact push r onto f

theorem maps_card (V : Type) [AddCommGroup V] [Module K V] [Finite V] (j : ℕ) :
    Fintype.card (Maps V j) = 2^(finrank K V * j) := by
  rw [Module.card_eq_pow_finrank (K := K),Module.finrank_linearMap K K,
    Module.finrank_fintype_fun_eq_card,Fintype.card_fin]
  simp [K,ZMod.card]

def rho (j : ℕ) : ℝ :=
  avg fun p : Maps (Vec j) j => if Function.Bijective p then 1 else 0

def units (j : ℕ) : {p : Maps (Vec j) j // Function.Bijective p} ≃ (Vec j ≃ₗ[K] Vec j) where
  toFun p := LinearEquiv.ofBijective p.1 p.2
  invFun e := ⟨e.toLinearMap,e.bijective⟩
  left_inv _ := rfl
  right_inv _ := by ext; rfl

theorem rho_formula (j : ℕ) :
    rho j = ∏ i ∈ range j, (1 - (1/2 : ℝ)^(i+1)) := by
  let e := Matrix.GeneralLinearGroup.toLin.trans
    (LinearMap.GeneralLinearGroup.generalLinearEquiv K (Vec j))
  have c := Nat.card_congr ((units j).trans e.toEquiv.symm)
  rw [Matrix.card_GL_field,Nat.card_eq_fintype_card] at c
  have h : (∑ p : Maps (Vec j) j, if Function.Bijective p then (1:ℝ) else 0) =
      Fintype.card {p : Maps (Vec j) j // Function.Bijective p} := by
    rw [← sum_filter]
    simp [Fintype.card_subtype]
  unfold rho avg
  rw [h,c,maps_card,Module.finrank_fintype_fun_eq_card,Fintype.card_fin]
  have field : Fintype.card K = 2 := ZMod.card _
  rw [field,← Finset.prod_range (fun i : ℕ => 2^j - (2:ℕ)^i)]
  have denom : ((2^(j*j) : ℕ) : ℝ) = ∏ _i ∈ range j, (2:ℝ)^j := by
    simp [pow_mul]
  rw [denom,Nat.cast_prod,← Finset.prod_div_distrib,
    ← prod_range_reflect (fun i => 1 - (1/2:ℝ)^(i+1)) j]
  apply prod_congr rfl
  intro i hi
  have lt := mem_range.mp hi
  rw [Nat.cast_sub (Nat.pow_le_pow_right (by decide) lt.le), Nat.cast_pow,Nat.cast_pow]
  norm_num
  rw [show j-1-i+1 = j-i by omega,one_div,inv_pow]
  have h : (2:ℝ)^j = 2^i*2^(j-i) := by rw [← pow_add, Nat.add_sub_of_le lt.le]
  rw [h]
  field_simp
  ring

theorem rho_lower (n : ℕ) : 1/4 ≤ rho n := by
  have h (j : ℕ) : (1:ℝ)/4+(1/2)^(j+2) ≤ rho (j+1) := by
    induction j with
    | zero => norm_num [rho_formula]
    | succ j ih =>
      rw [rho_formula,prod_range_succ,← rho_formula]
      have hi : (1/2:ℝ)^(j+2) ≤ 1/4 := by
        calc
          _ ≤ (1/2:ℝ)^2 := pow_le_pow_of_le_one (by norm_num) (by norm_num) (by omega)
          _ = _ := by norm_num
      have lo : (0:ℝ) ≤ (1/2)^(j+2) := by positivity
      rw [show j.succ+2 = j+2+1 by omega,pow_succ _ (j+2)]
      exact le_trans (by nlinarith) (mul_le_mul_of_nonneg_right ih (by linarith))
  cases n with
  | zero => norm_num [rho_formula]
  | succ j => exact le_trans (le_add_of_nonneg_right (by positivity)) (h j)

#print axioms Mobile.restriction
#print axioms Mobile.rho_lower
end
end Mobile
