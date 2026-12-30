import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Upper estimate for the part of the dictionary left after projection.
All estimates are uniform over coefficients that can depend on the query. -/
namespace DenseEnvelope
open Finset Real

variable {Ω I : Type*} [Fintype I]
variable (E : (Ω → ℝ) →ₗ[ℝ] ℝ) (mono : Monotone E) (unit : E 1 = 1)
include mono unit

theorem lowerExp (Z : Ω → ℝ) : exp (E Z) ≤ E (fun w => exp (Z w)) := by
  have p : exp (E Z) • (Z - (E Z) • (1 : Ω → ℝ) + 1) ≤
      (fun w => exp (Z w)) := by
    intro w
    change exp (E Z) * (Z w - E Z * 1 + 1) ≤ exp (Z w)
    rw [mul_one]
    have b := mul_le_mul_of_nonneg_left (add_one_le_exp (Z w - E Z)) (exp_pos (E Z)).le
    rwa [← exp_add, add_sub_cancel] at b
  have h := mono p
  simpa only [map_smul, map_add, map_sub, unit, smul_eq_mul, mul_one,
    sub_self, zero_add] using h

/-- For the maximum over the normalized directions and their negatives,
evaluate the moment bound only at the one parameter T = sqrt(2K). -/
theorem maximum (F : I → Ω → ℝ) (M : Ω → ℝ) (K T : ℝ)
    (ht : 0 < T) (hs : T*T = 2*K) (size : Fintype.card I ≤ exp K)
    (mgf : ∀ i, E (fun w => exp (T * F i w)) ≤ exp K)
    (pick : ∀ w, ∃ i, M w = F i w) :
    E M ≤ T := by
  have pw : (fun w => exp ((T • M : Ω → ℝ) w)) ≤
      ∑ i, (fun w => exp (T * F i w)) := by
    intro w
    obtain ⟨i, hi⟩ := pick w
    simp only [sum_apply, Pi.smul_apply, smul_eq_mul, hi]
    exact single_le_sum (f := fun j => exp (T * F j w))
      (fun j _ => (exp_pos _).le) (mem_univ i)
  have h := (lowerExp E mono unit (T • M)).trans (mono pw)
  rw [map_sum, map_smul, smul_eq_mul] at h
  have a : exp (T * E M) ≤ exp (T * T) := calc
    _ ≤ ∑ _i : I, exp K := h.trans (sum_le_sum (fun i _ => mgf i))
    _ = Fintype.card I * exp K := by simp
    _ ≤ exp K * exp K := mul_le_mul_of_nonneg_right size (exp_pos _).le
    _ = _ := by rw [← exp_add, hs, two_mul]
  exact le_of_mul_le_mul_left (exp_le_exp.mp a) ht

/-- The projected list contributes zero. In this bound, light terms
consume e_i, small directions consume τ times their own weight and
informative terms below threshold consume their deterministic allowance a_i. -/
theorem impossible (signal shift M : Ω → ℝ) (term weight : I → Ω → ℝ)
    (e a : I → ℝ) (δ τ T B : ℝ)
    (hd : 0 < δ) (ht : 0 ≤ τ) (hb : 0 ≤ B)
    (obs : ∀ w, signal w + shift w = ∑ i, term i w)
    (mn : ∀ w, 0 ≤ M w) (cost : E M ≤ T)
    (cap : ∀ i w, term i w ≤ e i + (weight i w * τ + a i) * M w)
    (budget : ∀ w, ∑ i, weight i w ≤ 3)
    (light : ∑ i, e i ≤ δ / 512) (small : ∑ i, a i ≤ B)
    (weak : τ*T ≤ δ/64) (rare : B*T ≤ δ/32)
    (zero : E shift = 0) (survival : δ/8 ≤ E signal) : False := by
  have pw : signal + shift ≤ (δ/512) • (1 : Ω → ℝ) + (3*τ+B) • M := by
    intro w
    change signal w + shift w ≤ δ/512 * 1 + (3*τ+B) * M w
    rw [obs, mul_one]
    apply (sum_le_sum (fun i _ => cap i w)).trans
    rw [sum_add_distrib, ← sum_mul, sum_add_distrib, ← sum_mul]
    exact add_le_add light (mul_le_mul_of_nonneg_right
      (add_le_add (mul_le_mul_of_nonneg_right (budget w) ht) small) (mn w))
  have h := mono pw
  simp only [map_add, map_smul, smul_eq_mul, unit, zero, mul_one, add_zero] at h
  have c := mul_le_mul_of_nonneg_left cost (show 0 ≤ 3*τ+B by linarith)
  linarith only [h, c, weak, rare, survival, hd]

#print axioms lowerExp
#print axioms maximum
#print axioms impossible

end DenseEnvelope
