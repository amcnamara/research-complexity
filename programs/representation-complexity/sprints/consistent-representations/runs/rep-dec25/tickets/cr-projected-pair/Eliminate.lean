import Mathlib.Algebra.MvPolynomial.Degrees
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! Projected coordinate tests over elementary symmetric coordinates.
    Clearing the common factor does not require evaluating a reciprocal. -/
namespace Eliminate
open MvPolynomial Finset
variable {F : Type*} [Field F] {σ : Type*}
local notation "P" => MvPolynomial σ F

/-- Given the triangular coefficient relations, a linear functional
    vanishing on all high coefficients with test budget G also kills
    each high elementary variable times H^M with the stated loss. -/
theorem clear
    (M h D G : ℕ) (e B : ℕ → P) (H : P) (c : ℕ → ℕ → P)
    (hd : H.totalDegree ≤ D)
    (cd : ∀ s k, (c s k).totalDegree ≤ D)
    (tri : ∀ s, h < s → s ≤ M →
      H * e s = B s + ∑ k ∈ Ioc s M, c s k * e k)
    (L : P →+ F)
    (kill : ∀ s, h < s → s ≤ M → ∀ u : P,
      u.totalDegree ≤ G → L (B s * u) = 0)
    (s : ℕ) (lo : h < s) (hi : s ≤ M)
    (u : P) (budget : u.totalDegree + (M-1)*D ≤ G) :
    L (H^M * e s * u) = 0 := by
  suffices step : ∀ t s : ℕ, h < s → s ≤ M → M < t+s →
      ∀ u : P, u.totalDegree + (t-1)*D ≤ G → L (H^t * e s * u) = 0 by
    exact step M s lo hi (by omega) u budget
  intro t
  induction t with
  | zero =>
    intro s _ hs size
    omega
  | succ t ih =>
    intro s ls hs size u room
    rw [Nat.add_sub_cancel] at room
    have move : H^(t+1) * e s * u = H * e s * (H^t*u) := by ring
    rw [move, tri s ls hs, add_mul, sum_mul, map_add, map_sum]
    have enough : (H^t*u).totalDegree ≤ G := by
      apply (totalDegree_mul _ _).trans
      have power := (totalDegree_pow H t).trans (Nat.mul_le_mul_left t hd)
      omega
    rw [kill s ls hs _ enough, zero_add]
    refine sum_eq_zero fun k hk => ?_
    obtain ⟨sk, km⟩ := mem_Ioc.mp hk
    rw [show c s k * e k * (H^t*u) = H^t * e k * (c s k*u) by ring]
    apply ih k (by omega) km (by omega)
    have more := totalDegree_mul (c s k) u
    have coeff := cd s k
    have pos : 0 < t := by omega
    have cost : (t - 1)*D + D = t*D := by
      rw [← Nat.succ_mul, show (t - 1).succ = t by omega]
    omega

#print axioms clear
end Eliminate
