import ErrorBound
import Balance
import Distribution

/-! The actual binary-order donor and an explicit error exponent. -/
namespace Transport
open Adaptive Finset
open scoped Classical
noncomputable section
variable {N n m L k H B : ℕ}

def catalogue (m : ℕ) := (2 * Nat.log 2 m + 6)*m + Nat.log 2 m + 2
def chunk (n m : ℕ) := 16 * rowWidth n m (Nat.log 2 (roundCount n m))
def bill (N n L k : ℕ) := loss (L+N) N (11*scale N n L k) k (3*n) (128*n)
def extra (N n L k H : ℕ) := powerLoss n (allowance N (bill N n L k) H k)

theorem catSize (hn : 8 ≤ n) (h : Window (2^n) n m) :
    (yes (ordinary n) m).card ≤ 2^catalogue m ∧ catalogue m ≤ 3*n*m := by
  have mp : n+2 ≤ m := by
    have e : n ≤ n^3 := Nat.le_self_pow (by decide) n
    have := h.2.1
    omega
  have mn : m ≤ 2^n := (Nat.le_mul_of_pos_left m (show 0 < 64*n by omega)).trans h.2.2
  let f := Nat.log 2 m
  have fn : f ≤ n := by
    exact (Nat.log_mono_right mn).trans_eq (Nat.log_pow (by decide) n)
  have len : n+m+2 ≤ 2^(f+2) := by
    have h₁ : m < 2^(f+1) := Nat.lt_pow_succ_log_self (by decide) _
    rw [pow_succ]
    omega
  have fields : 1+3*(n+m+2)^2 ≤ 2^(2*f+6) := by
    have e := Nat.pow_le_pow_left len 2
    have ep : 0 < (2^(f+2))^2 := by positivity
    rw [show 2*f+6 = (f+2)*2+2 by omega,pow_add,pow_mul]
    omega
  constructor
  · apply (yesSize (ordinary n) m).trans
    apply (Nat.mul_le_mul (Nat.pow_le_pow_left fields m) len).trans
    rw [← pow_mul,← pow_add]
    exact le_of_eq (by unfold catalogue f; congr 1)
  · change (2*f+6)*m+f+2 ≤ 3*n*m
    have := Nat.mul_le_mul_right m (show 2*f+6+1 ≤ 3*n by omega)
    rw [Nat.add_mul _ 1,one_mul] at this
    omega

theorem inflateLe (n C : ℕ) :
    inflation (2^n) n C ≤ 2^(2 + powerLoss n C) := by
  have p : (0:ℝ) < 2 := by norm_num
  have r : ((2^n : ℕ) : ℝ)+1 ≤ 2^(n+1) := by
    rw [pow_succ]
    have h : (1:ℝ) ≤ 2^n := one_le_pow₀ (by norm_num)
    push_cast
    linarith
  unfold inflation
  apply le_trans (mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (by positivity) r (C/(15*n))) p.le)
    (show (0:ℝ) ≤ 2^(C+1) by positivity))
  rw [← pow_mul, mul_assoc,← pow_add,← pow_succ']
  exact le_of_eq (by unfold powerLoss; congr 1; omega)

theorem timeRange (hn : 8 ≤ n) (h : Window (2^n) n m) :
    65536*n ≤ chunk n m ∧ chunk n m ≤ 2^n ∧
    65536*n*(2^n*m*Nat.log 2 m / (268435456*n^2)) ≤ 2^n*chunk n m := by
  obtain ⟨gp,gn,lg⟩ := logBudget h
  obtain ⟨low,up,_,ml⟩ := rowParams h hn gp gn
  let g := Nat.log 2 (roundCount n m)
  let b := rowWidth n m g
  have ub : 16*m ≤ 2^n :=
    (Nat.mul_le_mul_right m (show 16 ≤ 64*n by omega)).trans h.2.2
  unfold chunk
  refine ⟨by omega,by omega,?_⟩
  let d := 2^n*m*Nat.log 2 m / (268435456*n^2)
  have div : d*(268435456*n^2) ≤ 2^n*m*Nat.log 2 m := Nat.div_mul_le_self _ _
  apply Nat.le_of_mul_le_mul_right _ (show 0 < n by omega)
  change 65536*n*d*n ≤ 2^n*(16*b)*n
  change Nat.log 2 m ≤ 4*g at lg
  change m*g < 16384*n*b at ml
  linarith only [div,Nat.mul_le_mul_left (2^n*m) lg,Nat.mul_le_mul_left (2^n) ml.le]

end
end Transport

#print axioms Transport.catSize
#print axioms Transport.inflateLe
#print axioms Transport.timeRange
