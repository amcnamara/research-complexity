import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.Ring.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

namespace SiteScore

/-- Once unchanged bits are fixed, any collection of compatible inputs
injects into assignments to the changed sites. -/
theorem pinned {ι α : Type*} [Fintype α] (D : Finset ι)
    (x : α → ι → Bool) (h : Function.Injective x)
    (hp : ∀ a b i, i ∉ D → x a i = x b i) :
    Fintype.card α ≤ 2 ^ D.card := by
  classical
  let f : α → (D → Bool) := fun a i => x a i
  have hf : Function.Injective f := by
    intro a b hab
    apply h
    funext i
    by_cases hi : i ∈ D
    · exact congrFun hab ⟨i, hi⟩
    · exact hp a b i hi
  simpa [Fintype.card_fun] using Fintype.card_le_of_injective f hf

theorem cancel (H : ℝ) (k : ℕ) :
    2^k * (2*(2*H)^k) = 2*(4*H)^k := by
  rw [show 4*H = 2*(2*H) by ring, mul_pow (2 : ℝ) (2*H) k]
  ring

#print axioms pinned
#print axioms cancel
end SiteScore
