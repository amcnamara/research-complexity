import Mathlib.Data.Real.Archimedean
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

namespace StationaryCheck

/-- Uniform two-history minor after multiplying each column by 100. -/
theorem histories (u v : ℝ) (hu : 0 ≤ u) (hv : 0 ≤ v) (hp : u+v=1) :
    (8*u+13*v)*(13*u+11*v)-(8*u+17*v)*(17*u+11*v) ≤ -32 := by
  linarith [congrArg (fun x : ℝ => x^2) hp, sq_nonneg v, mul_nonneg hu hv]

/-- The characteristic polynomial bounds every nonnegative entry
    on the even subsequence. -/
theorem even (a : ℕ → ℝ) (ha : ∀ i, 0 ≤ a i)
    (h : ∀ i, 7*a (i+2) = 19*a i - 8*a (i+1)) (n : ℕ) :
    a (2*n) ≤ 2^n * a 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    have hs : a (2*n+2) ≤ 2*a (2*n) := by
      linarith [h (2*n), h (2*n+1), ha (2*n+3), ha (2*n)]
    rw [Nat.mul_succ, pow_succ]
    linarith

/-- A bound on both diagonal products applies to their difference. -/
theorem detBound (a b c d A B C D t : ℝ)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d)
    (xa : a ≤ t*A) (xb : b ≤ t*B) (xc : c ≤ t*C) (xd : d ≤ t*D) :
    |a*d-b*c| ≤ t^2*(A*D+B*C) := by
  have f := mul_le_mul xa xd hd (ha.trans xa)
  have g := mul_le_mul xb xc hc (hb.trans xb)
  rw [abs_le]
  constructor <;> linarith [mul_nonneg ha hd, mul_nonneg hb hc]

/-- The shifted nonnegative tables cannot all obey determinant growth. -/
def obeys (a : ℕ → ℝ) : Prop := (∀ i, 0 ≤ a i) ∧
    (∀ i, 7*a (i+2) = 19*a i - 8*a (i+1))

theorem contradiction (a b c d : ℕ → ℝ)
    (ha : obeys a) (hb : obeys b) (hc : obeys c) (hd : obeys d)
    (h0 : a 0*d 0-b 0*c 0 ≠ 0)
    (grow : ∀ n : ℕ, |a (2*n)*d (2*n)-b (2*n)*c (2*n)| =
      ((19:ℝ)/7)^(2*n)*|a 0*d 0-b 0*c 0|) : False := by
  let M := a 0*d 0+b 0*c 0
  have hM : 0 < M := by
    have h := detBound _ _ _ _ _ _ _ _ _ (ha.1 0) (hb.1 0) (hc.1 0) (hd.1 0)
      (one_mul (a 0)).symm.le (one_mul (b 0)).symm.le
      (one_mul (c 0)).symm.le (one_mul (d 0)).symm.le
    unfold M
    linarith [abs_pos.mpr h0]
  obtain ⟨n, hn⟩ := exists_pow_lt_of_lt_one (div_pos (abs_pos.mpr h0) hM)
    (show (2:ℝ)^2 / ((19:ℝ)/7)^2 < 1 by norm_num)
  rw [div_pow, pow_right_comm, ← pow_mul ((19:ℝ)/7), div_lt_div_iff₀ (by positivity) hM] at hn
  have h := detBound _ _ _ _ _ _ _ _ _ (ha.1 (2*n)) (hb.1 (2*n)) (hc.1 (2*n)) (hd.1 (2*n))
    (even a ha.1 ha.2 n) (even b hb.1 hb.2 n)
    (even c hc.1 hc.2 n) (even d hd.1 hd.2 n)
  rw [grow] at h
  unfold M at hn
  linarith

#print axioms contradiction
#print axioms histories
#print axioms even
#print axioms detBound
end StationaryCheck
