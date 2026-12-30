import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! One feature, arbitrary selection after observing the entire test.
    Count pairs of full tests to avoid division or a tail estimate. -/
namespace MixedStability

open Finset
variable {J A : Type} [DecidableEq J]

/-- Swap a single label between the observed test and an independent copy. -/
def exchange (j : J) : ((J → A) × (J → A)) ≃ ((J → A) × (J → A)) where
  toFun z := (Function.update z.1 j (z.2 j), Function.update z.2 j (z.1 j))
  invFun z := (Function.update z.1 j (z.2 j), Function.update z.2 j (z.1 j))
  left_inv := by intro z; simp [Function.update_idem]
  right_inv := by intro z; simp [Function.update_idem]

variable [Fintype J] (hit : J → A → Bool)

def hits (x : J → A) : ℕ := ∑ j, (hit j (x j)).toNat

theorem remove_one (x : J → A) (j : J) (a : A) :
    hits hit x ≤ hits hit (Function.update x j a) + 1 := by
  unfold hits
  rw [← sum_erase_add _ _ (mem_univ j), ← sum_erase_add _ (fun k =>
    (hit k (Function.update x j a k)).toNat) (mem_univ j)]
  have e : (∑ k ∈ univ.erase j, (hit k (Function.update x j a k)).toNat) =
      ∑ k ∈ univ.erase j, (hit k (x k)).toNat := by
    refine sum_congr rfl fun k hk => ?_
    rw [Function.update_of_ne (mem_erase.mp hk).1]
  rw [e]
  have h : (hit j (x j)).toNat ≤ 1 := by cases hit j (x j) <;> decide
  omega

variable [Fintype A] (chosen : (J → A) → Bool) (r : ℕ)

/-- The unnormalized inequality E[H] Pr[chosen] ≤ r+1, with no independence
    between selection and hits. The right side can be attained at r+1
    in the pointwise bound *after* a coordinate swap. -/
theorem adaptive_count (cap : ∀ x, chosen x → hits hit x ≤ r) :
    (univ.filter fun x => chosen x).card * (∑ y, hits hit y) ≤
      Fintype.card (J → A) * Fintype.card (J → A) * (r + 1) := by
  let pay (z : (J → A) × (J → A)) (j : J) :=
    if chosen z.1 then (hit j (z.2 j)).toNat else 0
  have one (z : (J → A) × (J → A)) :
      (∑ j, pay (exchange j z) j) ≤ r + 1 := by
    by_cases h : hits hit z.1 ≤ r + 1
    · apply le_trans _ h
      unfold hits
      apply sum_le_sum
      intro j _
      simp only [pay, exchange, Equiv.coe_fn_mk, Function.update_self]
      split <;> simp
    · have never (j : J) : chosen (Function.update z.1 j (z.2 j)) ≠ true := by
        intro yes
        exact h ((remove_one hit z.1 j (z.2 j)).trans (Nat.add_le_add_right (cap _ yes) 1))
      simp [pay, exchange, never]
  calc
    _ = ∑ z : (J → A) × (J → A), ∑ j, pay z j := by
      rw [Fintype.sum_prod_type]
      simp only [pay, hits, sum_ite_irrel, sum_const_zero]
      rw [← sum_filter, sum_const, smul_eq_mul]
    _ = ∑ z : (J → A) × (J → A), ∑ j, pay (exchange j z) j := by
      rw [sum_comm, sum_comm (s := univ) (t := (univ : Finset J))]
      exact sum_congr rfl fun j _ => ((exchange j).sum_comp (fun z => pay z j)).symm
    _ ≤ ∑ _z : (J → A) × (J → A), (r + 1) := sum_le_sum fun z _ => one z
    _ = _ := by rw [sum_const, card_univ, Fintype.card_prod, smul_eq_mul]

/-- Total hits in the population of tests, before seeing the selection. -/
def mass : ℝ := ↑(∑ x, hits hit x)

variable {I : Type} [Fintype I] [Nonempty A]

/-- Any positive fraction of tests forcing selected mean hits above L
    forces the corresponding width inequality, with the strict sign.
    The geometric application puts L = p T / 4. -/
theorem width (h : I → J → A → Bool) (pick : I → (J → A) → Bool)
    (limit : ∀ i x, pick i x → hits (h i) x ≤ r)
    (good : Finset (J → A)) {η L : ℝ} (hη : 0 < η) (hL : 0 ≤ L)
    (density : η * Fintype.card (J → A) ≤ good.card)
    (force : ∀ x ∈ good, (Fintype.card (J → A) : ℝ) * L <
      ∑ i, if pick i x then mass (h i) else 0) :
    η * L < (Fintype.card I : ℝ) * (r + 1 : ℝ) := by
  let N : ℝ := Fintype.card (J → A)
  have hN : 0 < N := by unfold N; positivity
  have hgood : good.Nonempty := by
    apply card_pos.mp
    have hpos := (mul_pos hη hN).trans_le density
    exact_mod_cast hpos
  let w (x : J → A) (i : I) := if pick i x then mass (h i) else 0
  have bound (i : I) : (∑ x, w x i) ≤ N * N * (r + 1 : ℝ) := by
    unfold w
    rw [← sum_filter, sum_const, nsmul_eq_mul]
    unfold mass N
    exact_mod_cast adaptive_count (h i) (pick i) r (limit i)
  apply lt_of_mul_lt_mul_left _ (mul_nonneg hN.le hN.le)
  calc
    N * N * (η * L) = η * N * (N * L) := by ring
    _ ≤ (good.card : ℝ) * (N * L) :=
      mul_le_mul_of_nonneg_right density (mul_nonneg hN.le hL)
    _ = ∑ _x ∈ good, N * L := by rw [sum_const, nsmul_eq_mul]
    _ < ∑ x ∈ good, ∑ i, w x i := sum_lt_sum_of_nonempty hgood force
    _ ≤ ∑ x, ∑ i, w x i := by
      refine sum_le_sum_of_subset_of_nonneg (subset_univ good) fun x _ _ =>
        sum_nonneg fun i _ => ?_
      unfold w mass
      split <;> positivity
    _ ≤ ∑ _i : I, N * N * (r + 1 : ℝ) := by rw [sum_comm]; exact sum_le_sum fun i _ => bound i
    _ = _ := by rw [sum_const, card_univ, nsmul_eq_mul]; ring

#print axioms adaptive_count
#print axioms width
end MixedStability
