import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Data.Rat.Cast.Order
import Mathlib.Tactic.Linarith

/-! Exact induction on two physical operands. The Fourier difference
    kernel in each local list has one signed vector per coset. -/
namespace SignedMass

open Finset
variable {I C : Type} [Fintype I] [Fintype C]

def bilinear (W : I → I → ℚ) (f g : I → ℚ) : ℚ :=
  ∑ a, ∑ b, (f a * g b) * W a b

def coord (s : C → I → ℚ) (f : I → ℚ) (c : C) : ℚ := ∑ a, f a * s c a

theorem gram (W : I → I → ℚ) (s : C → I → ℚ)
    (block : ∀ a b, W a b = ∑ c, s c a * s c b) (f g : I → ℚ) :
    bilinear W f g = ∑ c, coord s f c * coord s g c := by
  unfold bilinear coord
  simp_rw [block, sum_mul, mul_sum]
  rw [sum_comm (s := univ (α := C))]
  apply sum_congr rfl
  intro a _
  rw [sum_comm (s := univ (α := C))]
  apply sum_congr rfl
  intro b _
  exact sum_congr rfl fun c _ => mul_mul_mul_comm _ _ _ _

theorem null (W : I → I → ℚ) (s : C → I → ℚ)
    (block : ∀ a b, W a b = ∑ c, s c a * s c b) (f g : I → ℚ)
    (vanish : bilinear W f f = 0) : bilinear W f g = 0 := by
  rw [gram W s block] at vanish ⊢
  have z := (sum_eq_zero_iff_of_nonneg
    (fun (c : C) (_ : c ∈ univ) => mul_self_nonneg (coord s f c))).mp vanish
  apply sum_eq_zero
  intro c hc
  have h := (mul_eq_zero.mp (z c hc)).elim id id
  rw [h, zero_mul]

/-- A Boolean wire is its own square. Its diagonal pairing therefore
    equals the signed functional of the wire. -/
theorem binary (W : I → I → ℚ) (s : C → I → ℚ)
    (block : ∀ a b, W a b = ∑ c, s c a * s c b)
    (f g : I → ℚ) (a b : Bool)
    (left : a = false → bilinear W f f = 0)
    (right : b = false → bilinear W g g = 0) :
    ((a && b) = false → bilinear W f g = 0) ∧
    ((a || b) = false →
      bilinear W f f + bilinear W g g - bilinear W f g = 0) := by
  have symm : bilinear W f g = bilinear W g f := by
    rw [gram W s block, gram W s block g f]
    exact sum_congr rfl fun c _ => mul_comm _ _
  constructor
  · intro h
    by_cases ha : a = false
    · exact null W s block f g (left ha)
    · have hb : b = false := by cases a <;> simp_all
      rw [symm]
      exact null W s block g f (right hb)
  · intro h
    have ha : a = false := by cases a <;> simp_all
    have hb : b = false := by cases b <;> simp_all
    rw [left ha, right hb, null W s block f g (left ha)]
    simp

#print axioms gram
#print axioms null
#print axioms binary
end SignedMass
