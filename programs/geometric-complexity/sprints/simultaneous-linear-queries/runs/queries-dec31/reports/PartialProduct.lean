import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-! Exact leading term and its survival under tensoring.
The entries can themselves be polynomials. -/
namespace PartialProduct
variable {F : Type*} [CommRing F]

theorem five (x a b c d e f g h i j k l : F) :
    (a + x^2*b)*(h + x^2*f)*j +
    (a + x^2*c)*i*(j - x*l) +
    (a + x^2*d)*(h - x*g)*k +
    (a + x^2*e)*(i + x*g)*(k + x*l) -
    a*(h+i)*(j+k) =
    x^2 * ((a*f*j + a*g*l + b*h*j + c*i*j + d*h*k + e*i*k) +
      x * (-c*i*l - d*g*k + e*i*l + e*g*k + x*(b*f*j + e*g*l))) := by
  ring

theorem tensor {ι : Type*} (s : Finset ι) (x : F) (p t r : ι → F)
    (h : ∀ i ∈ s, p i = x^2 * (t i + x * r i)) :
    ∃ b : F, ∏ i ∈ s, p i = (x^2)^s.card * ((∏ i ∈ s, t i) + x*b) := by
  classical
  induction s using Finset.induction_on with
  | empty => exact ⟨0, by simp⟩
  | @insert i s hi ih =>
    obtain ⟨b, hb⟩ := ih (fun k hk => h k (Finset.mem_insert_of_mem hk))
    refine ⟨t i * b + r i * ((∏ k ∈ s, t k) + x*b), ?_⟩
    rw [Finset.prod_insert hi, h i (Finset.mem_insert_self i s), hb,
        Finset.card_insert_of_not_mem hi, pow_succ, Finset.prod_insert hi]
    ring

#print axioms five
#print axioms tensor
end PartialProduct
