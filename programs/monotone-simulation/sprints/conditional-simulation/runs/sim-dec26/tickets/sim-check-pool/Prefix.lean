import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Nat.Choose.Bounds
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/- A path in the full input tree fixes answers to distinct queries.
   Orient each graph edge canonically. The estimate also works for
   ordered pairs. No independence assumption is imposed on the endpoints. -/
namespace PoolPrefix
open Finset

variable {V : Type} [DecidableEq V]

def ends (Q : Finset (V × V)) : Finset V :=
  Q.image Prod.fst ∪ Q.image Prod.snd

def free (Q : Finset (V × V)) (A : Finset V) := Q ∩ (A ×ˢ A)

theorem fewFree (Q : Finset (V × V)) (A : Finset V) :
    (free Q A).card ≤ (ends (free Q A)).card ^ 2 := by
  let R := free Q A
  have h : R ⊆ ends R ×ˢ ends R := by
    intro e he
    exact mem_product.mpr ⟨mem_union_left _ (mem_image_of_mem Prod.fst he),
      mem_union_right _ (mem_image_of_mem Prod.snd he)⟩
  simpa only [card_product, sq] using card_le_card h

theorem firstHit (Q : Finset (V × V)) (last : V × V) (A : Finset V) (s : ℕ)
    (before : (ends (free Q A)).card < s)
    (after : s ≤ (ends (free (insert last Q) A)).card) :
    (free (insert last Q) A).card ≤ s^2 ∧
    ∃ T ∈ (ends (insert last Q)).powersetCard s, T ⊆ A := by
  constructor
  · have h : free (insert last Q) A ⊆ insert last (free Q A) := by
      intro e he
      obtain ⟨hm, ha⟩ := mem_inter.mp he
      rcases mem_insert.mp hm with rfl | hin
      · exact mem_insert_self _ _
      · exact mem_insert_of_mem (mem_inter.mpr ⟨hin, ha⟩)
    have b := (card_le_card h).trans (card_insert_le _ _)
    have l := fewFree Q A
    have g := Nat.pow_le_pow_left before 2
    nlinarith
  · obtain ⟨T, ht, size⟩ := exists_subset_card_eq after
    have sub : T ⊆ ends (insert last Q) ∩ A := by
      intro v hv
      rcases mem_union.mp (ht hv) with l | r
      · obtain ⟨e, he, rfl⟩ := mem_image.mp l
        obtain ⟨h, k⟩ := mem_inter.mp he
        exact mem_inter.mpr ⟨mem_union_left _ (mem_image_of_mem _ h), (mem_product.mp k).1⟩
      · obtain ⟨e, he, rfl⟩ := mem_image.mp r
        obtain ⟨h, k⟩ := mem_inter.mp he
        exact mem_inter.mpr ⟨mem_union_right _ (mem_image_of_mem _ h), (mem_product.mp k).2⟩
    exact ⟨T, mem_powersetCard.mpr ⟨sub.trans inter_subset_left, size⟩,
      sub.trans inter_subset_right⟩

-- prob e is the probability of the particular answer in this prefix.
theorem pathChange (Q : Finset (V × V)) (A : Finset V) (s : ℕ)
    (small : (free Q A).card ≤ s^2)
    (prob : V × V → ℝ) (floor : ∀ e, 1 ≤ 8 * prob e) :
    (∏ e ∈ Q \ free Q A, prob e) ≤ 8^(s^2) * ∏ e ∈ Q, prob e := by
  have nn (e) : 0 ≤ prob e := by linarith [floor e]
  have b : 1 ≤ ∏ e ∈ free Q A, 8 * prob e := by
    calc
      _ = ∏ _e ∈ free Q A, (1 : ℝ) := by simp
      _ ≤ _ := prod_le_prod (by intro i hi; exact zero_le_one) (fun e _ => floor e)
  rw [prod_mul_distrib, prod_const] at b
  have up : 1 ≤ (8:ℝ)^(s^2) * ∏ e ∈ free Q A, prob e :=
    b.trans (mul_le_mul_of_nonneg_right
      (pow_le_pow_right₀ (by norm_num) small) (prod_nonneg (fun e _ => nn e)))
  have sub : free Q A ⊆ Q := inter_subset_left
  calc
    _ ≤ (∏ e ∈ Q \ free Q A, prob e) * (8^(s^2) * ∏ e ∈ free Q A, prob e) :=
      le_mul_of_one_le_right (prod_nonneg (fun e _ => nn e)) up
    _ = _ := by rw [mul_left_comm, prod_sdiff sub]

