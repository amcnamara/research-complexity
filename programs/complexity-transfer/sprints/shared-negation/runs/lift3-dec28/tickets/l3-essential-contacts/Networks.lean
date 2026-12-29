import Mathlib.Data.Nat.Basic
import Mathlib.Order.Monotone.Basic

namespace Networks
variable {X Y : Type} [Preorder X] [Preorder Y]

/-- A later positive use of any previously certified signals
respects the two extremal evaluations of the preceding network. -/
theorem step (f g : X → Y) (c : X → Y) (x y z : X)
    (lo : x ≤ y) (hi : y ≤ z) (left : Monotone f) (right : Monotone g)
    (between : f y ≤ c y ∧ c y ≤ g y) :
    f x ≤ c y ∧ c y ≤ g z :=
  ⟨(left lo).trans between.1, between.2.trans (right hi)⟩

/-- Scalar outputs let one store a greatest value with one local witness. -/
theorem greatest {I : Type} (opt : I → Prop) (v : I → Prop)
    (nonempty : ∃ i, opt i) :
    ∃ i, opt i ∧ ∀ j, opt j → v j → v i := by
  by_cases h : ∃ i, opt i ∧ v i
  · obtain ⟨i,a,b⟩ := h
    exact ⟨i,a,fun _ _ _ => b⟩
  · obtain ⟨i,a⟩ := nonempty
    exact ⟨i,a,fun j b c => False.elim (h ⟨j,b,c⟩)⟩

theorem splice (i k s b f : ℕ) (smaller : i < k) (bit : b ≤ 1) :
    max (2*i+b) (2*(k+s)+f) = 2*(k+s)+f ∧
    max (i+b) (k+f) = k+f := by
  constructor <;> exact max_eq_right (by omega)

theorem half_bin (r t k i w : ℕ)
    (inner : r ≤ t) (low : (2*w)*i ≤ r)
    (high : t < w*(k+1)) (retained : 1 ≤ k) : i < k := by
  by_contra h
  have le := Nat.mul_le_mul_left w (show k+1 ≤ 2*i by omega)
  have comm : w*(2*i) = 2*w*i := by rw [← Nat.mul_assoc,Nat.mul_comm w 2]
  rw [comm] at le
  omega

theorem ranges (k s r n b : ℕ) (kh : k < r) (sh : s < n) (bit : b ≤ 1) :
    k+s ≤ r+n-2 ∧ 2*(k+s)+b ≤ 2*(r+n-1)-1 := by omega

theorem incompatible : (∃ a : Bool, a = true) ∧ (∃ a : Bool, a = false) ∧
    ¬∃ a : Bool, a = true ∧ a = false := by
  exact ⟨⟨true,rfl⟩,⟨false,rfl⟩,fun ⟨_,h,g⟩ => Bool.noConfusion (h.symm.trans g)⟩

#print axioms step
#print axioms greatest
#print axioms splice
#print axioms half_bin
#print axioms ranges
#print axioms incompatible
end Networks
