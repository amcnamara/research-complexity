import Trace
import Cone
import Prefixes
import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Lattice.Basic
import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! Word coverage and counting for the live-prefix test in trace.md. -/
namespace SwitchCover

open Finset
open scoped Classical

abbrev Labels (k : ℕ) := Finset (Fin k)
abbrev Test (k : ℕ) := Labels k → Labels k → Prop

variable {k : ℕ}

/-- One simultaneous removal, including all the labels whose children accept. -/
noncomputable def pass (child : Test k) (U D : Labels k) : Labels k :=
  D.filter fun i => ¬ child (insert i U) (D.erase i)

noncomputable def test (leaf : Test k) : ℕ → Test k
  | 0 => leaf
  | j + 1 => fun U D => leaf U ((pass (test leaf j) U)^[k] D)

theorem smaller (c : Test k) (U D : Labels k) : pass c U D ⊆ D :=
  filter_subset _ _

theorem shrinking (c : Test k) (U D : Labels k) (n : ℕ) :
    (pass c U)^[n] D ⊆ D := by
  induction n with
  | zero => exact Subset.rfl
  | succ n ih =>
    rw [Function.iterate_succ_apply']
    exact Subset.trans (smaller _ _ _) ih

theorem finished (c : Test k) (U D : Labels k) :
    ∀ i ∈ (pass c U)^[k] D, ¬ c (insert i U) (((pass c U)^[k] D).erase i) := by
  have bound := card_le_univ D
  rw [Fintype.card_fin] at bound
  have fix := SwitchTrace.stable (pass c U) (smaller c U) k D bound
  intro i hi
  have h : i ∈ pass c U ((pass c U)^[k] D) := fix.symm ▸ hi
  exact (mem_filter.mp h).2

def covers (P : Labels k → Prop) (c : Test k) : Prop :=
  ∀ U D, Disjoint U D → c U D → ∀ W ⊆ D, P (U ∪ W)

/-- Unroll any number of passes backwards on this one family. -/
theorem passes {P : Labels k → Prop} {c : Test k} (hc : covers P c)
    (n : ℕ) (U D : Labels k) (hd : Disjoint U D)
    (last : ∀ W ⊆ (pass c U)^[n] D, P (U ∪ W)) :
    ∀ W ⊆ D, P (U ∪ W) := by
  induction n generalizing D with
  | zero => exact last
  | succ n ih =>
    rw [Function.iterate_succ_apply] at last
    have tail := ih (pass c U D) (Disjoint.mono_right (smaller _ _ _) hd) last
    apply SwitchTrace.removal P U D (pass c U D) tail
    intro i hi hn
    have h : c (insert i U) (D.erase i) := by
      by_contra contra
      exact hn (mem_filter.mpr ⟨hi, contra⟩)
    exact hc _ _ (disjoint_insert_left.mpr
      ⟨by simp, Disjoint.mono_right (erase_subset _ _) hd⟩) h

theorem sound {P : Labels k → Prop} {leaf : Test k}
    (base : covers P leaf) (j : ℕ) : covers P (test leaf j) := by
  induction j with
  | zero => simpa only [test] using base
  | succ j ih =>
    intro U D hd h
    rw [test] at h
    exact passes ih k U D hd
      (base _ _ (Disjoint.mono_right (shrinking _ _ _ _) hd) h)

def bad (s : ℕ) (F : Finset (Labels k)) (U D : Labels k) : Finset (Labels k) :=
  F.filter fun A => Disjoint U A ∧ s < (D ∩ A).card

theorem restrict_bad (s : ℕ) (F : Finset (Labels k)) (U : Labels k)
    {R D : Labels k} (hr : R ⊆ D) : bad s F U R ⊆ bad s F U D := by
  intro A ha
  obtain ⟨hf, hU, hA⟩ := mem_filter.mp ha
  exact mem_filter.mpr ⟨hf, hU,
    lt_of_lt_of_le hA (card_le_card (inter_subset_inter hr Subset.rfl))⟩

/-- Count incidences with a specified label in any list of offending masks. -/
def hits (B : Finset (Labels k)) (i : Fin k) : ℕ :=
  (B.filter fun A => i ∈ A).card

theorem average (s : ℕ) (F : Finset (Labels k)) (U D : Labels k)
    (pos : (bad s F U D).Nonempty) :
    ∃ i ∈ D, (bad s F U D).card * (s+1) ≤ k * hits (bad s F U D) i := by
  let B := bad s F U D
  obtain ⟨a, ha⟩ := pos
  have hi : s < (D ∩ a).card := (mem_filter.mp ha).2.2
  have non : D.Nonempty := card_pos.mp
    (lt_of_lt_of_le (Nat.zero_lt_of_lt hi) (card_le_card inter_subset_left))
  obtain ⟨i, hi', mx⟩ := exists_max_image D (hits B) non
  refine ⟨i, hi', ?_⟩
  change B.card * (s+1) ≤ k * hits B i
  calc
    B.card * (s+1) = ∑ _a ∈ B, (s+1) := by simp
    _ ≤ ∑ A ∈ B, (D ∩ A).card := by
      apply sum_le_sum
      intro A hA
      exact (mem_filter.mp hA).2.2
    _ = ∑ j ∈ D, hits B j := by
      simp only [hits, card_filter]
      rw [sum_comm (s := D)]
      apply sum_congr rfl
      intro A _
      rw [← card_filter, filter_mem_eq_inter]
    _ ≤ ∑ _j ∈ D, hits B i := sum_le_sum mx
    _ = D.card * hits B i := by simp
    _ ≤ k * hits B i := by
      apply Nat.mul_le_mul_right
      simpa using card_le_univ D

theorem accounting (s : ℕ) (F : Finset (Labels k)) (U D : Labels k)
    (i : Fin k) :
    (bad s F (insert i U) (D.erase i)).card + hits (bad s F U D) i ≤
      (bad s F U D).card := by
  let B := bad s F U D
  have sub : bad s F (insert i U) (D.erase i) ⊆ B.filter (fun A => i ∉ A) := by
    intro A ha
    obtain ⟨hf, hd, hc⟩ := mem_filter.mp ha
    obtain ⟨hn, hu⟩ := disjoint_insert_left.mp hd
    exact mem_filter.mpr ⟨mem_filter.mpr ⟨hf, hu,
      lt_of_lt_of_le hc (card_le_card (inter_subset_inter (erase_subset i D) Subset.rfl))⟩, hn⟩
  refine (Nat.add_le_add_right (card_le_card sub) (hits B i)).trans ?_
  change _ ≤ B.card
  unfold hits
  rw [card_filter, card_filter, ← sum_add_distrib]
  calc
    _ ≤ ∑ _a ∈ B, (1:ℕ) := by
      apply sum_le_sum
      intro A _
      by_cases h : i ∈ A <;> simp [h]
    _ = B.card := by simp

/-- The shrinking count uses the final optional set of this very node. -/
theorem rejection {leaf : Test k} {s : ℕ} {F : Finset (Labels k)}
    (good : ∀ U D, bad s F U D = ∅ → leaf U D)
    (hs : s+1 ≤ k) (n : ℕ) (U D : Labels k)
    (neg : ¬ test leaf (n+1) U D) :
    ∃ U' D', ¬ test leaf n U' D' ∧
      (bad s F U' D').card*k ≤ (bad s F U D).card*(k-(s+1)) := by
  let E := (pass (test leaf n) U)^[k] D
  have hb : (bad s F U E).Nonempty := by
    rw [test] at neg
    exact nonempty_iff_ne_empty.mpr fun e => neg (good U E e)
  obtain ⟨i,hi,avg⟩ := average s F U E hb
  refine ⟨insert i U, E.erase i, finished (test leaf n) U D i hi, ?_⟩
  have acc := Nat.mul_le_mul_right k (accounting s F U E i)
  rw [Nat.add_mul, Nat.mul_comm (hits _ _)] at acc
  refine le_trans ?_ (Nat.mul_le_mul_right (k-(s+1))
    (card_le_card (restrict_bad s F U (shrinking (test leaf n) U D k))))
  change _ ≤ (bad s F U E).card * (k-(s+1))
  have gap := Nat.mul_le_mul_left (bad s F U E).card hs
  rw [Nat.mul_sub]
  omega

/-- Integer form of trace.md (8), including the stable rejection argument. -/
theorem complete {leaf : Test k} {s : ℕ} {F : Finset (Labels k)}
    (good : ∀ U D, bad s F U D = ∅ → leaf U D)
    (hs : s+1 ≤ k) (n : ℕ) (U D : Labels k)
    (small : (bad s F U D).card*(k-(s+1))^n < k^n) : test leaf n U D := by
  induction n generalizing U D with
  | zero =>
    simpa only [test] using good U D (by simpa using small)
  | succ n ih =>
    by_contra neg
    obtain ⟨V, L, hn, count⟩ := rejection good hs n U D neg
    apply hn
    apply ih
    apply Nat.lt_of_mul_lt_mul_right (a := k)
    calc
      _ = (bad s F V L).card*k * (k-(s+1))^n := by ring
      _ ≤ _ := Nat.mul_le_mul_right ((k-(s+1))^n) count
      _ = (bad s F U D).card*(k-(s+1))^(n+1) := by ring
      _ < k^(n+1) := small
      _ = k^n*k := pow_succ _ _

/-- The law may have arbitrary support weights. Only its number of masks
    occurs in the depth estimate. Give the leaf value true on overlapping
    arguments, which are never called on the path from the root. -/
theorem root {leaf : Test k} {s : ℕ} {F : Finset (Labels k)}
    (good : ∀ U D, (∀ A ∈ F, Disjoint U A → (D ∩ A).card ≤ s) → leaf U D)
    (hs : s+1 ≤ k) (n : ℕ) (budget : F.card*(k-(s+1))^n < k^n) :
    test leaf n ∅ univ := by
  have h : ∀ U D, bad s F U D = ∅ → leaf U D := by
    intro U D he
    apply good U D
    intro A hf hd
    by_contra! more
    have hm : A ∈ bad s F U D := mem_filter.mpr ⟨hf, hd, more⟩
    rw [he] at hm
    simp at hm
  apply complete h hs n
  exact lt_of_le_of_lt (Nat.mul_le_mul_right _
    (card_le_card (filter_subset _ F))) budget

/-- The error witness can be different for every subset and live prefix.
    All terminal words must nevertheless have nonnegative initial sign. -/
theorem terminal {h : ℕ} (n : ℕ) (leaf : ℕ → Test k)
    (q a : ℕ → ℝ) (b : ℕ → Labels k → ℤ) (z : ℕ → Labels k → ℝ)
    (hq : ∀ i < h, 0 < q i) (ha : ∀ i < h, 0 < a i)
    (step : ∀ W i, i < h → z (i+1) W = q i*z i W - a i*b i W)
    (small : ∀ W i, i < h → -a i < z (i+1) W)
    (stop : ∀ W, z h W = 0)
    (active : ∀ i < h, test (leaf i) n ∅ univ)
    (localSigns : ∀ i < h, covers (fun W => (∀ j < i, b j W = 0) →
        ∃ v e : ℝ, v = b i W + e ∧ 0 ≤ v ∧ e < 1) (leaf i)) :
    ∀ W, 0 ≤ z 0 W := by
  intro W
  apply SwitchPrefixes.prefix_sign (h := h) q a (fun i => b i W) (fun i => z i W)
    hq ha (step W) (small W) _ (Or.inl (stop W))
  intro i hi prev
  have h₁ := sound (localSigns i hi) n ∅ univ (by simp) (active i hi) W (subset_univ _)
  rw [empty_union] at h₁
  obtain ⟨v,e,hv,hn,he⟩ := h₁ (by simpa using prev)
  have h₂ := SwitchCone.first (b i W) v e hv hn he
  have choice : b i W = 0 ∨ 1 ≤ b i W := by omega
  change (b i W : ℝ) = 0 ∨ 1 ≤ (b i W : ℝ)
  exact_mod_cast choice

#print axioms passes
#print axioms sound
#print axioms average
#print axioms accounting
#print axioms rejection
#print axioms complete
#print axioms root
#print axioms terminal
end SwitchCover
