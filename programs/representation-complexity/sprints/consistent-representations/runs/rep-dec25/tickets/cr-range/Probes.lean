import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The fixed-continuations argument. Inputs are independent finite probability
    spaces. The continuations on the two sides may be chosen separately. -/

open Finset

namespace ScaleProbes

variable {ι κ : Type} [Fintype ι] [Fintype κ]

def av (p f : ι → ℝ) := ∑ i, p i * f i

private theorem bound {p f : ι → ℝ} (pos : ∀ i, 0 ≤ p i) (one : ∑ i, p i = 1)
    {a : ℝ} (h : ∀ i, f i ≤ a) : av p f ≤ a := by
  unfold av
  calc
    _ ≤ ∑ i, p i * a := sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (h i) (pos i)
    _ = a := by rw [← sum_mul, one, one_mul]

/-- Average over two independent futures. This controls products of
    conditional densities even when the two futures are unrelated. -/
theorem common (p : ι → ℝ) (q : κ → ℝ) (A B : ι → κ → ℝ) :
    av p (fun i => av q (A i) * av q (B i)) =
    av q (fun v => av q (fun u => av p (fun i => A i u * B i v))) := by
  unfold av
  simp only [sum_mul, mul_sum]
  rw [sum_comm]
  apply sum_congr rfl
  intro u _
  rw [sum_comm]
  apply sum_congr rfl
  intro v _
  apply sum_congr rfl
  intro i _
  ring

/-- D bounds the maximum density after fixing the current row and sign.
    If no two fixed continuations have enough common rows, the density
    before the probe is at most (D+a)/2. -/
theorem bad_step (p : ι → ℝ) (q : κ → ℝ)
    (pp : ∀ i, 0 ≤ p i) (pq : ∀ j, 0 ≤ q j)
    (op : ∑ i, p i = 1) (oq : ∑ j, q j = 1)
    (A B : ι → κ → ℝ) (D a : ℝ) (hD : 0 < D)
    (ha : ∀ i, av q (A i) ≤ D) (hb : ∀ i, av q (B i) ≤ D)
    (small : ∀ u v, av p (fun i => A i u * B i v) ≤ a*D) :
    av p (fun i => av q (A i) + av q (B i)) ≤ D+a := by
  have h : av p (fun i => av q (A i) * av q (B i)) ≤ a*D := by
    rw [common]
    exact bound pq oq fun v => bound pq oq fun u => small u v
  apply le_of_mul_le_mul_left _ hD
  calc
    _ ≤ av p (fun _ => D^2) + av p (fun i => av q (A i) * av q (B i)) := by
      unfold av
      rw [mul_sum, ← sum_add_distrib]
      apply sum_le_sum
      intro i _
      have he := mul_nonneg (sub_nonneg.mpr (ha i)) (sub_nonneg.mpr (hb i))
      rw [mul_left_comm, ← mul_add]
      apply mul_le_mul_of_nonneg_left _ (pp i)
      unfold av at he
      dsimp only
      linarith only [he]
    _ ≤ D^2 + a*D := add_le_add (bound pp op fun _ => le_rfl) h
    _ = _ := by ring

/-- Keep only the bad stages. Between them the maximum density cannot fall.
    The positive excess above a doubles at every remaining stage. -/
theorem density_gain (d : ℕ → ℝ) (a : ℝ) (k : ℕ)
    (step : ∀ j < k, 2*d j ≤ d (j+1)+a) :
    2^k * (d 0 - a) ≤ d k - a := by
  induction k with
  | zero => simp
  | succ k ih =>
    have h := ih (fun j hj => step j (Nat.lt_succ_of_lt hj))
    rw [pow_succ]
    linarith only [h, step k (Nat.lt_succ_self k)]

theorem too_many (d : ℕ → ℝ) (eta : ℝ) (k : ℕ)
    (start : eta ≤ d 0) (last : d k ≤ 1) (pos : 0 < eta)
    (step : ∀ j < k, 2*d j ≤ d (j+1)+eta/4)
    (many : 2 ≤ 2^k * eta) : False := by
  have h := density_gain d (eta/4) k step
  have hw : 0 ≤ (2:ℝ)^k := pow_nonneg (by norm_num) _
  have h0 := mul_le_mul_of_nonneg_left start hw
  linarith

#print axioms bad_step
#print axioms too_many

end ScaleProbes
