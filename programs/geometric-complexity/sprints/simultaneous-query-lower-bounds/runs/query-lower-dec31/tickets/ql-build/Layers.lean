import Mathlib.LinearAlgebra.Lagrange
import Mathlib.Algebra.Polynomial.Expand
import Mathlib.RingTheory.Polynomial.Pochhammer
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

/- Finite binomial identity used in signs.md, (2). -/
namespace SignLayers
open Finset Polynomial
noncomputable section

/-- After taking the coefficient in (1-v²)^(N-t) (1-v)^(2t).
    Out-of-range lower indices give zero. -/
def layer (N t b : ℕ) : ℝ :=
  (-1 : ℝ)^b * ∑ l ∈ range (t+1), (-1 : ℝ)^l * ((2*t).choose (2*l) : ℝ) *
    (if l ≤ b then ((N-t).choose (b-l) : ℝ) else 0)

def middle (N b : ℕ) : ℝ := (-1 : ℝ)^b * N.choose b

theorem ratio {N b t l : ℕ} (hb : b ≤ N) (ht : t ≤ N) (hl : l ≤ t) :
    N.choose b * (b.descFactorial l * (N-b).descFactorial (t-l)) =
    (if l ≤ b then (N-t).choose (b-l) else 0) * N.descFactorial t := by
  by_cases h : l ≤ b
  · rw [if_pos h]
    by_cases u : b-l ≤ N-t
    · apply Nat.eq_of_mul_eq_mul_right (Nat.mul_pos
        (Nat.factorial_pos (b-l)) (Nat.factorial_pos (N-t-(b-l))))
      have hsub : N-t-(b-l) = N-b-(t-l) := by omega
      calc
        _ = N.choose b * ((b-l).factorial * b.descFactorial l) *
            ((N-b-(t-l)).factorial * (N-b).descFactorial (t-l)) := by
          rw [hsub]
          ac_rfl
        _ = N.factorial := by
          rw [Nat.factorial_mul_descFactorial h,
              Nat.factorial_mul_descFactorial (show t-l ≤ N-b by omega),
              Nat.choose_mul_factorial_mul_factorial hb]
        _ = (N-t).choose (b-l) * (b-l).factorial * (N-t-(b-l)).factorial *
            N.descFactorial t := by
          rw [Nat.choose_mul_factorial_mul_factorial u, Nat.factorial_mul_descFactorial ht]
        _ = _ := by ac_rfl
    · rw [Nat.choose_eq_zero_of_lt (show N-t < b-l by omega), Nat.descFactorial_of_lt
            (show N-b < t-l by omega), mul_zero, mul_zero, zero_mul]
  · rw [if_neg h, Nat.descFactorial_of_lt (show b < l by omega), zero_mul, zero_mul, mul_zero]

def poly (N t : ℕ) : ℝ[X] :=
  ∑ l ∈ range (t+1), C (((-1 : ℝ)^l * ((2*t).choose (2*l) : ℝ)) /
       (N.descFactorial t : ℝ)) *
    (descPochhammer ℝ l * (descPochhammer ℝ (t-l)).comp (C (N : ℝ) - X))

theorem deg (N t : ℕ) : (poly N t).natDegree ≤ t := by
  apply natDegree_sum_le_of_forall_le
  intro l hl
  have h : l ≤ t := Nat.lt_succ_iff.mp (mem_range.mp hl)
  apply le_trans natDegree_mul_le
  rw [natDegree_C, zero_add]
  apply le_trans natDegree_mul_le
  apply le_trans (Nat.add_le_add_left natDegree_comp_le _)
  rw [descPochhammer_natDegree, descPochhammer_natDegree]
  have ht : (C (N : ℝ) - X).natDegree ≤ 1 :=
    natDegree_sub_le _ _ |>.trans (by simp)
  exact (Nat.add_le_add_left (Nat.mul_le_mul_left _ ht) _).trans (by omega)

