import LocalMass
import Mathlib.Data.Real.Basic

/-!
All probabilities below are finite real sums. A single schedule has one
weight across all words. The cap is assumed for individual NO words.
-/
namespace Transport
open Adaptive Finset
open scoped Classical
noncomputable section

variable {N n C d : ℕ} {Ω I S : Type} [Fintype Ω]
    {w : Ω → ℝ} {A : Ω → Finset (Word N)} {Y : Finset (Word N)} {ρ : ℝ}

theorem zoneBound (x : Word N) (J : Finset (Fin N)) : (zone x J).card ≤ 2^J.card := by
  let f : ↥(zone x J) → (↥J → Bool) := fun y i => y.val i.val
  have inj : Function.Injective f := by
    intro y v e
    apply Subtype.ext
    funext i
    by_cases h : i ∈ J
    · exact congrFun e ⟨i,h⟩
    · exact ((mem_filter.mp y.property).2 i h).trans ((mem_filter.mp v.property).2 i h).symm
  simpa only [Fintype.card_coe,Fintype.card_fun,Fintype.card_bool] using
    Fintype.card_le_of_injective f inj

theorem exchange (w : Ω → ℝ) (s : Finset I) (R : Ω → I → Prop)
    [∀ r i, Decidable (R r i)] :
    (∑ r, w r * (#{i ∈ s | R r i} : ℝ)) =
      ∑ i ∈ s, ∑ r ∈ univ.filter (fun r => R r i), w r := by
  simp_rw [← sum_boole, mul_sum, mul_ite, mul_one, mul_zero, sum_filter]
  exact sum_comm

theorem oneMask (x : Word N) (J : Finset (Fin N)) (C : ℕ)
    (pos : ∀ r, 0 ≤ w r) (nn : 0 ≤ ρ)
    (cap : ∀ y, y ∉ Y → ∑ r ∈ univ.filter (fun r => y ∈ A r), w r ≤ ρ) :
    ∑ r ∈ univ.filter (fun r => rich x (A r) Y C J), w r ≤ 2^(C+1)*ρ := by
  let D := zone x J \ Y
  have count : D.card ≤ 2^J.card := (card_le_card sdiff_subset).trans (zoneBound x J)
  let f (r : Ω) := #{y ∈ D | y ∈ A r}
  have h : ∑ r, w r * (f r : ℝ) ≤ 2^J.card * ρ := by
    have hh := exchange w D (fun r y => y ∈ A r)
    apply le_trans hh.le
    calc
      _ ≤ ∑ _y ∈ D, ρ := sum_le_sum fun y hy => cap y (mem_sdiff.mp hy).2
      _ = (D.card : ℝ) * ρ := by rw [sum_const,nsmul_eq_mul]
      _ ≤ _ := mul_le_mul_of_nonneg_right (by exact_mod_cast count) nn
  apply le_of_mul_le_mul_right _ (show 0 < (2:ℝ)^J.card by positivity)
  rw [sum_filter,sum_mul]
  calc
    _ ≤ ∑ r, w r * (f r : ℝ) * 2^(C+1) := by
      apply sum_le_sum
      intro r _
      have hp := pos r
      split
      · rename_i hr
        have eq : (zone x J ∩ A r) \ Y = D.filter fun y => y ∈ A r := by
          ext y
          simp [D,and_assoc,and_comm,and_left_comm]
        unfold rich at hr
        rw [eq] at hr
        have b : (2:ℝ)^J.card ≤ (f r : ℝ) * 2^(C+1) := by exact_mod_cast hr
        rw [mul_assoc]
        exact mul_le_mul_of_nonneg_left b hp
      · rw [zero_mul]
        positivity
    _ ≤ (2^J.card * ρ) * 2^(C+1) := by
      rw [← sum_mul]
      exact mul_le_mul_of_nonneg_right h (by positivity)
    _ = _ := by ring

theorem masks (x : Word N) (n C : ℕ) (pos : ∀ r, 0 ≤ w r) (nn : 0 ≤ ρ)
    (cap : ∀ y, y ∉ Y → ∑ r ∈ univ.filter (fun r => y ∈ A r), w r ≤ ρ) :
    ∑ r ∈ univ.filter (fun r => near x (A r) Y n C), w r ≤
      2 * ((N:ℝ)+1)^(C/(15*n)) * (2^(C+1)*ρ) := by
  let U := library N (C/(15*n))
  calc
    _ ≤ ∑ r, ∑ J ∈ U, if rich x (A r) Y C J then w r else 0 := by
      rw [sum_filter]
      apply sum_le_sum
      intro r _
      have nonneg (J) (_ : J ∈ U) : (0:ℝ) ≤ if rich x (A r) Y C J then w r else 0 :=
        by split <;> simp [pos]
      split
      · rename_i h
        obtain ⟨J,hJ,hr⟩ := h
        simpa only [if_pos hr] using single_le_sum nonneg hJ
      · exact sum_nonneg nonneg
    _ ≤ ∑ _J ∈ U, 2^(C+1)*ρ := by
      rw [sum_comm]
      apply sum_le_sum
      intro J _
      rw [← sum_filter]
      exact oneMask x J C pos nn cap
    _ ≤ _ := by
      rw [sum_const,nsmul_eq_mul]
      exact mul_le_mul_of_nonneg_right (by exact_mod_cast librarySize N (C/(15*n)))
        (by positivity)

end
end Transport

#print axioms Transport.oneMask
#print axioms Transport.masks
