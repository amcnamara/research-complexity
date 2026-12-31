import Mathlib.Data.Int.Basic
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ExtraCoincidence

/-- The two slots for the absolute gap avoid doubling a mixed maximum. -/
theorem gap (p q : ℤ) : max (2*p) (2*q) - (p+q) = |p-q| := by
  rcases le_total p q with h | h
  · rw [max_eq_right (by omega), abs_of_nonpos (by omega)]
    omega
  · rw [max_eq_left (by omega), abs_of_nonneg (by omega)]
    omega

theorem eitherGap (p q r s : ℤ) :
    (p+r) - max (p+s) (r+q) = min (p-q) (r-s) := by omega

theorem heights (p q r s : ℤ)
    (hp : p%2=0) (hq : q%2=1) (hr : r%2=0) (hs : s%2=1) :
    (p+r)%2=0 ∧ (p+s)%2=1 ∧ (r+q)%2=1 := by omega

/-- Under the indicated order, the top-two sum minus the top entry is the middle. -/
theorem median (p q r : ℤ) (pq : p ≤ q) (qr : q ≤ r) :
    max (max (p+q) (q+r)) (p+r) - max (max p q) r = q := by omega

abbrev Vec := ℤ × ℤ
def minor (x y : Vec) : ℤ := x.1*y.2-x.2*y.1
def raw : Set Vec := {x | x = (0,0) ∨ x = (1,0) ∨ x = (0,1)}

/-- Keep all simultaneous coefficient pairs. Following one arm of a maximum
    introduces no new pair, so only sums need an instruction. -/
inductive Available : ℕ → Set Vec → Prop
  | start : Available 0 raw
  | plus {a : ℕ} {R : Set Vec} {p q : Vec} :
      Available a R → p ∈ R → q ∈ R → Available (a+1) (insert (p+q) R)

theorem volume {a : ℕ} {R : Set Vec} (trace : Available a R) :
    ∀ x ∈ R, ∀ y ∈ R, |minor x y| ≤ (2:ℤ)^a := by
  induction trace with
  | start =>
    intro x hx y hy
    rcases hx with h|h|h <;> rcases hy with r|r|r <;> rw [h,r] <;> decide
  | @plus a R p q _ hp hq ih =>
    intro x hx y hy
    rw [pow_succ]
    rcases hx with h|h <;> rcases hy with r|r
    · rw [h,r]
      have z : minor (p+q) (p+q) = 0 := by unfold minor; ring
      rw [z,abs_zero]
      exact mul_nonneg (pow_nonneg (by omega) _) (by omega)
    · have z : minor (p+q) y = minor p y + minor q y := by
        simp only [minor, Prod.fst_add, Prod.snd_add]
        ring
      rw [h,z]
      exact (abs_add_le _ _).trans (by linarith [ih p hp y r, ih q hq y r])
    · have z : minor x (p+q) = minor x p + minor x q := by
        simp only [minor, Prod.fst_add, Prod.snd_add]
        ring
      rw [r,z]
      exact (abs_add_le _ _).trans (by linarith [ih x h p hp, ih x h q hq])
    · have z := ih x h y r
      linarith [abs_nonneg (minor x y)]

/-- Normalize the two maximizing terms in decreasing order of height.
    K is odd and crosses the third coefficient 2. -/
theorem primitive (K k m : ℤ) (hp : 0 < K) (ho : K%2=1)
    (pos : 0 < k) (parallel : K*m=2*k) : K ≤ k := by
  have h : (K*m)%2=0 := by rw [parallel]; omega
  rw [Int.mul_emod, ho, one_mul] at h
  have hpos : 0 < m := by
    by_contra! t
    have := mul_nonpos_of_nonneg_of_nonpos hp.le t
    omega
  have := mul_le_mul_of_nonneg_left (by omega : 2 ≤ m) hp.le
  omega

theorem opposite (p q : Vec) (k : ℤ)
    (hq : 0 ≤ q.1) (hp : 0 ≤ p.2) (hk : 0 ≤ k)
    (h : p.1-q.1=k) (j : q.2-p.2=k) :
    k*k ≤ minor p q := by
  have e : minor p q = k*k+k*(p.2+q.1) := by
    unfold minor
    rw [show p.1=q.1+k by omega, show q.2=p.2+k by omega]
    ring
  rw [e]
  exact le_add_of_nonneg_right (mul_nonneg hk (add_nonneg hp hq))

theorem price (L a : ℕ) (K : ℤ) (large : (2:ℤ)^L < K)
    (bound : K*K ≤ (2:ℤ)^a) : 2*L+1 ≤ a := by
  have pos : 0 < (2:ℤ)^L := pow_pos (by decide) _
  have lt : (2:ℤ)^(L+L) < (2:ℤ)^a := by
    rw [pow_add]
    exact (mul_self_lt_mul_self pos.le large).trans_le bound
  by_contra! h
  have := pow_le_pow_right₀ (by decide : (1:ℤ) ≤ 2) (by omega : a ≤ L+L)
  omega

#print axioms gap
#print axioms eitherGap
#print axioms heights
#print axioms median
#print axioms volume
#print axioms primitive
#print axioms opposite
#print axioms price
end ExtraCoincidence