theorem normalize {N b t : ℕ} (hb : b ≤ N) (ht : t ≤ N) :
    middle N b * (poly N t).eval (b : ℝ) = layer N t b := by
  have nz : (N.descFactorial t : ℝ) ≠ 0 := by
    exact_mod_cast (mt Nat.descFactorial_eq_zero_iff_lt.mp (not_lt.mpr ht))
  unfold middle layer poly
  rw [eval_finset_sum, mul_assoc, mul_sum]
  congr 1
  apply sum_congr rfl
  intro l hl
  have eq := ratio hb ht (Nat.lt_succ_iff.mp (mem_range.mp hl))
  rw [eval_mul, eval_C, eval_mul, eval_comp, eval_sub, eval_C, eval_X,
      ← Nat.cast_sub hb, descPochhammer_eval_eq_descFactorial,
      descPochhammer_eval_eq_descFactorial]
  have cast : (N.choose b : ℝ) * ((b.descFactorial l : ℝ) *
      ((N-b).descFactorial (t-l) : ℝ)) =
      (if l ≤ b then ((N-t).choose (b-l) : ℝ) else 0) * (N.descFactorial t : ℝ) := by
    split <;> rename_i h <;> simp only [h, if_true, if_false] at eq <;> exact_mod_cast eq
  split_ifs at cast ⊢ <;> field_simp <;>
    linear_combination ((-1 : ℝ)^l * ((2*t).choose (2*l) : ℝ)) * cast

def node {r : ℕ} (i : Fin r) : ℕ := 2 * i.val + 1
def weight {r : ℕ} (i : Fin r) : ℝ :=
  (Lagrange.basis univ (fun j : Fin r => (node j : ℝ)) i).eval 0 / middle (2*r) (node i)

