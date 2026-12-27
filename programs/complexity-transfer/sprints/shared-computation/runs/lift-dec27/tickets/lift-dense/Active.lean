import Mathlib.Algebra.Field.ZMod
import Mathlib.Algebra.Module.LinearMap.Defs
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/-! Affine vertex defects and the simultaneous column operation in distance.md. -/
namespace DenseActive
open Finset

section Defects

local notation "K" => ZMod 2

variable {T : Type*} [AddCommGroup T] [Module K T]

/-- A nonzero affine binary defect supported on the prescribed source
defect agrees with it everywhere. -/
theorem dichotomy (a b : K) (f g : T →ₗ[K] K)
    (z : T) (zero : b + g z = 0)
    (sound : ∀ y, b + g y = 0 → a + f y = 0) :
    (∀ y, a + f y = 0) ∨ (∀ y, a + f y = b + g y) := by
  have binary : ∀ u : K, u ≠ 0 → u = 1 := by decide
  have add : ∀ u : K, u + u = 0 := by decide
  by_cases ex : ∃ x, a + f x ≠ 0
  · right
    obtain ⟨x, hx⟩ := ex
    have left := binary _ hx
    have right := binary _ (fun bad => hx (sound x bad))
    intro y
    by_cases hy : b + g y = 0
    · rw [hy, sound y hy]
    have one := binary _ hy
    have source : b + g (x + y - z) = 0 := by
      calc
        _ = (b + g x) + (b + g y) - (b + g z) := by rw [map_sub, map_add]; ring
        _ = 0 := by rw [right, one, zero, add, sub_zero]
    have target : (a + f x) + (a + f y) - (a + f z) = 0 := by
      rw [← sound (x + y - z) source, map_sub, map_add]
      ring
    rw [left, sound z zero, sub_zero] at target
    rw [one]
    exact add_left_cancel (target.trans (add 1).symm)
  · left
    exact fun y => Classical.byContradiction (fun h => ex ⟨y, h⟩)

/-- Specialize the host defect sum at an input with a unique source defect. -/
theorem fiber {W S : Type*} [DecidableEq S] (vertices : Finset W)
    (decode : W → S) (active : W → K) (defect : S → K) (v : S)
    (sole : ∀ u, defect u = if u = v then 1 else 0)
    (odd : ∑ w ∈ vertices, active w * defect (decode w) = 1) :
    ∑ w ∈ vertices with decode w = v, active w = 1 := by
  rw [sum_filter]
  simpa [sole, mul_ite] using odd

end Defects

section Correction
variable {I H K : Type*} [Fintype I] [CommRing K]

def change (R : I → I → K) (Y : I → K) (i : I) : K :=
  Y i + ∑ j, R i j * Y j

theorem untouched (R : I → I → K) (Y : I → K) (i : I) (off : ∀ j, R i j = 0) :
    change R Y i = Y i := by
  simp [change, off]

/-- The two linear coefficient lists encode slot zero and the slot difference.
The constants c already include the selected slot's public constant. -/
def eval (a d : I → K) (x c : K) (Y : I → K) : K :=
  c + ∑ j, (a j + x*d j) * Y j

def subst (a : I → K) (R : I → I → K) (j : I) : K :=
  a j + ∑ i, a i * R i j

theorem pull (a : I → K) (R : I → I → K) (Y : I → K) :
    ∑ j, subst a R j * Y j = ∑ i, a i * change R Y i := by
  simp only [subst, change, add_mul, mul_add, sum_add_distrib, mul_sum, sum_mul, mul_assoc]
  congr 1
  exact sum_comm

theorem edge (a d : I → K) (R : I → I → K) (z : I → K) (x x₀ c : K) (Y : I → K) :
    eval (fun j => subst a R j - x₀*z j) (fun j => subst d R j + z j) x c Y =
      eval a d x c (change R Y) + ∑ j, ((x-x₀)*z j)*Y j := by
  unfold eval
  rw [← pull, add_assoc, ← sum_add_distrib]
  congr 1
  apply sum_congr rfl
  intro j _
  simp only [subst, add_mul, sum_add_distrib, mul_assoc, ← mul_sum]
  ring

/-- All pivot substitutions and all corrections are applied to both slots
at once. For a given class, x₀ is the reference selector pattern. -/
theorem incident (s : Finset H) (a d z : H → I → K) (R : I → I → K)
    (x x₀ c : H → K) (Y : I → K)
    (conserve : ∀ j, ∑ h ∈ s, (x h-x₀ h)*z h j = 0) :
    ∑ h ∈ s, eval (fun j => subst (a h) R j - x₀ h*z h j)
      (fun j => subst (d h) R j + z h j) (x h) (c h) Y =
      ∑ h ∈ s, eval (a h) (d h) (x h) (c h) (change R Y) := by
  simp_rw [edge]
  rw [sum_add_distrib, sum_comm (s := s) (t := univ)]
  simp_rw [← sum_mul, conserve, zero_mul, sum_const_zero, add_zero]

end Correction

#print axioms dichotomy
#print axioms fiber
#print axioms untouched
#print axioms incident

end DenseActive
