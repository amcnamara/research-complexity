import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.FieldTheory.Finiteness
import Mathlib.Algebra.Field.ZMod
import Mathlib.Tactic

/- On a ternary line an injective step forces large total rank,
   even with an arbitrary common shift. -/
namespace Bank
open Module
open scoped Classical
abbrev T := ZMod 3

variable {V Y : Type} [AddCommGroup V] [Module T V] [AddCommGroup Y] [Module T Y]

theorem lineKernel (A C : V →ₗ[T] Y) (inj : Function.Injective A)
    (x y z : V) (hx : C x = 0) (hy : (C+A) y = 0)
    (hz : (C-A) z = 0) (sum : x + y + z = 0) : x = 0 ∧ y = 0 ∧ z = 0 := by
  simp only [LinearMap.add_apply] at hy
  simp only [LinearMap.sub_apply] at hz
  have rel : C x + C y + C z = 0 := by rw [← map_add, ← map_add, sum, map_zero]
  have eq : y = z := by
    apply inj
    calc
      A y = -C y := eq_neg_of_add_eq_zero_right hy
      _ = C z := by rw [hx,zero_add] at rel; exact (neg_eq_of_add_eq_zero_right rel)
      _ = A z := sub_eq_zero.mp hz
  subst z
  have three : y + y + y = 0 := by
    simpa only [add_smul,one_smul,zero_smul] using
      (show ((1:T)+1+1) • y = (0:T) • y by rw [show (1:T)+1+1 = 0 by decide])
  have xy : x = y := add_right_cancel (add_right_cancel (sum.trans three.symm))
  subst x
  have yz : y = 0 := by
    apply inj
    rw [map_zero]
    simpa [hx] using hy
  exact ⟨yz,yz,yz⟩

set_option maxHeartbeats 650000 in
theorem linePrice [FiniteDimensional T V]
    (A C : V →ₗ[T] Y) (inj : Function.Injective A) :
    2 * finrank T V ≤ finrank T (LinearMap.range C) +
      finrank T (LinearMap.range (C+A)) + finrank T (LinearMap.range (C-A)) := by
  let U := LinearMap.ker C × LinearMap.ker (C+A) × LinearMap.ker (C-A)
  let total : U →ₗ[T] V :=
    { toFun := fun t => t.1.val + t.2.1.val + t.2.2.val
      map_add' := by
        intro a b
        change (a.1.val+b.1.val)+(a.2.1.val+b.2.1.val)+(a.2.2.val+b.2.2.val) = _
        abel
      map_smul' := by
        intro z a
        simp only [smul_add]
        rfl }
  have one : Function.Injective total := by
    intro s t h
    have zero (B : V →ₗ[T] Y) (u v : LinearMap.ker B) : B (u.val-v.val) = 0 := by
      rw [map_sub, LinearMap.mem_ker.mp u.property, LinearMap.mem_ker.mp v.property, sub_zero]
    have relation : (s.1.val-t.1.val) + (s.2.1.val-t.2.1.val) +
        (s.2.2.val-t.2.2.val) = 0 := by
      change s.1.val + s.2.1.val + s.2.2.val = t.1.val + t.2.1.val + t.2.2.val at h
      rw [sub_add_sub_comm,sub_add_sub_comm,h,sub_self]
    obtain ⟨a,b,c⟩ := lineKernel A C inj _ _ _ (zero C s.1 t.1)
      (zero (C+A) s.2.1 t.2.1) (zero (C-A) s.2.2 t.2.2) relation
    exact Prod.ext (Subtype.ext (sub_eq_zero.mp a))
      (Prod.ext (Subtype.ext (sub_eq_zero.mp b)) (Subtype.ext (sub_eq_zero.mp c)))
  have small := LinearMap.finrank_le_finrank_of_injective one
  simp only [U,Module.finrank_prod] at small
  have c := C.finrank_range_add_finrank_ker
  have p := (C+A).finrank_range_add_finrank_ker
  have m := (C-A).finrank_range_add_finrank_ker
  omega

#print axioms linePrice
end Bank
