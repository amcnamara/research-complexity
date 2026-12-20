import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace SignInformation
open Finset

/-- Compare the low-bit test against its value after flipping that bit.
The inequality permits a nonnegative additive error on bad words. -/
theorem flip {X : Type} [Fintype X] (e : Equiv.Perm X)
    (mass test low error : X → ℝ) (s : ℝ)
    (one : ∀ x, mass x * low x * test x ≤
      s^2 * (mass (e x) * test (e x)) + error x) :
    (∑ x, mass x * low x * test x) ≤
      s^2 * (∑ x, mass x * test x) + ∑ x, error x := by
  have h := sum_le_sum (s:=univ) fun x _ => one x
  rw [sum_add_distrib, ← mul_sum, Equiv.sum_comp e (fun x => mass x * test x)] at h
  exact h

/-- If the dependent test is much smaller than its independent
counterpart, a squared discrepancy lower bound follows. -/
theorem gap (s M m low dev err : ℝ)
    (hs : 0 ≤ s) (h1 : s ≤ 1) (hm : m ≤ M)
    (hu : low ≤ s^2*M + err)
    (hl : s*M ≤ low + dev)
    (he : 2*err ≤ (s-s^2)*m)
    (hpos : 0 ≤ m) :
    ((s-s^2)*m)^2 ≤ 4*dev^2 := by
  have a : 0 ≤ s-s^2 := by nlinarith
  have b : (s-s^2)*m ≤ 2*dev := by
    linarith [mul_le_mul_of_nonneg_left hm a]
  nlinarith [mul_self_le_mul_self (mul_nonneg a hpos) b]

#print axioms flip
#print axioms gap
end SignInformation

namespace SignInformation
/-- A sequence of uniformly bounded oriented square contrasts cannot drop
by a fixed positive amount along a sufficiently long chain of count shifts. -/
theorem telescope (N : ℕ) (D : ℕ → ℝ) (B gap : ℝ)
    (first : D 0 ≤ 4*B) (last : -4*B ≤ D N)
    (steps : ∀ k < N, gap ≤ D k - D (k+1)) :
    (N : ℝ)*gap ≤ 8*B := by
  have h : ∀ n ≤ N, (n : ℝ)*gap ≤ D 0 - D n := by
    intro n
    induction n with
    | zero => intro _; simp
    | succ n ih =>
      intro le
      rw [Nat.cast_succ, add_mul, one_mul]
      linarith [ih (Nat.le_of_succ_le le), steps n le]
  linarith [h N le_rfl]

#print axioms telescope
end SignInformation

namespace SignInformation
/-- Low-information part of shared mass is bounded by scaled affinity.
Here u is unconditional overlap at a word, z the conditional likelihood
ratio, v and b conditional component and marginal densities, A and C
the exterior marginals. No lower support bound is required. -/
theorem lowInfo (u z p v b A C W : ℝ)
    (hu : 0 ≤ u) (hp : 0 ≤ A*p) (hz : 0 ≤ z)
    (up : u ≤ A*p) (uq : u ≤ C*b) (h : z ≤ W^2)
    (ratio : b*z = v) :
    (u*z)^2 ≤ W^2*(A*p)*(C*v) := by
  rw [← ratio]
  have hh : u*u ≤ (A*p)*(C*b) :=
    mul_le_mul up uq hu hp
  calc
    _ = u*u*(z*z) := by ring
    _ ≤ (A*p)*(C*b)*(W^2*z) :=
      mul_le_mul hh (mul_le_mul_of_nonneg_right h hz)
        (mul_nonneg hz hz) (mul_nonneg hp (hu.trans uq))
    _ = _ := by ring

/-- A label-information gap at scale m persists at larger scales up to
the conditional component entropy increase. -/
theorem persists (m : ℕ) (U V : ℕ → ℝ) (a b D g : ℝ)
    (hm : 0 < m)
    (low : (m : ℝ)*g ≤ ∑ i ∈ Finset.range m, (U i - V i))
    (more : ∀ i < m, U i ≤ a)
    (less : ∀ i < m, b - V i ≤ D) :
    g - D ≤ a - b := by
  have hh := Finset.sum_le_sum (s:=Finset.range m)
    (g:=fun _ => a-b+D) (f:=fun i => U i-V i)
    (fun i hi => by
      have H := Finset.mem_range.mp hi
      change U i - V i ≤ a-b+D
      linarith [more i H, less i H])
  rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul] at hh
  linarith [le_of_mul_le_mul_left (low.trans hh) (show (0:ℝ)<m by exact_mod_cast hm)]

#print axioms lowInfo
#print axioms persists
end SignInformation

namespace SignInformation
/-- The total Taylor loss on eight signed entries. Each error has
already been multiplied by its own orientation. -/
theorem smoothRow (z u v : Fin 8 → ℝ) (g beta d D : ℝ)
    (pos : 0 ≤ g)
    (gap : d ≤ ∑ i, u i)
    (terms : ∀ i, g*u i - D ≤ z i - v i)
    (constant : ∑ i, v i = 0)
    (betaLow : beta ≤ g*d) :
    beta-8*D ≤ ∑ i, z i := by
  have a := Finset.sum_le_sum (s:=Finset.univ) fun i _ => terms i
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum, Finset.sum_const,
      Finset.sum_sub_distrib, constant, Finset.card_univ, Fintype.card_fin] at a
  rw [nsmul_eq_mul] at a
  norm_num at a
  linarith [mul_le_mul_of_nonneg_left gap pos]

#print axioms smoothRow
end SignInformation