-- For uniform sampling of l vertices among B, eta = (l/B)^s works.
-- The law need only satisfy the indicated containment bound.
theorem prefixMass (Q : Finset (V × V)) (last : V × V) (s : ℕ)
    (prob : V × V → ℝ) (floor : ∀ e, 1 ≤ 8 * prob e)
    (Ω : Finset (Finset V)) (weight : Finset V → ℝ) (nn : ∀ A, 0 ≤ weight A)
    (eta : ℝ) (pos : 0 ≤ eta)
    (contain : ∀ T : Finset V, T.card = s →
      (∑ A ∈ Ω, if T ⊆ A then weight A else 0) ≤ eta) :
    let R := insert last Q
    let hit := fun A => (ends (free Q A)).card < s ∧ s ≤ (ends (free R A)).card
    (∑ A ∈ Ω, if hit A then weight A * ∏ e ∈ R \ free R A, prob e else 0) ≤
      ((2 * R.card : ℕ) : ℝ)^s * eta * (8^(s^2) * ∏ e ∈ R, prob e) := by
  intro R hit
  let M := 8^(s^2) * ∏ e ∈ R, prob e
  let Ts := (ends R).powersetCard s
  have m0 : 0 ≤ M := mul_nonneg (by positivity) (prod_nonneg fun e _ => by linarith [floor e])
  have count : (Ts.card : ℝ) ≤ ((2 * R.card : ℕ) : ℝ)^s := by
    have h := card_union_le (R.image Prod.fst) (R.image Prod.snd)
    have c : (ends R).card ≤ 2 * R.card := by
      unfold ends
      rw [two_mul]
      exact h.trans (Nat.add_le_add card_image_le card_image_le)
    have b : Ts.card ≤ (2 * R.card)^s := by
      unfold Ts
      rw [card_powersetCard]
      exact (Nat.choose_le_pow _ _).trans (Nat.pow_le_pow_left c _)
    exact_mod_cast b
  calc
    _ ≤ (∑ A ∈ Ω, ∑ T ∈ Ts, if T ⊆ A then weight A else 0) * M := by
      rw [sum_mul]
      refine sum_le_sum fun A _ => ?_
      have good (T : Finset V) (_ : T ∈ Ts) : 0 ≤ if T ⊆ A then weight A else 0 := by
        split
        · exact nn A
        · exact le_rfl
      split
      next h =>
        obtain ⟨small,T,mem,sub⟩ := firstHit Q last A s h.1 h.2
        have u := single_le_sum good (show T ∈ Ts from mem)
        rw [if_pos sub] at u
        exact (mul_le_mul_of_nonneg_left (pathChange R A s small prob floor) (nn A)).trans
          (mul_le_mul_of_nonneg_right u m0)
      next => exact mul_nonneg (sum_nonneg good) m0
    _ ≤ _ := by
      refine mul_le_mul_of_nonneg_right ?_ m0
      rw [sum_comm]
      calc
        _ ≤ ∑ _ ∈ Ts, eta := sum_le_sum fun T hT => contain T (mem_powersetCard.mp hT).2
        _ = Ts.card * eta := by rw [sum_const, nsmul_eq_mul]
        _ ≤ _ := mul_le_mul_of_nonneg_right count pos

#print axioms firstHit
#print axioms pathChange
#print axioms prefixMass

end PoolPrefix
