import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Pi
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace ManyRows
open Finset
variable {I J : Type}

/-- Truncating the number of independent coordinates in each row. -/
theorem cap (s : Finset I) (a : I → ℕ) (k c : ℕ)
    (hc : c ≤ k) (ha : ∀ i ∈ s, a i ≤ k) :
    c * (∑ i ∈ s, a i) ≤ k * ∑ i ∈ s, min c (a i) := by
  rw [mul_sum,mul_sum]
  apply sum_le_sum
  intro i hi
  rcases le_total c (a i) with h|h
  · rw [min_eq_left h,mul_comm k]
    exact Nat.mul_le_mul_left c (ha i hi)
  · rw [min_eq_right h]
    exact Nat.mul_le_mul_right _ hc

/-- If at most h correction coordinates span the corrections, one
    combination annihilates them and retains ones elsewhere. -/
theorem cancel {K E : Type} [Field K] [AddCommGroup E] [Module K E]
    [DecidableEq I] (L : (I → K) →ₗ[K] E) (B : Finset I)
    (span : L (fun _ => 1) ∈ Submodule.span K
      ((fun i => L (fun j => if j = i then 1 else 0)) '' (B : Set I)))
    :
    ∃ x, L x = 0 ∧ ∀ i ∉ B, x i = 1 := by
  classical
  let P : Submodule K (I → K) :=
    { carrier := {x | ∀ i ∉ B, x i = 0}
      zero_mem' := by intros i h; rfl
      add_mem' := by
        intro f g hf hg i hi
        simp only [Pi.add_apply,hf i hi,hg i hi,add_zero]
      smul_mem' := by
        intro a f hf i hi
        simp only [Pi.smul_apply,hf i hi,smul_zero] }
  have hit : L (fun _ => 1) ∈ Submodule.map L P := by
    refine (Submodule.span_le.mpr ?_) span
    rintro _ ⟨i,hi,rfl⟩
    refine ⟨fun j => if j = i then 1 else 0, ?_,rfl⟩
    intro j hj
    exact if_neg (show j ≠ i from fun e => hj (e.symm ▸ hi))
  obtain ⟨y,hy,he⟩ := hit
  refine ⟨(fun _ => 1) - y, ?_, ?_⟩
  · rw [map_sub,he,sub_self]
  · intro i hi
    simp only [Pi.sub_apply,hy i hi,sub_zero]

theorem spread [DecidableEq J] (s : Finset I) (row : I → J)
    (c : ℕ) (limit : ∀ j, (s.filter fun i => row i = j).card ≤ c) :
    s.card ≤ (s.image row).card * c := by
  classical
  have count := sum_card_fiberwise_eq_card_filter s (s.image row) row
  have eq : (s.filter fun i => row i ∈ s.image row) = s :=
    filter_true_of_mem fun i hi => mem_image_of_mem row hi
  rw [eq] at count
  simpa only [count,sum_const,smul_eq_mul] using
    (sum_le_sum (s := s.image row) (fun j _ => limit j))

theorem saving (l d j h c : ℕ)
    (space : 8*c*l ≤ d) (loss : 2*h ≤ j) :
    c * (3*l*j) + c*l*j ≤ d * (j-h) := by
  have h1 := Nat.mul_le_mul space (show j ≤ 2*(j-h) by omega)
  nlinarith

#print axioms cap
#print axioms cancel
#print axioms spread
#print axioms saving
end ManyRows
