import Mathlib.Data.Real.Basic
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Lattice.Union
import Mathlib.Data.Finset.Max
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- A rectangle cover for the columns with no drop at any mixed row.
   The hypotheses abstract the signed-triple copy and its rectangle bound.
   Scale the signed entries so each is at most one. Scale payments so
   the sum at a match is at least the number of retained factors. -/
namespace PriceDrop
open Finset

variable {E J W : Type*}

/-- One connected component of v labels fixes v-1 relative bits. -/
theorem component (v : ℕ) (hv : 3 ≤ v) :
    8 * v.choose 3 ≤ 5 * 2 ^ (v - 1) := by
  by_cases small : v < 5
  · rcases show v = 3 ∨ v = 4 by omega with rfl | rfl <;> decide
  have hv5 : 5 ≤ v := by omega
  induction v, hv5 using Nat.le_induction with
  | base => decide
  | succ n hn ih =>
    have dbl : (n+1).choose 3 ≤ 2 * n.choose 3 := by
      apply Nat.le_of_mul_le_mul_left _ (show 0 < n+1-3 by omega)
      calc
        _ = n.choose 3 * (n+1) := by rw [mul_comm, Nat.choose_mul_succ_eq]
        _ ≤ n.choose 3 * (2 * (n+1-3)) := Nat.mul_le_mul_left _ (by omega)
        _ = _ := by ring
    rw [show n + 1 - 1 = n - 1 + 1 by omega, pow_succ]
    have bound := ih (by omega)
    omega

/-- Disconnected components combine their row budgets additively,
but multiply the divisors of the word count. -/
theorem components (vs : List ℕ) (hv : ∀ v ∈ vs, 3 ≤ v) :
    8 * (vs.map fun v => v.choose 3).sum ≤
      5 * (vs.map fun v => 2 ^ (v - 1)).prod := by
  induction vs with
  | nil => simp
  | cons v vs ih =>
    have hv' := hv v (by simp)
    have head := component v hv'
    have tail := ih (fun e he => hv e (List.mem_cons_of_mem _ he))
    simp only [List.map_cons,List.prod_cons,List.sum_cons]
    by_cases h0 : vs = []
    · simpa [h0] using head
    have hl : 2 ≤ 2 ^ (v - 1) := Nat.pow_le_pow_right (n := 2) (by decide) (by omega : 1 ≤ v-1)
    have hr : 2 ≤ (vs.map fun e => 2 ^ (e - 1)).prod := by
      cases vs with
      | nil => contradiction
      | cons w ws =>
        have hw := hv w (by simp)
        have hp : 0 < (ws.map fun e => 2 ^ (e - 1)).prod := by
          clear * - ws
          induction ws with
          | nil => simp
          | cons z zs ih => simp only [List.map_cons,List.prod_cons]; positivity
        simp only [List.map_cons,List.prod_cons]
        have hw2 : 2 ≤ 2 ^ (w - 1) := Nat.pow_le_pow_right (n := 2) (by decide) (by omega : 1 ≤ w-1)
        exact hw2.trans (Nat.le_mul_of_pos_right _ hp)
    have hsum (a b : ℕ) (ha : 2 ≤ a) (hb : 2 ≤ b) : a + b ≤ a * b := by
      nlinarith
    have := hsum _ _ hl hr
    omega

theorem cover_one (I : Finset J) (hi : I.Nonempty) (a g : J → ℝ)
    (ha : ∀ i ∈ I, 0 ≤ a i) (hg : ∀ i ∈ I, g i ≤ 1)
    (h : (I.card : ℝ) ≤ ∑ i ∈ I, a i * g i) :
    ∃ i ∈ I, 1 ≤ a i ∧ 0 < g i := by
  by_contra! hf
  have lt1 : ∀ i ∈ I, a i * g i < 1 := by
    intro i hI
    rcases le_or_gt 1 (a i) with he | he
    · exact lt_of_le_of_lt (mul_nonpos_of_nonneg_of_nonpos
        (ha i hI) (hf i hI he)) zero_lt_one
    · exact lt_of_le_of_lt (by simpa using
        mul_le_mul_of_nonneg_left (hg i hI) (ha i hI)) he
  have hs := sum_lt_sum_of_nonempty hi lt1
  exact (not_lt_of_ge h) (by simpa using hs)

theorem force_drop (I : Finset J) (a g : J → ℝ) (d : ℝ)
    (ha : ∀ i ∈ I, 0 ≤ a i)
    (h : ∑ i ∈ I, a i * g i ≤ d)
    (i : J) (hi : i ∈ I) (har : 1 ≤ a i) (hgp : 0 < g i) (hgap : d < g i) :
    ∃ j ∈ I, 0 < a j ∧ g j < 0 := by
  by_contra! hf
  have hn : ∀ j ∈ I, 0 ≤ a j * g j := by
    intro j hj
    rcases (ha j hj).eq_or_lt with hz | hp
    · simp [← hz]
    · exact mul_nonneg hp.le (hf j hj hp)
  have hle : g i ≤ a i * g i := by
    simpa using mul_le_mul_of_nonneg_right har hgp.le
  exact (not_le_of_gt hgap) (hle.trans ((single_le_sum
    (f := fun j => a j * g j) hn hi).trans h))

