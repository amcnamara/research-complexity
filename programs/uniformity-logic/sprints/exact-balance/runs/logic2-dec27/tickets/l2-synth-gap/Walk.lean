import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.Ring.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- The stride polynomial is over an integral domain (binary polynomials in use).
   Neither the spectral estimate nor a Turing machine is formalized here. -/
namespace GapWalk
open Polynomial Finset

theorem fewStrides {R : Type*} [CommRing R] [IsDomain R]
    (p : R[X]) (hp : p ≠ 0) (a : ℕ → R) (inj : Function.Injective a)
    (bad : Finset ℕ) (roots_at : ∀ j ∈ bad, p.eval (a j) = 0) :
    bad.card ≤ p.natDegree := by
  classical
  have sub : bad.image a ⊆ p.roots.toFinset := by
    intro x h
    obtain ⟨j, hj, rfl⟩ := mem_image.mp h
    exact Multiset.mem_toFinset.mpr ((Polynomial.mem_roots hp).mpr (roots_at j hj))
  rw [← card_image_of_injective bad inj]
  exact (card_le_card sub).trans ((Multiset.toFinset_card_le _).trans (card_roots' p))

theorem budget {n b m a h : ℕ} (block : b*m = 2*n) (chunks : 4*a ≤ b)
    (strideBits : h ≤ m) : 2*n+(a-1)*(2*m+h) ≤ 4*n := by
  have cap := Nat.mul_le_mul_right m chunks
  rw [block] at cap
  have cost : (a-1)*(2*m+h) ≤ a*(3*m) :=
    Nat.mul_le_mul (Nat.sub_le a 1) (by omega)
  nlinarith

theorem powerError (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) (a : ℕ) (ha : a ≠ 0) :
    |x-y|^a ≤ |x^a-y^a| := by
  rcases le_total x y with h | h
  · have s := pow_add_pow_le hx (sub_nonneg.mpr h) ha
    rw [add_sub_cancel] at s
    rw [abs_sub_comm, abs_of_nonneg (sub_nonneg.mpr h)]
    linarith [neg_le_abs (x^a-y^a)]
  · have s := pow_add_pow_le hy (sub_nonneg.mpr h) ha
    rw [add_sub_cancel] at s
    rw [abs_of_nonneg (sub_nonneg.mpr h)]
    linarith [le_abs_self (x^a-y^a)]

theorem fit (x y u v tau err : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (a : ℕ) (ha : a ≠ 0)
    (trueLo : u-err ≤ x^a) (trueHi : x^a ≤ v+err)
    (fitLo : u-err ≤ y^a) (fitHi : y^a ≤ v+err)
    (width : v-u ≤ tau) : |x-y|^a ≤ tau+2*err := by
  apply (powerError x y hx hy a ha).trans
  apply abs_le.mpr
  constructor <;> linarith

#print axioms fewStrides
#print axioms budget
#print axioms powerError
#print axioms fit
end GapWalk
