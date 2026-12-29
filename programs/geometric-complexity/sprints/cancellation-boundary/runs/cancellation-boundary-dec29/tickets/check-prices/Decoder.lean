import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith

namespace PriceReview
open Finset

variable {J : Type*} [DecidableEq J] [Fintype J]

noncomputable def ray (m : Finset J) (a : ℝ) (j : J) : ℝ :=
  if j ∈ m then a else 0

noncomputable def cost (u : J → ℝ) (m : Finset J) (a : ℝ) :=
  ∑ j, |u j - ray m a j|

/-- Distinct binary directions are separated even for arbitrary signed scales. -/
theorem separate (m t : Finset J) (hm : m.Nonempty) (hne : m ≠ t) (a b : ℝ) :
    |a| ≤ ∑ j, |ray m a j - ray t b j| := by
  by_cases h : m ⊆ t
  · obtain ⟨x, hx⟩ := hm
    obtain ⟨y, hy, hy'⟩ := not_subset.mp (show ¬t ⊆ m from fun ht => hne (Subset.antisymm h ht))
    have hxy : x ≠ y := fun he => hy' (he ▸ hx)
    have ht := h hx
    calc
      |a| ≤ |a - b| + |b| := by simpa using abs_sub_le a b 0
      _ = ∑ j ∈ ({x, y} : Finset J), |ray m a j - ray t b j| := by
        simp [ray, hxy, hx, ht, hy, hy']
      _ ≤ _ := sum_le_sum_of_subset_of_nonneg (subset_univ _) (by intros; exact abs_nonneg _)
  · obtain ⟨x, hx, ht⟩ := not_subset.mp h
    have hs := single_le_sum (f := fun j => |ray m a j - ray t b j|)
      (fun _ _ => abs_nonneg _) (mem_univ x)
    simpa [ray, hx, ht] using hs

/-- A different mask no farther away forces a charge on the true mask. -/
theorem missed (u : J → ℝ) (m t : Finset J) (hm : m.Nonempty) (hne : m ≠ t)
    (a b : ℝ) (wins : cost u t b ≤ cost u m a) : |a| ≤ 2 * cost u m a := by
  have h : |a| ≤ cost u m a + cost u t b := by
    unfold cost
    rw [← sum_add_distrib]
    refine (separate m t hm hne a b).trans (sum_le_sum fun j _ => ?_)
    rw [abs_sub_comm (u j) (ray m a j)]
    exact abs_sub_le _ _ _
  linarith

/-- Each component either projects to zero or has a better or tied different
    mask. Summing absolute residuals prevents cancellation at the pivot. -/
theorem smallPivot {C : Type*} [Fintype C] (u : C → J → ℝ) (m : Finset J)
    (p : J) (hp : p ∈ m)
    (lose : ∀ h, u h = 0 ∨ ∃ t b, m ≠ t ∧ cost (u h) t b ≤ cost (u h) m (u h p))
    (flat : ∑ h, cost (u h) m (u h p) ≤ 3 / 128) :
    |∑ h, u h p| < 1 / 2 := by
  have hc (h : C) : |u h p| ≤ 2 * cost (u h) m (u h p) := by
    rcases lose h with h0 | ⟨t, b, ne, le⟩
    · simp [h0, cost, ray]
    exact missed _ _ _ ⟨p, hp⟩ ne _ _ le
  have h := abs_sum_le_sum_abs (fun h => u h p) univ
  have ht := h.trans (sum_le_sum fun i _ => hc i)
  rw [← mul_sum] at ht
  linarith

omit [DecidableEq J] in
/-- Each component can be oriented separately for a given direction. The selected indices can vary by probe. -/
theorem orient (r : J → ℝ) :
    ∃ flip : J → Bool, (∑ j, if flip j then -(r j) else r j) = ∑ j, |r j| := by
  refine ⟨fun j => decide (r j < 0), sum_congr rfl fun j _ => ?_⟩
  by_cases h : r j < 0
  · simp [h, abs_of_neg h]
  · simp [h, abs_of_nonneg (le_of_not_gt h)]

/-- Telescoping on a grid line, using the range of the first differences. -/
theorem line (f : ℕ → ℝ) (N : ℕ) (lo hi : ℝ)
    (lower : lo ≤ f 1 - f 0) (upper : f (N + 1) - f N ≤ hi) :
    (∑ i ∈ range N, ((f (i + 2) - f (i + 1)) - (f (i + 1) - f i))) ≤ hi - lo := by
  rw [sum_range_sub (fun i => f (i + 1) - f i)]
  exact sub_le_sub upper lower

/-- At fixed masks encode a sign vector by its winner and the signs at that
    winner's hits. Only separation within one winner is required. -/
theorem encode {I A : Type*} [Fintype I] [Fintype A] [DecidableEq I]
    (hit : A → Finset I) (winner : (I → Bool) → A)
    (sep : ∀ x y, winner x = winner y → (∀ i ∈ hit (winner x), x i = y i) → x = y) :
    2 ^ Fintype.card I ≤ ∑ a, 2 ^ (hit a).card := by
  let code (x : I → Bool) : Σ a, (↥(hit a) → Bool) := ⟨winner x, fun i => x i⟩
  let readBit (i : I) (z : Σ a, (↥(hit a) → Bool)) : Bool :=
    if h : i ∈ hit z.1 then z.2 ⟨i, h⟩ else false
  have inj : Function.Injective code := by
    intro x y h
    have e : winner x = winner y := congrArg Sigma.fst h
    refine sep x y e ?_
    intro i hi
    have hi' : i ∈ hit (winner y) := by rw [← e]; exact hi
    simpa [readBit, code, hi, hi'] using congrArg (readBit i) h
  simpa [Fintype.card_sigma, Fintype.card_fun] using Fintype.card_le_of_injective code inj

/-- Count all mask tuples, clearing denominators. A winner may be chosen
    differently for every tuple, while the decoded families stay fixed. -/
theorem count {I M A : Type*} [Fintype I] [Fintype M] [Fintype A]
    [DecidableEq I] [DecidableEq M]
    (decoded : A → I → Finset M) (cap : A → ℕ)
    (size : ∀ a i, (decoded a i).card ≤ cap a)
    (winner : (I → M) → (I → Bool) → A)
    (sep : ∀ w x y, winner w x = winner w y →
      (∀ i, w i ∈ decoded (winner w x) i → x i = y i) → x = y) :
    Fintype.card M ^ Fintype.card I * 2 ^ Fintype.card I ≤
      ∑ a, (Fintype.card M + cap a) ^ Fintype.card I := by
  have cover (w : I → M) : 2 ^ Fintype.card I ≤
      ∑ a, ∏ i, (1 + if w i ∈ decoded a i then 1 else 0 : ℕ) := by
    let hit (a : A) := univ.filter fun i => w i ∈ decoded a i
    have h := encode hit (winner w) fun x y e hxy =>
      sep w x y e (fun i hi => hxy i (mem_filter.mpr ⟨mem_univ _, hi⟩))
    refine h.trans_eq (sum_congr rfl fun a _ => ?_)
    unfold hit
    rw [← prod_const, prod_filter]
    refine prod_congr rfl fun i _ => ?_
    by_cases hmem : w i ∈ decoded a i <;> simp [hmem]
  have h := sum_le_sum (s := univ) (fun w _ => cover w)
  rw [sum_const, card_univ, Fintype.card_fun, smul_eq_mul, sum_comm] at h
  refine h.trans (sum_le_sum fun a _ => ?_)
  rw [← Fintype.prod_sum (fun i (j : M) => (1 + if j ∈ decoded a i then 1 else 0 : ℕ))]
  rw [← card_univ (α := I), ← prod_const]
  apply prod_le_prod'
  intro i _
  rw [sum_add_distrib]
  simpa [← sum_filter] using Nat.add_le_add_left (size a i) (Fintype.card M)

#print axioms separate
#print axioms missed
#print axioms smallPivot
#print axioms orient
#print axioms line
#print axioms encode
#print axioms count

end PriceReview
