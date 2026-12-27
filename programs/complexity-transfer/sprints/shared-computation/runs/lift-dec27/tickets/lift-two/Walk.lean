import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Range
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! For a fixed first unmasked set T, keep track of the common ones P and
the common zeros D of T and the second member's one set. Swapping an earlier
common zero with a later common one removes both entries. -/

namespace MaskWalk

open Finset

def through (A : Finset ℕ) (j : ℕ) := A.filter (· ≤ j)

def Hits (a : ℕ) (P D : Finset ℕ) : Prop :=
  ∃ j : ℕ, (through D j).card + a ≤ (through P j).card

lemma eraseThrough {i j : ℕ} {A : Finset ℕ} (hi : i ∈ A) (hij : i ≤ j) :
    (through (A.erase i) j).card = (through A j).card - 1 := by
  have h : i ∈ through A j := mem_filter.mpr ⟨hi, hij⟩
  unfold through at *
  rw [filter_erase, card_erase_of_mem h]

/-- Walk condition for any family stable under these swaps. -/
theorem prefixHit (a : ℕ) (ha : 0 < a) (ok : Finset ℕ → Finset ℕ → Prop)
    (cross : ∀ P D, ok P D → a ≤ P.card)
    (shift : ∀ P D, ok P D → ∀ i ∈ D, ∀ j ∈ P, i < j → ok (P.erase j) (D.erase i))
    (separate : ∀ P D, ok P D → Disjoint P D)
    (p d : Finset ℕ) (start : ok p d) : Hits a p d := by
  classical
  by_contra bad
  have someBad : ∃ n, ∃ P D, ok P D ∧ ¬Hits a P D ∧ P.card = n :=
    ⟨p.card, p, d, start, bad, rfl⟩
  obtain ⟨P, D, mem, fail, size⟩ := Nat.find_spec someBad
  have enough : ∃ j, a ≤ (through P j).card := by
    obtain ⟨n, hn⟩ := exists_nat_subset_range P
    have eq : through P n = P := filter_eq_self.mpr fun i hi ↦ (mem_range.mp (hn hi)).le
    exact ⟨n, by rw [eq]; exact cross P D mem⟩
  let j := Nat.find enough
  have count : a ≤ (through P j).card := Nat.find_spec enough
  have early (l : ℕ) (hl : l < j) : (through P l).card < a :=
    lt_of_not_ge (Nat.find_min enough hl)
  have sparse (l : ℕ) : (through P l).card < (through D l).card + a :=
    lt_of_not_ge fun h ↦ fail ⟨l, h⟩
  have hj : j ∈ P := by
    by_contra absent
    by_cases zer : j = 0
    · obtain ⟨i, hi⟩ := card_pos.mp (ha.trans_le count)
      obtain ⟨hi', hi''⟩ := mem_filter.mp hi
      exact absent (by rwa [← show i = j by omega])
    · have sub : through P j ⊆ through P (j-1) := by
        intro i hi
        obtain ⟨hi', hi''⟩ := mem_filter.mp hi
        have ne : i ≠ j := by rintro rfl; exact absent hi'
        exact mem_filter.mpr ⟨hi', by omega⟩
      have := card_le_card sub
      have := early (j-1) (by omega)
      omega
  have posD : 0 < (through D j).card := by have := sparse j; omega
  obtain ⟨i, hi⟩ := card_pos.mp posD
  obtain ⟨hD, le⟩ := mem_filter.mp hi
  have hij : i < j := lt_of_le_of_ne le fun eq ↦
    disjoint_left.mp (separate P D mem) hj (eq ▸ hD)
  have new := shift P D mem i hD j hj hij
  have still : ¬ Hits a (P.erase j) (D.erase i) := by
    rintro ⟨l, hl⟩
    rcases lt_or_ge l j with lt|ge
    · have sub : through (P.erase j) l ⊆ through P l :=
        fun _ h ↦ mem_filter.mpr ⟨mem_of_mem_erase (mem_filter.mp h).1, (mem_filter.mp h).2⟩
      have b := card_le_card sub
      have e := early l lt
      omega
    · rw [eraseThrough hj ge, eraseThrough hD (le.trans ge)] at hl
      have pos : 0 < (through P l).card := card_pos.mpr ⟨j, mem_filter.mpr ⟨hj, ge⟩⟩
      have q := sparse l
      omega
  have dec : (P.erase j).card < Nat.find someBad := by
    rw [← size]
    exact card_erase_lt_of_mem hj
  exact Nat.find_min someBad dec ⟨_, _, new, still, rfl⟩

-- Only the projection onto ordinary one sets needs to be stable here.
-- T is the fixed first member's unmasked one set.
theorem stablePrefix (a : ℕ) (ha : 0 < a) (U T : Finset ℕ)
    (family : Finset ℕ → Prop) (cross : ∀ B, family B → a ≤ (T ∩ B).card)
    (shift : ∀ B, family B → ∀ i ∈ U, i ∉ B → ∀ j ∈ B, i < j →
      family (insert i (B.erase j))) (S : Finset ℕ) (member : family S) :
    Hits a (T ∩ S) (U \ (T ∪ S)) := by
  let ok := fun P D : Finset ℕ ↦ ∃ B, family B ∧ P = T ∩ B ∧ D = U \ (T ∪ B)
  refine prefixHit a ha ok ?_ ?_ ?_ _ _ ⟨S, member, rfl, rfl⟩
  · rintro _ _ ⟨B, h, rfl, rfl⟩
    exact cross _ h
  · rintro _ _ ⟨B, h, rfl, rfl⟩ i hi j hj hij
    obtain ⟨hiU, hiN⟩ := mem_sdiff.mp hi
    have hiB : i ∉ B := fun e ↦ hiN (mem_union_right T e)
    have hiT : i ∉ T := fun e ↦ hiN (mem_union_left B e)
    obtain ⟨hjT, hjB⟩ := mem_inter.mp hj
    refine ⟨_, shift B h i hiU hiB j hjB hij, ?_, ?_⟩
    · ext x
      by_cases hx : x = i
      · subst x
        simp [hiT]
      simp [hx, and_left_comm]
    · ext x
      by_cases hx : x = j
      · subst x
        simp [hjT]
      simp [hx]
      tauto
  · rintro _ _ ⟨B, _, rfl, rfl⟩
    exact disjoint_left.mpr fun _ e f ↦ (mem_sdiff.mp f).2
      (mem_union_left B (mem_inter.mp e).1)

#print axioms stablePrefix

-- The two score branches in the choice of prefix in balls.md.
theorem cost {u v : ℚ} (hu : 0 ≤ u) (huv : u ≤ v) :
    (1+(v-u)/2)^2 + (if 3*v+u ≤ 2 then (1-(v-u)/2)^2 else 2*(v+u)*(1-v)) ≤
      16/7 := by
  have low (b : 3*(v-u) ≤ 2) : 2+(v-u)^2/2 ≤ 16/7 := by
    have zero : 0 ≤ v-u := by linarith
    linarith only [mul_le_mul_of_nonneg_right b zero, b]
  split
  · next h => linarith only [low (by linarith)]
  · rcases le_total (3*(v-u)) 2 with b|b
    · linarith only [low b, sq_nonneg (4*u+3*(v-u)-2)]
    · have cross := mul_nonneg hu (sub_nonneg.mpr b)
      linarith only [cross, sq_nonneg u, sq_nonneg (v-u-6/7)]

#print axioms cost
#print axioms prefixHit

end MaskWalk