/-- For a full signed triple test, C is the number of underlying
triples, and every word matches exactly C rows. The output set S
keeps both the row and the paid factor fixed. -/
theorem common (R : Finset E) (I : Finset J) (X : Finset W)
    (hr : R.Nonempty) (hi : I.Nonempty)
    (M : E → W → Prop) [∀ e x, Decidable (M e x)]
    (a : E → J → ℝ) (g : J → W → ℝ) (d : ℝ) (C : ℕ)
    (ha : ∀ e ∈ R, ∀ i ∈ I, 0 ≤ a e i)
    (hg : ∀ i ∈ I, ∀ x ∈ X, g i x ≤ 1)
    (hgap : ∀ i ∈ I, ∀ x ∈ X, 0 < g i x → d < g i x)
    (hon : ∀ e ∈ R, ∀ x ∈ X, M e x → (I.card : ℝ) ≤ ∑ i ∈ I, a e i * g i x)
    (hoff : ∀ e ∈ R, ∀ x ∈ X, ¬ M e x → ∑ i ∈ I, a e i * g i x ≤ d)
    (hload : ∀ x ∈ X, (R.filter fun e => M e x).card = C)
    (hrect : ∀ L ⊆ R, ∀ T ⊆ X, (∀ e ∈ L, ∀ x ∈ T, M e x) →
      8 * (L.card * T.card) ≤ 5 * X.card) :
    ∃ e ∈ R, ∃ i ∈ I, ∃ S ⊆ X,
      (∀ x ∈ S, ¬ M e x ∧ 0 < a e i ∧ g i x < 0) ∧
      8 * C * X.card ≤ 5 * I.card * X.card + 8 * C * (R.card * I.card) * S.card := by
  classical
  let D (p : E × J) := X.filter fun x => ¬ M p.1 x ∧ 0 < a p.1 p.2 ∧ g p.2 x < 0
  let B := (R ×ˢ I).biUnion D
  let H := X \ B
  have hbx : B ⊆ X := by
    intro x hx
    obtain ⟨p, _, hp⟩ := mem_biUnion.mp hx
    exact (mem_filter.mp hp).1
  have hh : H ⊆ X := sdiff_subset
  let L (i : J) := R.filter fun e => 1 ≤ a e i
  let T (i : J) := H.filter fun x => 0 < g i x
  let P (i : J) := L i ×ˢ T i
  have rect : ∀ i ∈ I, 8 * (P i).card ≤ 5 * X.card := by
    intro i hI
    rw [show P i = L i ×ˢ T i from rfl, card_product]
    apply hrect _ (filter_subset _ _) _ (Subset.trans (filter_subset _ _) hh)
    intro e he x hx
    obtain ⟨hR, h1⟩ := mem_filter.mp he
    obtain ⟨hH, h2⟩ := mem_filter.mp hx
    have hX := hh hH
    by_contra hn
    obtain ⟨j,hj,hj1,hj2⟩ := force_drop I (a e) (fun j => g j x) d
      (ha e hR) (hoff e hR x hX hn) i hI h1 h2 (hgap i hI x hX h2)
    apply (mem_sdiff.mp hH).2
    exact mem_biUnion.mpr ⟨(e,j), mem_product.mpr ⟨hR,hj⟩,
      mem_filter.mpr ⟨hX,hn,hj1,hj2⟩⟩
  have covered : ((R ×ˢ H).filter fun p => M p.1 p.2) ⊆ I.biUnion P := by
    rintro ⟨e,x⟩ hp
    obtain ⟨he,hm⟩ := mem_filter.mp hp
    obtain ⟨hR,hH⟩ := mem_product.mp he
    obtain ⟨i,hI,h1,h2⟩ := cover_one I hi (a e) (fun i => g i x)
      (ha e hR) (fun i hI => hg i hI x (hh hH)) (hon e hR x (hh hH) hm)
    exact mem_biUnion.mpr ⟨i,hI,mem_product.mpr
      ⟨mem_filter.mpr ⟨hR,h1⟩,mem_filter.mpr ⟨hH,h2⟩⟩⟩
  have hcount : ((R ×ˢ H).filter fun p => M p.1 p.2).card = C * H.card := by
    rw [card_filter, sum_product, sum_comm, mul_comm C]
    apply sum_const_nat
    intro x hx
    simpa only [card_filter] using hload x (hh hx)
  have count : 8 * C * H.card ≤ 5 * I.card * X.card := by
    rw [mul_assoc, ← hcount]
    calc
      _ ≤ 8 * ∑ i ∈ I, (P i).card :=
        Nat.mul_le_mul_left 8 ((card_le_card covered).trans card_biUnion_le)
      _ = ∑ i ∈ I, 8 * (P i).card := mul_sum _ _ _
      _ ≤ ∑ _i ∈ I, 5 * X.card := sum_le_sum rect
      _ = _ := by rw [sum_const_nat (fun _ _ => rfl)]; ring
  obtain ⟨p,hp,hmax⟩ := exists_max_image (R ×ˢ I) (fun p => (D p).card) (hr.product hi)
  have bad : B.card ≤ R.card * I.card * (D p).card := by
    calc
      _ ≤ ∑ j ∈ R ×ˢ I, (D j).card := card_biUnion_le
      _ ≤ ∑ _j ∈ R ×ˢ I, (D p).card := sum_le_sum hmax
      _ = _ := by rw [sum_const_nat (fun _ _ => rfl), card_product]
  obtain ⟨hR,hI⟩ := mem_product.mp hp
  refine ⟨p.1,hR,p.2,hI,D p,filter_subset _ _,fun x hx => (mem_filter.mp hx).2,?_⟩
  have heq : H.card + B.card = X.card := card_sdiff_add_card_eq_card hbx
  calc
    _ = 8 * C * H.card + 8 * C * B.card := by rw [← mul_add, heq]
    _ ≤ 5 * I.card * X.card + 8 * C * (R.card * I.card * (D p).card) :=
      Nat.add_le_add count (Nat.mul_le_mul_left _ bad)
    _ = _ := by ring

#print axioms component
#print axioms components
#print axioms cover_one
#print axioms force_drop
#print axioms common
end PriceDrop
