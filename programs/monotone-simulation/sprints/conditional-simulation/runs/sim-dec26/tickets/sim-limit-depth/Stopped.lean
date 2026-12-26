import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Stopped

/-- Leaves stop. An internal node reads one previously unseen live bit.
    Its low and high subtrees can stop at different times. -/
inductive Tree
  | leaf
  | ask : Tree → Tree → Tree

def avg (p : ℝ) (f : ℕ → ℝ → ℝ) (n : ℕ) (z : ℝ) : Tree → ℝ
  | .leaf => f n z
  | .ask a b =>
      (1-p)*avg p f (n+1) (z-p) a + p*avg p f (n+1) (z+1-p) b

noncomputable def phi (r z : ℝ) := z^2/r - r/2

theorem terminal (r z : ℝ) (hr : 0 ≤ r) (init : r = 0 → z = 0) :
    |z| - (3/4 : ℝ)*r ≤ phi r z := by
  unfold phi
  rcases hr.eq_or_lt with h|h
  · simp [init h.symm, h.symm]
  have ht : |z|-r/4 ≤ z^2/r := by
    apply (le_div_iff₀ h).mpr
    nlinarith [sq_nonneg (|z|-r/2), sq_abs z]
  linarith

/-- Conditional expectation of phi decreases when the elapsed square
    root increases from r to s. -/
theorem step (r s z p : ℝ) (hr : 0 ≤ r) (hs : 0 < s)
    (unit : r^2+1 = s^2) (init : r = 0 → z = 0) :
    (1-p)*phi s (z-p) + p*phi s (z+1-p) ≤ phi r z := by
  have ord : r ≤ s := by nlinarith
  have first : z^2/s ≤ z^2/r := by
    rcases hr.eq_or_lt with e|h
    · simp [init e.symm]
    exact div_le_div_of_nonneg_left (sq_nonneg z) h ord
  have second : p*(1-p)/s ≤ (s-r)/2 := by
    apply (div_le_iff₀ hs).mpr
    nlinarith [sq_nonneg (s-r), sq_nonneg (p-1/2)]
  unfold phi
  have eq : (1-p)*((z-p)^2/s-s/2) + p*((z+1-p)^2/s-s/2) =
      z^2/s + p*(1-p)/s - s/2 := by ring
  linarith only [first, second, eq]

theorem stop (g : Tree) (p : ℝ) (lo : 0 ≤ p) (hi : p ≤ 1)
    (n : ℕ) (z : ℝ) (init : n = 0 → z = 0) :
    avg p (fun _ v => |v|) n z g -
      (3/4 : ℝ)*avg p (fun i _ => Real.sqrt i) n z g ≤ phi (Real.sqrt n) z := by
  have start : Real.sqrt n = 0 → z = 0 := by
    intro h
    have h' := Real.sq_sqrt (Nat.cast_nonneg (α := ℝ) n)
    rw [h] at h'
    apply init
    exact_mod_cast (show (n : ℝ) = 0 by linarith)
  induction g generalizing n z with
  | leaf => exact terminal _ _ (Real.sqrt_nonneg _) start
  | ask a b ia ib =>
    have unit : (Real.sqrt n)^2 + 1 = (Real.sqrt (↑(n+1 : ℕ) : ℝ))^2 := by
      rw [Real.sq_sqrt (by positivity), Real.sq_sqrt (by positivity)]
      simp
    have pos : 0 < Real.sqrt (↑(n+1 : ℕ) : ℝ) := by positivity
    have st := step _ _ z p (Real.sqrt_nonneg _) pos unit start
    have ha := mul_le_mul_of_nonneg_left (ia (n+1) (z-p) (by simp) (fun h => False.elim (pos.ne' h))) (sub_nonneg.mpr hi)
    have hb := mul_le_mul_of_nonneg_left (ib (n+1) (z+1-p) (by simp) (fun h => False.elim (pos.ne' h))) lo
    rw [avg, avg]
    linarith only [st, ha, hb]

theorem charge (g : Tree) (p : ℝ) (lo : 0 ≤ p) (hi : p ≤ 1) :
    avg p (fun _ v => |v|) 0 0 g ≤
      (3/4 : ℝ)*avg p (fun i _ => Real.sqrt i) 0 0 g := by
  have h := stop g p lo hi 0 0 (by simp)
  simpa [phi, sub_nonpos] using h

#print axioms terminal
#print axioms step
#print axioms stop
#print axioms charge

end Stopped
