import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixedSwitch

/-- For an exposed sum, neither term can have a strict deficit. -/
theorem split_contact {x y u v : ℝ} (hx : x ≤ u) (hy : y ≤ v) :
    x + y = u + v ↔ x = u ∧ y = v := by
  constructor
  · intro h
    constructor <;> linarith
  · rintro ⟨rfl, rfl⟩
    rfl

/-- A point in the positive body, translated back by a unique optimizer,
recovers the original face when it attains the shifted bound. -/
theorem translated {E : Type*} [AddCommGroup E]
    {A B : Set E} {f : E → ℝ} (add : ∀ x y, f (x+y) = f x + f y)
    {u : E} {h : ℝ} (bound : ∀ a ∈ A, f a ≤ h)
    (top : ∀ b ∈ B, f b ≤ f u)
    (unique : ∀ b ∈ B, f b = f u → b = u)
    (x : E) (repr : ∃ a ∈ A, ∃ b ∈ B, x + u = a + b) :
    f x ≤ h ∧ (f x = h → x ∈ A) := by
  obtain ⟨a, ha, b, hb, he⟩ := repr
  have e : f x + f u = f a + f b := by rw [← add, he, add]
  constructor
  · linarith [bound a ha, top b hb]
  · intro eq
    have eb := unique b hb (by linarith [bound a ha, top b hb])
    rw [eb] at he
    exact (add_right_cancel he).symm ▸ ha

/-- The two summand witnesses need not have the same decomposition. -/
theorem sandwich {E : Type*} {Y F : Set E} {w d : E → ℝ} {h : ℝ}
    (incl : F ⊆ Y) (face : ∀ x ∈ F, w x = h)
    (plus : ∀ x ∈ Y, w x + d x ≤ h)
    (minus : ∀ x ∈ Y, w x - d x ≤ h)
    (sharp : ∀ x ∈ Y, w x + d x = h → x ∈ F) :
    (∀ x ∈ Y, w x ≤ h) ∧ {x ∈ Y | w x = h} = F := by
  constructor
  · intro x hx
    linarith [plus x hx, minus x hx]
  · ext x
    constructor
    · rintro ⟨hx, hw⟩
      exact sharp x hx (by linarith [plus x hx, minus x hx])
    · intro hx
      exact ⟨incl hx, face x hx⟩

/-- The four product constraints force a product at either binary endpoint. -/
theorem product_error {x y v : ℝ}
    (a : 0 ≤ v) (b : v ≤ x) (c : v ≤ y) (d : x+y-1 ≤ v) :
    |v| ≤ x ∧ |v-y| ≤ 1-x ∧ |v| ≤ y ∧ |v-x| ≤ 1-y := by
  rw [abs_of_nonneg a, abs_of_nonpos (sub_nonpos.mpr c), abs_of_nonpos (sub_nonpos.mpr b)]
  exact ⟨b, by linarith, c, by linarith⟩

#print axioms split_contact
#print axioms translated
#print axioms sandwich
#print axioms product_error

end MixedSwitch
