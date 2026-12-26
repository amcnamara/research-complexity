import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.GCongr

/- From the norm estimate of one ordered correction, through all levels
   and the global sum of filtered lifts. All exponents are fixed first. -/
noncomputable section
namespace ApproxCheck
open Finset

theorem overhead (N : ℝ) (b K t : ℕ) (large : 2 ≤ N)
    (ht : t ≤ K) (limit : (K:ℝ) ≤ N) :
    (∑ i ∈ range t, (1+N^b)^i) ≤ N^(K*(b+2)) := by
  have hN : 1 ≤ N := by linarith
  have unit : 1 ≤ N^b := one_le_pow₀ hN
  have a : 1+N^b ≤ N^(b+1) := by rw [pow_succ]; nlinarith
  have hh : (t:ℝ) ≤ N := le_trans (by exact_mod_cast ht) limit
  by_cases kz : K = 0
  · have : t = 0 := by omega
    simp [kz, this]
  have h : (t:ℝ) ≤ N^K := calc
    _ ≤ N := hh
    _ = N^1 := by rw [pow_one]
    _ ≤ _ := pow_le_pow_right₀ hN (by omega)
  calc
    _ ≤ ∑ _i ∈ range t, (N^(b+1))^K := by
      apply sum_le_sum
      intro i hi
      have ik := (mem_range.mp hi).le.trans ht
      exact (pow_le_pow_left₀ (by linarith) a i).trans
        (pow_le_pow_right₀ (one_le_pow₀ hN) ik)
    _ = (t:ℝ) * (N^(b+1))^K := by simp
    _ ≤ N^K * (N^(b+1))^K := mul_le_mul_of_nonneg_right h (by positivity)
    _ = _ := by rw [← pow_mul, ← pow_add]; congr 1; ring

theorem levels (N e : ℝ) (b H K : ℕ) (Δ : ℕ → ℝ)
    (large : 2 ≤ N) (precision : 0 ≤ e) (limit : (K:ℝ) ≤ N)
    (zero : Δ 0 = 0)
    (update : ∀ t < K, Δ (t+1) ≤ N^H * (e + Δ t) * ∑ i ∈ range (t+1), (1+N^b)^i)
    (t : ℕ) (le : t ≤ K) (nonneg : ∀ i ≤ K, 0 ≤ Δ i) :
    Δ t ≤ N^(t*(H+K*(b+2)+1)) * e := by
  have hN : 1 ≤ N := by linarith
  induction t with
  | zero => simpa [zero] using precision
  | succ t ih =>
    have ht : t < K := le
    let r := H+K*(b+2)+1
    have h1 : e ≤ N^(t*r)*e := le_mul_of_one_le_left precision (one_le_pow₀ hN)
    have h2 : e + Δ t ≤ N * (N^(t*r)*e) := by
      have a : 0 ≤ N^(t*r)*e := by positivity
      have d : Δ t ≤ N^(t*r)*e := ih ht.le
      nlinarith
    have hp := nonneg t ht.le
    calc
      _ ≤ _ := update t ht
      _ ≤ N^H * (N * (N^(t*r)*e)) * N^(K*(b+2)) :=
        mul_le_mul (mul_le_mul_of_nonneg_left h2 (by positivity))
          (overhead N b K _ large le limit) (by positivity) (by positivity)
      _ = _ := by
        calc
          _ = N^H * N^(K*(b+2)) * N^1 * N^(t*r) * e := by ring
          _ = _ := by rw [← pow_add, ← pow_add, ← pow_add]; unfold r; rw [Nat.succ_mul, add_comm (t*_)]

theorem global_price {m N e δ : ℝ} {q K R : ℕ}
    (big : 4 ≤ m) (scale : N = 4*m) (eps : 0 ≤ e)
    (lift : δ ≤ N^(2*q+1) * (e + N^(K*(R+1))*e)) :
    δ ≤ m^(2*(K*(R+1)+2*q+2))*e := by
  have one : 1 ≤ N := by linarith
  have sq : N ≤ m^2 := by nlinarith
  let r := K*(R+1)
  have a : e ≤ N^r*e := le_mul_of_one_le_left eps (one_le_pow₀ one)
  have b : e + N^r*e ≤ N * (N^r*e) := by
    have : 0 ≤ N^r*e := by positivity
    have : 2 ≤ N := by linarith
    nlinarith
  calc
    _ ≤ _ := lift
    _ ≤ N^(2*q+1) * (N * (N^r*e)) := mul_le_mul_of_nonneg_left b (by positivity)
    _ = N^(r+2*q+2)*e := by
      rw [show r+2*q+2 = (2*q+1)+(1+r) by omega, pow_add N (2*q+1) (1+r),
        pow_add N 1 r]
      ring
    _ ≤ (m^2)^(r+2*q+2)*e := by gcongr
    _ = _ := by rw [← pow_mul]

#print axioms overhead
#print axioms levels
#print axioms global_price
end ApproxCheck