theorem commonWeights (r t : ℕ) (ht : t < r) :
    ∑ i : Fin r, weight i * layer (2*r) t (node i) = 1 := by
  have small : t ≤ 2*r := by omega
  have degree : (poly (2*r) t).degree < ((univ : Finset (Fin r)).card : WithBot ℕ) := by
    apply lt_of_le_of_lt degree_le_natDegree
    apply WithBot.coe_lt_coe.mpr
    rw [card_univ, Fintype.card_fin]
    exact lt_of_le_of_lt (deg _ _) ht
  have inj : Function.Injective (fun i : Fin r => (node i : ℝ)) := by
    intro i j h
    change (node i : ℝ) = (node j : ℝ) at h
    have g : node i = node j := by exact_mod_cast h
    unfold node at g
    exact Fin.ext (by omega)
  have center := normalize (Nat.zero_le (2*r)) small
  have at0 : (poly (2*r) t).eval 0 = 1 := by
    simp [middle, layer, sum_range_succ', Nat.not_succ_le_zero] at center
    exact center
  have ip := congrArg (fun p : ℝ[X] => p.eval 0)
    (Lagrange.eq_interpolate inj.injOn degree)
  simp only [at0, Lagrange.interpolate_apply, eval_finset_sum, eval_mul, eval_C] at ip
  rw [← at0] at ip
  calc
    _ = ∑ i : Fin r, (poly (2*r) t).eval (node i : ℝ) *
         (Lagrange.basis univ (fun j : Fin r => (node j : ℝ)) i).eval 0 := by
      apply sum_congr rfl
      intro i _
      have hi : node i ≤ 2*r := by unfold node; omega
      have nz : middle (2*r) (node i) ≠ 0 := by
        unfold middle
        exact mul_ne_zero (pow_ne_zero _ (by norm_num))
          (by exact_mod_cast (Nat.choose_pos hi).ne')
      rw [← normalize hi small, weight, ← mul_assoc, div_mul_cancel₀ _ nz, mul_comm]
    _ = _ := ip.symm.trans at0


private theorem negBinom (n k : ℕ) :
    ((1-X : ℝ[X])^n).coeff k = (-1 : ℝ)^k * n.choose k := by
  rw [show (1-X : ℝ[X]) = -(X + C (-1)) by simp [sub_eq_add_neg, add_comm],
    neg_eq_neg_one_mul, mul_pow, ← C_1, ← map_neg, ← map_pow,
    coeff_C_mul, coeff_X_add_C_pow]
  by_cases h : k ≤ n
  · rw [← mul_assoc, ← pow_add, show n + (n-k) = k + 2*(n-k) by omega,
        pow_add, pow_mul]
    norm_num
  · rw [Nat.choose_eq_zero_of_lt (not_le.mp h)]
    simp

/-- The coefficient of z^(2b) in the Walsh generating polynomial. -/
theorem coefficient {N t : ℕ} (ht : t ≤ N) (b : ℕ) :
    (((1-X : ℝ[X])^(N+t) * (1+X)^(N-t))).coeff (2*b) = layer N t b := by
  have e : (1-X : ℝ[X])^(N+t) * (1+X)^(N-t) =
      (1-X)^(2*t) * expand ℝ 2 ((1-X)^(N-t)) := by
    rw [show N+t=2*t+(N-t) by omega, pow_add, mul_assoc, ← mul_pow, map_pow,
        map_sub, map_one, expand_X]
    congr 2
    ring
  let f := fun u : ℕ => ((1-X : ℝ[X])^(2*t)).coeff u *
        (expand ℝ 2 ((1-X)^(N-t))).coeff (2*b-u)
  let g := fun l : ℕ => (-1 : ℝ)^b * ((-1 : ℝ)^l * ((2*t).choose (2*l) : ℝ) *
        (if l ≤ b then ((N-t).choose (b-l) : ℝ) else 0))
  rw [e, coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk]
  change ∑ u ∈ range (2*b+1), f u = _
  calc
    _ = ∑ l ∈ range (b+1), f (2*l) := by
      rw [← sum_image (f := f) (show Set.InjOn (fun l : ℕ => 2*l) ↑(range (b+1)) by
        intro a _ d _ h
        change 2*a = 2*d at h
        omega)]
      symm
      apply sum_subset
      · intro u hu
        obtain ⟨l, hl, rfl⟩ := mem_image.mp hu
        simp only [mem_range] at hl ⊢
        omega
      · intro u hu hn
        have h : ¬ 2 ∣ 2*b-u := by
          intro he
          apply hn
          have h' := mem_range.mp hu
          exact mem_image.mpr ⟨u/2, mem_range.mpr (by omega), by omega⟩
        unfold f
        rw [coeff_expand (show 0 < 2 by decide), if_neg h, mul_zero]
    _ = ∑ l ∈ range (b+1), g l := by
      apply sum_congr rfl
      intro l hl
      have hl' : l ≤ b := Nat.lt_succ_iff.mp (mem_range.mp hl)
      unfold f g
      rw [show 2*b-2*l=2*(b-l) by omega, coeff_expand_mul' (by decide),
          negBinom, negBinom, if_pos hl', pow_mul, ← mul_assoc ((-1 : ℝ)^b)]
      have sign : (-1 : ℝ)^(b-l) = (-1 : ℝ)^b * (-1)^l := by
        rw [← pow_add, show b+l=b-l+2*l by omega, pow_add, pow_mul]
        norm_num
      rw [sign]
      ring
    _ = ∑ l ∈ range (t+1), g l := by
      rcases le_total b t with h | h
      · apply sum_subset (range_mono (Nat.succ_le_succ h))
        intro i _ hi
        simp [g, show ¬ i ≤ b by simpa using hi]
      · symm
        apply sum_subset (range_mono (Nat.succ_le_succ h))
        intro i _ hi
        have h' : t < i := by simpa using hi
        simp [g, Nat.choose_eq_zero_of_lt (show 2*t < 2*i by omega)]
    _ = _ := by rw [layer, mul_sum]

theorem interpolateWalsh (r t : ℕ) (ht : t < r) :
    ∑ i : Fin r, weight i *
      (((1-X : ℝ[X])^(2*r+t) * (1+X)^(2*r-t))).coeff (2*node i) = 1 := by
  simp_rw [coefficient (show t ≤ 2*r by omega)]
  exact commonWeights r t ht

#print axioms coefficient
#print axioms interpolateWalsh

#print axioms ratio
#print axioms normalize
#print axioms commonWeights
end
end SignLayers
