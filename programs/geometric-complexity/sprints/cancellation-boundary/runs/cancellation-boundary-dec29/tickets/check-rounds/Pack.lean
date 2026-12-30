import Mathlib.LinearAlgebra.LinearIndependent.Lemmas
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! The independent sums test uses an atom bound after conditioning,
a union bound with slack, and independence in a succession of kernels. -/

namespace PackCheck
open Finset
variable {I V : Type} [Fintype I] [DecidableEq I] [AddCommGroup V] [Module ℝ V]

noncomputable def bit (b : Bool) : ℝ := if b then 1 else 0

omit [DecidableEq I] in
theorem unique (z : I → V) (ind : LinearIndependent ℝ z) (x y : I → Bool)
    (h : ∑ i, bit (x i) • z i = ∑ i, bit (y i) • z i) : x = y := by
  have e : ∑ i, (bit (x i) - bit (y i)) • z i = 0 := by
    simp only [sub_smul, sum_sub_distrib,h,sub_self]
  funext i
  have eq := sub_eq_zero.mp ((Fintype.linearIndependent_iff.mp ind) _ e i)
  cases a : x i <;> cases b : y i <;> simp [a,b,bit] at eq ⊢

/-- z is the independent list after quotienting. All other bits are
conditioned on, and all their contributions enter the arbitrary target v. -/
theorem atom (z : I → V) (ind : LinearIndependent ℝ z) (p : ℝ)
    (hp : 0 ≤ p) (half : p ≤ 1/2) (v : V) [DecidableEq V] :
    (∑ x : I → Bool, if ∑ i, bit (x i) • z i = v
      then ∏ i, (if x i then p else 1-p) else 0) ≤ (1-p)^Fintype.card I := by
  by_cases h : ∃ y : I → Bool, ∑ i, bit (y i) • z i = v
  · obtain ⟨y,hy⟩ := h
    rw [sum_eq_single y]
    · rw [if_pos hy]
      calc
        _ ≤ ∏ _ : I, (1-p) := by
          apply prod_le_prod
          · intro i _
            split <;> linarith
          · intro i _
            split <;> linarith
        _ = _ := by simp
    · intro x _ hxy
      exact if_neg (fun e => hxy (unique z ind x y (e.trans hy.symm)))
    · simp
  · push_neg at h
    simpa [h] using pow_nonneg (show 0 ≤ 1-p by linarith) (Fintype.card I)

theorem unionBudget (t L : ℕ) (ht : 1 ≤ t) (hL : 8*t ≤ 2^L) :
    (1:ℝ)/4 + t*Real.exp (-(32*L)) + 8*t*Real.exp (-(4*L)) < 1 := by
  have t1 : (1 : ℝ) ≤ t := by exact_mod_cast ht
  have s : (8 : ℝ)*t ≤ 2^L := by exact_mod_cast hL
  have big : 8*(t:ℝ) ≤ Real.exp L := by
    rw [← mul_one (L:ℝ), Real.exp_nat_mul]
    exact s.trans (pow_le_pow_left₀ (by norm_num) (by linarith [Real.add_one_le_exp 1]) _)
  have ub : 16*(t:ℝ) ≤ Real.exp (4*L) := calc
    _ ≤ (8*(t:ℝ))^2 := by nlinarith
    _ ≤ (Real.exp L)^2 := pow_le_pow_left₀ (by positivity) big _
    _ = Real.exp (L+L) := by rw [Real.exp_add,sq]
    _ ≤ Real.exp (4*L) := Real.exp_le_exp.mpr (by linarith [Nat.cast_nonneg (α := ℝ) L])
  have hh : (t:ℝ)*Real.exp (-(4*L)) ≤ 1/16 := by
    rw [Real.exp_neg,← div_eq_mul_inv]
    exact (div_le_iff₀ (Real.exp_pos _)).mpr (by linarith)
  have le := Real.exp_le_exp.mpr
    (show -(32*(L:ℝ)) ≤ -(4*(L:ℝ)) by linarith [Nat.cast_nonneg (α := ℝ) L])
  linarith [mul_le_mul_of_nonneg_left le (Nat.cast_nonneg t)]

/-- Apply to the edge rank and separately to each previously selected
column rank starting at its creation time. -/
theorem survival (q : ℕ → ℝ) (n : ℕ) (p loss : ℝ) (hp : 0 ≤ p) (cap : 8*p ≤ 1)
    (hl : 0 ≤ loss) (hq : 0 ≤ q 0)
    (step : ∀ i < n, (1-8*p)*q i - loss ≤ q (i+1)) :
    (1-8*p*n)*q 0 - n*loss ≤ q n := by
  induction n with
  | zero => simp
  | succ k ih =>
    have hk := ih (fun i h => step i (by omega))
    have m := mul_le_mul_of_nonneg_left hk (show 0 ≤ 1-8*p by linarith)
    have base : (1-8*p*k)*q 0 - k*loss ≤ q 0 := by
      nlinarith [mul_nonneg (mul_nonneg hp (Nat.cast_nonneg k)) hq,
        mul_nonneg (Nat.cast_nonneg k) hl]
    push_cast
    linarith [mul_le_mul_of_nonneg_left base hp, step k (by omega)]

/-- Old readings can be restored exactly, and every new reading adjusted
on their common kernel. This gives simultaneous surjectivity. -/
theorem append {A B : Type} [AddCommGroup A] [Module ℝ A] [AddCommGroup B] [Module ℝ B]
    (old : V →ₗ[ℝ] A) (next : V →ₗ[ℝ] B)
    (full : Function.Surjective old)
    (new : Function.Surjective (next.comp (LinearMap.ker old).subtype)) :
    Function.Surjective (old.prod next) := by
  rintro ⟨a,b⟩
  obtain ⟨x,hx⟩ := full a
  obtain ⟨y,hy⟩ := new (b - next x)
  change next y.val = b - next x at hy
  have hz : old y.val = 0 := y.property
  exact ⟨x+y.val, by simp [hx,hy,hz]⟩

#print axioms unique
#print axioms atom
#print axioms unionBudget
#print axioms survival
#print axioms append

end PackCheck
