import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

namespace FourVertex

open Finset

theorem nearBasis {A B : Type} [Fintype A] [Fintype B] [DecidableEq A]
    (v : A → B → ℝ) (w : A → (B → ℝ) →ₗ[ℝ] ℝ)
    (ε : ℝ) (hε : Fintype.card A * ε < 1)
    (he : ∀ i j, |w i (v j) - (if j = i then 1 else 0)| ≤ ε) :
    Fintype.card A ≤ Fintype.card B := by
  have h : LinearIndependent ℝ v := by
    rw [Fintype.linearIndependent_iff]
    intro r hr k
    obtain ⟨i, _, hi⟩ := exists_max_image univ (fun j => |r j|) ⟨k, mem_univ k⟩
    have hsum : ∑ j, r j * (w i (v j) - (if j = i then 1 else 0)) = -r i := by
      have hh := congrArg (w i) hr
      simp only [map_sum, map_smul, smul_eq_mul, map_zero] at hh
      simp [mul_sub, sum_sub_distrib, hh]
    have bound : |r i| ≤ ∑ _ : A, |r i| * ε := by
      calc
        _ = |∑ j, r j * (w i (v j) - (if j = i then 1 else 0))| := by
          rw [hsum, abs_neg]
        _ ≤ _ := by
          refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun j hj => ?_)
          rw [abs_mul]
          exact mul_le_mul (hi j hj) (he i j) (abs_nonneg _) (abs_nonneg _)
    simp only [sum_const, card_univ, nsmul_eq_mul] at bound
    apply abs_eq_zero.mp
    refine le_antisymm ?_ (abs_nonneg _)
    have hr0 : |r i| ≤ 0 := by
      by_contra! hh
      nlinarith [mul_lt_mul_of_pos_left hε hh]
    exact (hi k (mem_univ k)).trans hr0
  simpa using h.fintype_card_le_finrank

theorem siteCharge (p c h d L g t : ℝ)
    (hd : 0 ≤ d) (hh : d ≤ h)
    (ht : t ≤ c) (ht' : t ≤ p+L)
    (hg : L*d ≤ g) :
    p*(h-d)-g ≤ (p-t)*h+c*(h-d) := by
  nlinarith [mul_le_mul_of_nonneg_right ht' hd,
    mul_le_mul_of_nonneg_right ht (sub_nonneg.mpr hh)]

theorem entropy (n H D K U S : ℝ)
    (h : 2*H ≤ 2*D + K+S+U)
    (h' : K+S+U ≤ (2-28/100)*(25/12)*n+(28/100)*H) :
    H ≤ (25/12)*n + (50/43)*D := by
  linarith

theorem message (n H D J : ℝ)
    (h : 3*n-D ≤ H)
    (h' : H ≤ J + (25/12)*n + (50/43)*D) :
    11/12*n ≤ J + (93/43)*D := by
  linarith

/-- A designated edge and agreement bits suffice to recover the original
    local state even when the switch location is not recorded. -/
theorem recoverSwitch {α β : Type} (legal : α → Prop)
    (projection : α → β) (recov : β → α)
    (recover : ∀ x, legal x → recov (projection x) = x)
    (x w : α) (hx : legal x)
    (h : projection w = projection x) [DecidablePred legal] :
    (if legal w then w else recov (projection w)) = x := by
  have hw : recov (projection w) = x := (congrArg recov h).trans (recover x hx)
  split
  · exact (recover w ‹legal w›).symm.trans hw
  · exact hw

/-- Average the two pinned entropies, paying the divergence after projection. -/
theorem pinned (a b n m D c L v : ℝ)
    (hc : 0 ≤ c) (hL : L ≤ 2*D)
    (h : 2*(a-b) ≤ 2*(n-m)+m*v+c*L) :
    a ≤ b+n+(v/2-1)*m+c*D := by
  nlinarith [mul_le_mul_of_nonneg_left hL hc]

#print axioms recoverSwitch
#print axioms pinned
#print axioms nearBasis
#print axioms siteCharge
#print axioms entropy
#print axioms message

end FourVertex
