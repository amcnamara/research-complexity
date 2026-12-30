import Mathlib.Data.Real.Basic
import Mathlib.Logic.Equiv.Basic
import Mathlib.Tactic.Linarith

/-! The same summand h is held fixed for all the competing continuations.
Only the sum image has to admit the indicated swap. -/
namespace TreeContinuation

variable {I : Type*} [LinearOrder I] {P Y : Set (I → ℝ)} {p h y : I → ℝ} {a b : I}

def best (S : Set (I → ℝ)) (v : I → ℝ) (i : I) :=
  ∀ z ∈ S, (∀ j < i, z j = v j) → z i ≤ v i

theorem inheritPrefix (add : ∀ q ∈ P, q + h ∈ Y) (rep : y = p + h)
    (opt : ∀ i < a, best Y y i) : ∀ i < a, best P p i := by
  intro i hi q hq same
  have v := opt i hi (q + h) (add q hq) (by
    intro j hj
    rw [rep, Pi.add_apply, Pi.add_apply, same j hj])
  rw [rep, Pi.add_apply, Pi.add_apply] at v
  exact le_of_add_le_add_right v

/-- The sum cannot dilute the gap certified by two different continuations
of the same prefix. The second continuation is swapped only after addition. -/
theorem gap (ab : a < b) (add : ∀ q ∈ P, q + h ∈ Y) (rep : y = p + h)
    (symm : ∀ z ∈ Y, z ∘ Equiv.swap a b ∈ Y)
    (opt : ∀ i ≤ a, best Y y i) (hp : p ∈ P) (d : ℝ)
    (cert : ∀ v ∈ P, (∀ i < a, best P v i) →
      ∃ q ∈ P, ∃ r ∈ P, (∀ i < a, q i = v i ∧ r i = v i) ∧
        d ≤ q a + r b - (v a + v b)) :
    d ≤ y a - y b := by
  obtain ⟨q, hq, r, hr, same, bound⟩ :=
    cert p hp (inheritPrefix add rep (fun i hi => opt i hi.le))
  have left := opt a le_rfl (q + h) (add q hq) (by
    intro i hi
    rw [rep, Pi.add_apply, Pi.add_apply, (same i hi).1])
  have right := opt a le_rfl ((r + h) ∘ Equiv.swap a b) (symm _ (add r hr)) (by
    intro i hi
    rw [Function.comp_apply, Equiv.swap_apply_of_ne_of_ne hi.ne (hi.trans ab).ne,
        rep, Pi.add_apply, Pi.add_apply, (same i hi).2])
  rw [Pi.add_apply] at left
  rw [Function.comp_apply, Equiv.swap_apply_left, Pi.add_apply] at right
  have ya : y a = p a + h a := by rw [rep, Pi.add_apply]
  have yb : y b = p b + h b := by rw [rep, Pi.add_apply]
  linarith only [left, right, bound, ya, yb]

#print axioms inheritPrefix
#print axioms gap

end TreeContinuation
