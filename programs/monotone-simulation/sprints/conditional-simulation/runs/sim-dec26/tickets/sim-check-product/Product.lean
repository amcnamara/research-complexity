import Containment

/-!
Finite product identities. Probabilities of being a subset of J for every J
determine the law, including the endpoint biases. This permits both merging
exposures and identifying the distribution of a fixed color preimage.
-/
namespace ProductCheck
open Finset
noncomputable section
variable {α β : Type} [Fintype α] [DecidableEq α]

theorem lowerSum (p : ℝ) (J : Finset α) :
    ∑ X ∈ J.powerset, prob p X = (1-p)^(Fintype.card α - J.card) := by
  have sum1 := prod_add (fun _ : α => p) (fun _ => 1-p) J
  simp only [add_sub_cancel, prod_const, one_pow] at sum1
  calc
    _ = (∑ X ∈ J.powerset, p^X.card * (1-p)^(J \ X).card) *
          (1-p)^(Fintype.card α - J.card) := by
      rw [sum_mul]
      refine sum_congr rfl fun X hx => ?_
      have sub := mem_powerset.mp hx
      have := card_le_card sub
      have := card_le_univ J
      rw [card_sdiff sub, mul_assoc, ← pow_add]
      unfold prob
      rw [show J.card - X.card + (Fintype.card α - J.card) = Fintype.card α - X.card by omega]
    _ = _ := by rw [← sum1, one_mul]

theorem below (p : ℝ) (J : Finset α) :
    (∑ X, if X ⊆ J then prob p X else 0) = (1-p)^(Fintype.card α - J.card) := by
  have e : univ.filter (fun X => X ⊆ J) = J.powerset := by ext; simp
  rw [← sum_filter, e, lowerSum]

theorem above (p : ℝ) (J : Finset α) :
    (∑ X, if J ⊆ X then prob p X else 0) = p^J.card := by
  have rhs := below (1-p) Jᶜ
  rw [sub_sub_cancel, card_compl, Nat.sub_sub_self (card_le_univ J)] at rhs
  rw [← rhs]
  let e : Finset α ≃ Finset α :=
    ⟨fun S => Sᶜ, fun S => Sᶜ, compl_compl, compl_compl⟩
  refine Fintype.sum_equiv e _ _ fun X => ?_
  simp only [e, Equiv.coe_fn_mk, compl_subset_compl, prob, card_compl, sub_sub_cancel,
    Nat.sub_sub_self (card_le_univ X)]
  rw [mul_comm]

theorem identify [Fintype β] (w : β → ℝ) (X : β → Finset α) (p : ℝ)
    (h : ∀ J : Finset α, (∑ a, if X a ⊆ J then w a else 0) =
      (1-p)^(Fintype.card α - J.card)) (f : Finset α → ℝ) :
    ∑ a, w a * f (X a) = ∑ S, prob p S * f S := by
  let mass (S : Finset α) := ∑ a, if X a = S then w a else 0
  have prefixSum (J : Finset α) :
      ∑ S ∈ J.powerset, mass S = ∑ S ∈ J.powerset, prob p S := by
    rw [lowerSum, ← h]
    unfold mass
    rw [sum_comm]
    simp
  have exactMass (S : Finset α) : mass S = prob p S := by
    induction S using Finset.strongInductionOn with
    | _ S ih =>
      have hs := prefixSum S
      have self : S ∈ S.powerset := mem_powerset.mpr (Subset.refl _)
      rw [← sum_erase_add _ _ self, ← sum_erase_add _ (prob p) self] at hs
      have rest : ∑ U ∈ S.powerset.erase S, mass U = ∑ U ∈ S.powerset.erase S, prob p U :=
        sum_congr rfl fun U hu => ih U (Finset.ssubset_iff_subset_ne.mpr
          ⟨mem_powerset.mp (mem_erase.mp hu).2, (mem_erase.mp hu).1⟩)
      rw [rest] at hs
      exact add_left_cancel hs
  simp_rw [← exactMass, mass, sum_mul]
  rw [sum_comm]
  simp [ite_mul]

theorem combine (b q p : ℝ) (mix : 1-p = (1-b)*(1-q)) (f : Finset α → ℝ) :
    ∑ S, prob p S * f S = ∑ W, prob b W * ∑ Y, prob q Y * f (W ∪ Y) := by
  let w := fun z : Finset α × Finset α => prob b z.1 * prob q z.2
  let X := fun z : Finset α × Finset α => z.1 ∪ z.2
  have h (J : Finset α) : (∑ a, if X a ⊆ J then w a else 0) =
      (1-p)^(Fintype.card α - J.card) := by
    rw [mix, mul_pow, ← below b J, ← below q J, Fintype.sum_prod_type, sum_mul]
    refine sum_congr rfl fun S _ => ?_
    rw [mul_sum]
    refine sum_congr rfl fun T _ => ?_
    simp only [X, w, union_subset_iff]
    split_ifs <;> simp_all
  rw [← identify w X p h, Fintype.sum_prod_type]
  simp only [w, X, mul_sum, mul_assoc]

theorem compareMiss (bad : Finset α → Prop) [DecidablePred bad] (up : Monotone bad)
    {b : ℝ} (hb : 0 ≤ b) (h1 : b < 1) (n : ℕ)
    (p : ℝ) (enough : n * b ≤ p) (hp : p ≤ 1) (V : Finset α) :
    (∑ S, prob p S * (if bad (V ∪ S) then 0 else 1)) ≤ miss b bad n V := by
  induction n generalizing p V with
  | zero =>
    have hn : 0 ≤ p := by simpa using enough
    rw [miss]
    apply le_trans _ (show (∑ S : Finset α, prob p S * (if bad V then (0:ℝ) else 1)) =
      (if bad V then 0 else 1) by rw [← sum_mul, total, one_mul]).le
    apply sum_le_sum
    intro S _
    apply mul_le_mul_of_nonneg_left _ (nonneg hn hp _)
    by_cases h : bad V
    · rw [if_pos h, if_pos (up subset_union_left h)]
    · rw [if_neg h]
      split <;> norm_num
  | succ n ih =>
    let q := (p-b)/(1-b)
    have gap : 0 < 1-b := by linarith
    have hq : q ≤ 1 := (div_le_iff₀ gap).mpr (by linarith)
    have qfit : n*b ≤ q := by
      rw [Nat.cast_succ] at enough
      apply (le_div_iff₀ gap).mpr
      nlinarith [show (0:ℝ) ≤ n*b*b by positivity]
    have mix : 1-p = (1-b)*(1-q) := by unfold q; field_simp
    rw [combine b q p mix, miss]
    apply sum_le_sum
    intro W _
    apply mul_le_mul_of_nonneg_left _ (nonneg hb h1.le _)
    simp_rw [← union_assoc]
    exact ih _ qfit hq _

#print axioms above
#print axioms identify
#print axioms combine
#print axioms compareMiss
end
end ProductCheck
