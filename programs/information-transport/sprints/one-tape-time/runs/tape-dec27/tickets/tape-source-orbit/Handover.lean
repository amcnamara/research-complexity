import Trade

/-!
Late means the preliminary phase reads beyond the common prefix.
The same donor and schedule must pay both the identification charge
and the charge for all remaining observations.
-/
namespace OrbitTrade
open Finset
open scoped Classical
noncomputable section

variable {Ω : Type} [Fintype Ω]

private theorem onSchedule (P : Fin 3 → Prop) (late : Prop) :
    6 * #{i | P i} ≤ 6 +
      3 * #((univ : Finset (Fin 3)).offDiag.filter (fun e => ¬late ∧ P e.1 ∧ P e.2)) +
      4 * #{i | P i ∧ late} := by
  by_cases h : late
  · have le := card_le_univ (univ.filter fun i => P i)
    simp only [Fintype.card_fin] at le
    simp only [h,and_true]
    omega
  · have le := surplus (L := 3) (q := 1) (by decide) (fun i _ => P i)
    have ct : 2 * #{i | P i} ≤ 2 +
        #((univ : Finset (Fin 3)).offDiag.filter (fun e => P e.1 ∧ P e.2)) := by
      convert le using 1
      · simp [active]
      · congr 2
        ext e
        simp [together]
    simp only [h,not_false_eq_true,true_and]
    omega

theorem lateAcceptance (w : Ω → ℝ) (pos : ∀ o, 0 ≤ w o) (tot : ∑ o, w o = 1)
    (P : Ω → Fin 3 → Prop) (late : Ω → Prop) (ρ : ℝ)
    (comp : ∀ i, 1/2 ≤ mass w (fun o => P o i))
    (pair : ∀ i j, i ≠ j → mass w (fun o => ¬late o ∧ P o i ∧ P o j) ≤ 2*ρ) :
    ∃ i, 1/4 - 3*ρ ≤ mass w (fun o => P o i ∧ late o) := by
  let E := (univ : Finset (Fin 3)).offDiag
  let Q (o : Ω) (e : Fin 3 × Fin 3) := ¬late o ∧ P o e.1 ∧ P o e.2
  let R (o : Ω) (i : Fin 3) := P o i ∧ late o
  have step (o : Ω) :
      6 * (w o * (#{i | P o i} : ℝ)) ≤ 6*w o +
      3 * (w o * (#{e ∈ E | Q o e} : ℝ)) + 4 * (w o * (#{i | R o i} : ℝ)) := by
    have le : 6 * (#{i | P o i} : ℝ) ≤ 6 +
        3 * (#{e ∈ E | Q o e} : ℝ) + 4 * (#{i | R o i} : ℝ) := by
      unfold E Q R
      exact_mod_cast onSchedule (P o) (late o)
    linarith only [mul_le_mul_of_nonneg_left le (pos o)]
  have all := sum_le_sum (s := univ) (fun o _ => step o)
  simp only [sum_add_distrib,← mul_sum,tot] at all
  have dcQ : ∑ o, w o * (#{e ∈ E | Q o e} : ℝ) =
      ∑ e ∈ E, mass w (fun o => Q o e) := by
    convert doubleCount w E Q using 1
    apply sum_congr rfl
    intro o _
    congr 3
    ext e
    simp
  have dcR : ∑ o, w o * (#{i | R o i} : ℝ) =
      ∑ i, mass w (fun o => R o i) := by
    convert doubleCount w univ R using 1
    apply sum_congr rfl
    intro o _
    congr 3
    ext i
    simp
  rw [doubleCount w _ P,dcQ,dcR] at all
  have pp : (3:ℝ)/2 ≤ ∑ i, mass w (fun o => P o i) := by
    have j := sum_le_sum (s := univ) (fun i _ => comp i)
    norm_num [sum_const] at j
    linarith
  have bound : ∑ e ∈ E, mass w (fun o => Q o e) ≤ 12*ρ := by
    have b := sum_le_sum (s := E) (fun e he => pair e.1 e.2 (mem_offDiag.mp he).2.2)
    have ec : E.card = 6 := by unfold E; rw [offDiag_card]; decide
    rw [sum_const,ec,nsmul_eq_mul] at b
    unfold Q
    norm_num at b
    linarith
  have av : ∑ _i : Fin 3, (1/4-3*ρ) ≤ ∑ i, mass w (fun o => R o i) := by
    rw [sum_const,nsmul_eq_mul,card_univ,Fintype.card_fin]
    norm_num
    linarith
  obtain ⟨i,_,hi⟩ := exists_le_of_sum_le univ_nonempty av
  exact ⟨i,hi⟩

theorem sameRun (w : Ω → ℝ) (pos : ∀ o, 0 ≤ w o) (tot : ∑ o, w o = 1)
    (P : Ω → Fin 3 → Prop) (late : Ω → Prop) (wide : Ω → Fin 3 → Prop) (ρ : ℝ)
    (comp : ∀ i, 1/2 ≤ mass w (fun o => P o i))
    (pair : ∀ i j, i ≠ j → mass w (fun o => ¬late o ∧ P o i ∧ P o j) ≤ 2*ρ)
    (short : ∀ i, mass w (fun o => P o i ∧ ¬wide o i) ≤ ρ) :
    ∃ i, 1/4 - 4*ρ ≤ mass w (fun o => P o i ∧ late o ∧ wide o i) := by
  obtain ⟨i,good⟩ := lateAcceptance w pos tot P late ρ comp pair
  have bound := unionBound w pos (fun o => P o i ∧ late o)
    (fun o => P o i ∧ late o ∧ wide o i) (fun o => P o i ∧ ¬wide o i) (by
      intro o h
      by_cases hh : wide o i
      · exact Or.inl ⟨h.1,h.2,hh⟩
      exact Or.inr ⟨h.1,hh⟩)
  exact ⟨i,by linarith only [good,bound,short i]⟩

end
end OrbitTrade
#print axioms OrbitTrade.lateAcceptance
#print axioms OrbitTrade.sameRun
