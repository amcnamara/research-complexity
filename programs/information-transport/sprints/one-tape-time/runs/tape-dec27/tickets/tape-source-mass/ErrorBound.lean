import Mixture

/-!
Combining the row estimate for each fixed machine with the per-word cap.
No restriction on the number of schedules, or on overlap between them.
-/
namespace Transport
open Adaptive Finset
open scoped Classical
noncomputable section

variable {N n C d : ℕ} {Ω S : Type} [Fintype Ω] [Fintype S]
    {w : Ω → ℝ} {A : Ω → Finset (Word N)} {Y : Finset (Word N)} {ρ : ℝ}
    {X : S → Word N}

def inflation (N n C : ℕ) : ℝ := 2 * ((N:ℝ)+1)^(C/(15*n)) * 2^(C+1)

theorem mixMass (pos : ∀ r, 0 ≤ w r) (unit : ∑ r, w r = 1) (nn : 0 ≤ ρ)
    (cap : ∀ y, y ∉ Y → ∑ r ∈ univ.filter (fun r => y ∈ A r), w r ≤ ρ)
    (rare : ∀ r, #{s | X s ∈ A r ∧ ¬near (X s) (A r) Y n C} * 2^d ≤ Fintype.card S) :
    (∑ r, w r * (#{s | X s ∈ A r} : ℝ)) * 2^d ≤
      (Fintype.card S : ℝ) * (1 + inflation N n C * ρ * 2^d) := by
  let D : ℝ := Fintype.card S
  let few (r : Ω) := univ.filter fun s => X s ∈ A r ∧ ¬near (X s) (A r) Y n C
  let dense (r : Ω) := univ.filter fun s => near (X s) (A r) Y n C
  have small : (∑ r, w r * ((few r).card : ℝ)) * 2^d ≤ D := by
    rw [sum_mul]
    calc
      _ ≤ ∑ r, w r * D := by
        apply sum_le_sum
        intro r _
        rw [mul_assoc]
        have bound : ((few r).card : ℝ)*2^d ≤ D := by unfold D; exact_mod_cast rare r
        exact mul_le_mul_of_nonneg_left bound (pos r)
      _ = _ := by rw [← sum_mul,unit,one_mul]
  have freq : (∑ r, w r * ((dense r).card : ℝ)) ≤ D * (inflation N n C * ρ) := by
    apply le_trans (exchange w univ (fun r s => near (X s) (A r) Y n C)).le
    calc
      _ ≤ ∑ _s : S, inflation N n C * ρ := by
        apply sum_le_sum
        intro s _
        rw [inflation,mul_assoc _ _ ρ]
        exact masks (X s) n C pos nn cap
      _ = _ := by rw [sum_const,card_univ,nsmul_eq_mul]
  have split : ∀ r, #{s | X s ∈ A r} ≤ (few r).card + (dense r).card := by
    intro r
    apply le_trans _ (card_union_le (few r) (dense r))
    apply card_le_card
    intro s hs
    by_cases h : near (X s) (A r) Y n C
    · exact mem_union_right _ (mem_filter.mpr ⟨mem_univ _,h⟩)
    · exact mem_union_left _ (mem_filter.mpr ⟨mem_univ _,(mem_filter.mp hs).2,h⟩)
  calc
    _ ≤ (∑ r, w r * (((few r).card : ℝ) + ((dense r).card : ℝ))) * 2^d := by
      apply mul_le_mul_of_nonneg_right _ (by positivity)
      apply sum_le_sum
      exact fun r _ => mul_le_mul_of_nonneg_left (by exact_mod_cast split r) (pos r)
    _ ≤ D + (D * (inflation N n C * ρ)) * 2^d := by
      simp_rw [mul_add, sum_add_distrib, add_mul]
      exact add_le_add small (mul_le_mul_of_nonneg_right freq (by positivity))
    _ = _ := by unfold D; ring

theorem errorBound {Q : Type} [Fintype Q] {b L k K P B H : ℕ}
    (width : Width Q (L+N) N b (3*n)) (hb : 0 < b) (hk : 0 < k)
    (yes : Y.card ≤ 2^H) (posP : 0 < P) (pn : P ≤ n) (limit : 2*k ≤ K*P)
    (sp : rowSpread X P K (Fintype.card S))
    (costBound : loss (L+N) N b k (3*n) d ≤ B) (fit : B + H < N)
    (M : Ω → Machine Q) (paths : ∀ r y, y ∈ A r → fast (M r) L y)
    (closed : ∀ r y, accepts (M r) y → y ∈ A r)
    (pos : ∀ r, 0 ≤ w r) (unit : ∑ r, w r = 1) (nn : 0 ≤ ρ)
    (cap : ∀ y, y ∉ Y → ∑ r ∈ univ.filter (fun r => y ∈ A r), w r ≤ ρ) :
    (∑ r, w r * (#{s | X s ∈ A r} : ℝ)) * 2^d ≤
      (Fintype.card S : ℝ) * (1 + inflation N n (allowance N B H k) * ρ * 2^d) :=
  mixMass pos unit nn cap fun r =>
    rowMass width hb hk yes posP pn limit sp costBound fit (paths r) (closed r)

end
end Transport

#print axioms Transport.mixMass
#print axioms Transport.errorBound
