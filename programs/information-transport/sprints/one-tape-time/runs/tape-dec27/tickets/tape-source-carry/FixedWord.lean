import Periods

/-!
The weights apply to whole schedules. Average over one fixed product
of segment choices, subtracting the full catalogue separately in each
schedule. No adaptive choice of the final word is needed.
-/
namespace CarryCuts
open Finset
open scoped Classical
noncomputable section
variable {D Q : Type} [Fintype D] [Fintype Q] {r t : ℕ}

theorem affineCount (M : Layers D Q r) (Y : Finset (Fin r → D))
    (cap : 4 * (r * (Fintype.card Q)^2 * t) < Fintype.card D)
    (few : 2*Y.card ≤ t^r) :
    t^r * (4*(parents M).card) ≤
      t^r * Fintype.card D + 6 * Fintype.card D * (words M \ Y).card := by
  by_cases h : 4*(parents M).card ≤ Fintype.card D
  · exact (Nat.mul_le_mul_left _ h).trans (Nat.le_add_right _ _)
  have n := periodCount (t := t) M (by omega)
  have sub : (words M).card ≤ (words M \ Y).card + Y.card :=
    card_le_card_sdiff_add_card
  have c : t^r ≤ 2 * (words M \ Y).card := by omega
  linarith only [Nat.mul_le_mul_left (t^r) (card_le_univ (parents M)),
    Nat.mul_le_mul_left (Fintype.card D) c]

variable {Ω : Type} [Fintype Ω] (w : Ω → ℝ)
def prob (p : Ω → Prop) := ∑ o ∈ univ.filter p, w o

theorem swap {E : Type} [Fintype E] (A : Ω → Finset E) :
    ∑ o, w o * ((A o).card : ℝ) =
      ∑ y, prob w (fun o => y ∈ A o) := by
  have each (o : Ω) : (A o).card = (univ.filter fun y => y ∈ A o).card := by simp
  unfold prob
  conv_lhs => arg 2; ext o; rw [each o]
  simp_rw [← sum_boole,mul_sum,mul_ite,mul_one,mul_zero,sum_filter]
  rw [sum_comm]
  congr! 5

theorem fixedWord (M : Ω → Layers D Q r) (Y : Finset (Fin r → D))
    (cap : 4 * (r * (Fintype.card Q)^2 * t) < Fintype.card D)
    (few : 2*Y.card ≤ t^r) (ht : 0 < t)
    (pos : ∀ o, 0 ≤ w o) (tot : ∑ o, w o = 1)
    (comp : ∀ x, 1/2 ≤ prob w (fun o => x ∈ parents (M o))) :
    ∃ y ∉ Y, (t:ℝ)^r ≤ 6 * (Fintype.card D : ℝ)^r *
      prob w (fun o => y ∈ words (M o)) := by
  have hd : 0 < Fintype.card D := by omega
  haveI : Nonempty D := Fintype.card_pos_iff.mp hd
  let A (o : Ω) := parents (M o)
  let B (o : Ω) := words (M o) \ Y
  let L : ℝ := Fintype.card D
  let T : ℝ := (t:ℝ)^r
  have lp : 0 < L := by unfold L; positivity
  have tp : 0 < T := by unfold T; positivity
  have a : L * (1/2) ≤ ∑ o, w o * ((A o).card : ℝ) := by
    rw [swap]
    simpa [L,A] using sum_le_sum (s := univ) (fun x _ => comp x)
  have b : T ≤ 6 * ∑ o, w o * ((B o).card : ℝ) := by
    have bound (o : Ω) :
        4*T * (w o * (A o).card) ≤ T*L*w o + 6*L * (w o * (B o).card) := by
      have eq : T * (4*((A o).card : ℝ)) ≤ T * L + 6 * L * (B o).card := by
        unfold T L A B
        exact_mod_cast affineCount (t := t) (M o) Y cap few
      linarith only [mul_le_mul_of_nonneg_left eq (pos o)]
    have sumBound := sum_le_sum (s := univ) (fun o _ => bound o)
    rw [sum_add_distrib,← mul_sum,← mul_sum,← mul_sum,tot] at sumBound
    apply le_of_mul_le_mul_left _ lp
    linarith only [sumBound,mul_le_mul_of_nonneg_left a tp.le]
  rw [swap] at b
  have avg : ∑ _y : Fin r → D, T ≤
      ∑ y, 6 * L^r * prob w (fun o => y ∈ B o) := by
    rw [sum_const,nsmul_eq_mul,card_univ,Fintype.card_fun,Fintype.card_fin,
      Nat.cast_pow,← mul_sum,mul_comm 6,mul_assoc]
    exact mul_le_mul_of_nonneg_left b (pow_nonneg lp.le _)
  obtain ⟨y,_,hy⟩ := exists_le_of_sum_le univ_nonempty avg
  have out : y ∉ Y := by
    intro h
    simp [B,h,prob] at hy
    exact (not_le_of_gt tp) hy
  use y,out
  simpa [B,out,T,L] using hy

end
end CarryCuts
#print axioms CarryCuts.affineCount
#print axioms CarryCuts.swap
#print axioms CarryCuts.fixedWord
