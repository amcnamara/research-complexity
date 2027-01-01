import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DirectRidges

theorem single (m total p cross : ℝ) (h : m-total = 0)
    (h' : m-(total+p)+cross=0) : p = cross := by linarith

theorem remove (m total p cross a y : ℝ)
    (h : m-(total+p)+cross=0) (h' : m-(total-a+p)+cross-y=0) :
    y = a := by linarith

theorem shared (m total p q a y : ℝ)
    (h : m-total=0) (h' : m-(total-a+p+q)+(p-a)+(q-a)+y=0) :
    y=a := by linarith

theorem capped (m x t : ℝ) :
    t*x+(1-t)*max (2*x-m) 0 = max (2*x-m) 0 + t*min x (m-x) := by
  rcases le_total x (m-x) with h | h
  · rw [max_eq_right (by linarith : 2*x-m ≤ 0), min_eq_left h]
    ring
  · rw [max_eq_left (by linarith : 0 ≤ 2*x-m), min_eq_right h]
    ring

theorem collapse (d c a m ρ σ : ℝ) (hd : 2*c < d)
    (h : (d-2*c+a)*ρ + a*(m-ρ) + (c-a)*σ + (c-a)*(m-σ) = c*m) :
    ρ=0 := by
  have h' : (d-2*c)*ρ = 0 := by linarith
  exact (mul_eq_zero.mp h').resolve_left (by linarith)

theorem scaled (x y : ℝ) (h : x-y=0) (h' : x-2*y=0) :
    x=0 ∧ y=0 := by constructor <;> linarith

theorem sectionChange (h r la ε t : ℝ) (x : ℝ) (hx : h-x=r)
    (hr : 0 < r) : h - (h + t/r * (x-h) - ε*la) = t+ε*la := by
  rw [show x-h = -r by linarith, mul_neg, div_mul_cancel₀ _ hr.ne']
  ring

theorem relation {I J : Type*} [Nonempty I] [Nonempty J] (a : I → ℝ) (b : J → ℝ)
    (t : ℝ) (ht : 0 < t) (h : ∀ i j, t*a i + t*b j = 0) :
    ∃ c : ℝ, (∀ i, a i = c) ∧ (∀ j, b j = -c) := by
  obtain ⟨i⟩ := ‹Nonempty I›
  obtain ⟨j⟩ := ‹Nonempty J›
  have h' (i' : I) (j' : J) : a i'+b j'=0 := by
    have e := h i' j'
    rw [← mul_add] at e
    exact (mul_eq_zero.mp e).resolve_left ht.ne'
  exact ⟨a i, fun k => by linarith [h' i j, h' k j], fun l => by linarith [h' i l]⟩

#print axioms single
#print axioms remove
#print axioms shared
#print axioms capped
#print axioms collapse
#print axioms scaled
#print axioms sectionChange
#print axioms relation
end DirectRidges
