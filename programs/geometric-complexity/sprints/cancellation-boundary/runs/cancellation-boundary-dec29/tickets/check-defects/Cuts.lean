import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Powerset

/-! A bound on the span of the image of the crossing pairs for every cut
bounds the whole pair span. Apply this in the quotient by all witnessed masks. -/

namespace DefectCuts
open Finset Module
variable {I E V : Type} [Fintype I] [DecidableEq I] [Fintype E]
  [AddCommGroup V] [Module ℝ V]

def flip (i : I) (f : I → Bool) (k : I) := if k = i then !(f k) else f k

theorem half (i j : I) (hij : i ≠ j) :
    2 * (∑ f : I → Bool, if f i ≠ f j then 1 else 0) = Fintype.card (I → Bool) := by
  have inv : Function.Involutive (flip i) := by
    intro f
    funext k
    by_cases h : k = i <;> simp [flip,h]
  let e : (I → Bool) ≃ (I → Bool) := ⟨flip i, flip i, inv, inv⟩
  let hit (f : I → Bool) : ℕ := if f i ≠ f j then 1 else 0
  have split (f : I → Bool) : hit f + hit (e f) = 1 := by
    change hit f + hit (flip i f) = 1
    cases hi : f i <;> cases hj : f j <;> simp [hit,flip,hi,hj,hij.symm]
  change 2 * ∑ f, hit f = _
  rw [two_mul]
  calc
    _ = (∑ f, hit f) + ∑ f, hit (e f) := by rw [Equiv.sum_comp e hit]
    _ = _ := by simp [← sum_add_distrib,split]

theorem average (s t : E → I) (ne : ∀ e, s e ≠ t e) (b : ℕ)
    (h : ∀ f : I → Bool, (univ.filter fun e => f (s e) ≠ f (t e)).card ≤ b) :
    Fintype.card E ≤ 2*b := by
  let hit (f : I → Bool) (e : E) : ℕ := if f (s e) ≠ f (t e) then 1 else 0
  have cap (f : I → Bool) : ∑ e, hit f e ≤ b := by
    have eq : ∑ e, hit f e = (univ.filter fun e => f (s e) ≠ f (t e)).card := by
      unfold hit
      rw [← sum_filter]
      simp
    exact eq.trans_le (h f)
  let K := Fintype.card (I → Bool)
  have pos : 0 < K := Fintype.card_pos
  apply le_of_mul_le_mul_right _ pos
  calc
    _ = ∑ _ : E, K := by simp
    _ = ∑ e, 2 * ∑ f, hit f e := sum_congr rfl fun e _ => (half (s e) (t e) (ne e)).symm
    _ = 2 * ∑ f, ∑ e, hit f e := by rw [← mul_sum, sum_comm]
    _ ≤ 2 * ∑ _ : I → Bool, b := Nat.mul_le_mul_left _ (sum_le_sum fun f _ => cap f)
    _ = _ := by simp [K]; ring

/-- The vectors may have arbitrary dependencies. Only a basis subset is
counted, so the bounds for crossing pairs need not refer to the same basis. -/
theorem allPairs [FiniteDimensional ℝ V] (s t : E → I) (ne : ∀ e, s e ≠ t e)
    (v : E → V) (b : ℕ)
    (h : ∀ f : I → Bool, finrank ℝ (Submodule.span ℝ
        (v '' {e | f (s e) ≠ f (t e)})) ≤ b) :
    finrank ℝ (Submodule.span ℝ (Set.range v)) ≤ 2*b := by
  classical
  obtain ⟨J,a,ha,hspan,hi⟩ := exists_linearIndependent' ℝ v
  letI : Fintype J := Fintype.ofInjective a ha
  rw [← hspan, finrank_span_eq_card hi]
  apply average (s ∘ a) (t ∘ a) (fun e => ne (a e))
  intro f
  let T := univ.filter fun e : J => f (s (a e)) ≠ f (t (a e))
  let w := (v ∘ a) ∘ (Subtype.val : ↥T → J)
  have li : LinearIndependent ℝ w := hi.comp _ Subtype.val_injective
  have inc : Set.range w ⊆ v '' {e | f (s e) ≠ f (t e)} := by
    rintro _ ⟨j,rfl⟩
    exact ⟨a j, (mem_filter.mp j.property).2, rfl⟩
  change T.card ≤ b
  rw [← Fintype.card_coe, ← finrank_span_eq_card li]
  exact (Submodule.finrank_mono (Submodule.span_mono inc)).trans (h f)

#print axioms half
#print axioms average
#print axioms allPairs

end DefectCuts
