import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Data.Fintype.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! Finite structural tests on tables. No circuit basis or asymptotic hypotheses. -/
namespace Period
open Finset

section Noise
variable {I : Type} [Fintype I] [DecidableEq I]

def errors (w g : I → Bool) := univ.filter fun i => w i ≠ g i

def changes (S : Finset I) (d : I ≃ I) (w : I → Bool) :=
  S.filter fun i => w i ≠ w (d i)

/-- A single edit affects at most one start in each of the two lists. -/
theorem perturb (S : Finset I) (d : I ≃ I) (w g : I → Bool) :
    (changes S d w).card ≤ (changes S d g).card + 2 * (errors w g).card := by
  let E := errors w g
  have h : changes S d w ⊆ changes S d g ∪ (E ∪ E.image d.symm) := by
    intro i hi
    obtain ⟨hs, hw⟩ := mem_filter.mp hi
    by_cases a : w i = g i
    · by_cases b : w (d i) = g (d i)
      · rw [a, b] at hw
        exact mem_union_left _ (mem_filter.mpr ⟨hs, hw⟩)
      · refine mem_union_right _ (mem_union_right _ (mem_image.mpr ⟨d i, ?_, d.symm_apply_apply i⟩))
        exact mem_filter.mpr ⟨mem_univ _, b⟩
    · exact mem_union_right _ (mem_union_left _ (mem_filter.mpr ⟨mem_univ _, a⟩))
  have e : (E ∪ E.image d.symm).card ≤ 2 * E.card := by
    rw [Nat.two_mul]
    exact (card_union_le _ _).trans (Nat.add_le_add_left card_image_le _)
  exact (card_le_card h).trans ((card_union_le _ _).trans (Nat.add_le_add_left e _))

omit [DecidableEq I] in
theorem errors_comm (w g : I → Bool) : errors w g = errors g w := by
  ext i
  simp [errors, ne_comm]

/-- Separation of nonperiods by the sampled fibers is the only sampling premise. -/
theorem periodTest (S : Finset I) (d : I ≃ I) (w g : I → Bool) (t : ℕ)
    (noise : (errors w g).card ≤ t)
    (hit : ¬ (∀ i, g i = g (d i)) → 4*t < (changes S d g).card) :
    (changes S d w).card ≤ 2*t ↔ ∀ i, g i = g (d i) := by
  have a := perturb S d w g
  have b := perturb S d g w
  rw [errors_comm g w] at b
  constructor
  · intro test
    by_contra h
    have := hit h
    omega
  · intro same
    have zero : changes S d g = ∅ := by
      ext i
      simp [changes, same i]
    rw [zero, card_empty] at a
    omega

/-- The true bit wins strictly on any sufficiently sampled constant fiber. -/
theorem fiberVote (S : Finset I) (w g : I → Bool) (b : Bool) (t : ℕ)
    (noise : (errors w g).card ≤ t) (many : 2*t < S.card)
    (same : ∀ i ∈ S, g i = b) :
    (S.filter fun i => w i ≠ b).card < (S.filter fun i => w i = b).card := by
  let bad := S.filter fun i => w i ≠ b
  let good := S.filter fun i => w i = b
  have small : bad.card ≤ t := by
    apply le_trans _ noise
    apply card_le_card
    intro i hi
    obtain ⟨hs, h⟩ := mem_filter.mp hi
    rw [← same i hs] at h
    exact mem_filter.mpr ⟨mem_univ _, h⟩
  have cover : S ⊆ bad ∪ good := by
    intro i hi
    by_cases e : w i = b
    · exact mem_union_right _ (mem_filter.mpr ⟨hi,e⟩)
    · exact mem_union_left _ (mem_filter.mpr ⟨hi,e⟩)
  have h := (card_le_card cover).trans (card_union_le _ _)
  change bad.card < good.card
  omega

end Noise

section Buckets
variable {L B : Type} [Fintype L] [DecidableEq B]

/-- A family of partitions separating every p-set. -/
def Separates (F : Finset (L → B)) (p : ℕ) : Prop :=
  ∀ s : Finset L, s.card = p → ∃ f ∈ F, Set.InjOn f s

def clipped (F : Finset (L → B)) (p : ℕ) (s : Finset L) : ℕ :=
  min p (F.sup fun f => (s.image f).card)

theorem clipped_exact (F : Finset (L → B)) (p : ℕ) (s : Finset L)
    (enough : p ≤ Fintype.card L) (sep : Separates F p) :
    clipped F p s = min p s.card := by
  unfold clipped
  apply le_antisymm
  · exact min_le_min le_rfl (Finset.sup_le fun _ _ => card_image_le)
  · obtain ⟨a, hs, ha⟩ := exists_subset_card_eq (min_le_right p s.card)
    obtain ⟨b, hb, _, h⟩ := exists_subsuperset_card_eq (subset_univ a)
      (ha.trans_le (min_le_left _ _)) (by simpa using enough)
    obtain ⟨f, hf, hi⟩ := sep b h
    apply le_min (min_le_left _ _)
    apply le_sup_of_le hf
    calc
      min p s.card = a.card := ha.symm
      _ = (a.image f).card := (card_image_of_injOn (hi.mono hb)).symm
      _ ≤ (s.image f).card := card_le_card (image_mono f hs)

end Buckets

section Representatives
variable {U L B : Type} [Fintype U] [Fintype L] [DecidableEq B]

def err (w c : U → L → Bool) (u : U) := (errors (w u) (c u)).card

def clean (w c : U → L → Bool) (targets : U → Finset U) (u : U) :=
  (targets u).filter (fun a => w a = c a)

/-- More than t distinct representatives of the same type guarantee a clean one. -/
theorem exists_clean (w c : U → L → Bool) (targets : U → Finset U) (t : ℕ)
    (noise : (∑ u, err w c u) ≤ t) (u : U) (many : t < (targets u).card) :
    (clean w c targets u).Nonempty := by
  by_contra missing
  have each (a : U) (ha : a ∈ targets u) : 1 ≤ err w c a := by
    apply card_pos.mpr
    by_contra h
    have he : w a = c a := by
      funext i
      by_contra e
      exact h ⟨i, mem_filter.mpr ⟨mem_univ _,e⟩⟩
    exact missing ⟨a, mem_filter.mpr ⟨ha,he⟩⟩
  have h : (targets u).card ≤ ∑ i, err w c i := by
    calc
      _ = ∑ _a ∈ targets u, (1:ℕ) := by simp
      _ ≤ ∑ a ∈ targets u, err w c a := sum_le_sum each
      _ ≤ _ := sum_le_sum_of_subset_of_nonneg (subset_univ _) (fun _ _ _ => Nat.zero_le _)
  omega

theorem sum_iff (d : U → ℕ) (t : ℕ) :
    (∑ u, min (t+1) (d u)) ≤ t ↔ (∑ u, d u) ≤ t := by
  constructor
  · intro h
    have all (u : U) : min (t+1) (d u) = d u := by
      have low : min (t+1) (d u) ≤ t :=
        (single_le_sum (f := fun i => min (t+1) (d i))
          (fun _ _ => Nat.zero_le _) (mem_univ u)).trans h
      omega
    simp only [all] at h
    exact h
  · exact fun h => (sum_le_sum fun _ _ => min_le_right _ _).trans h

/-- Count via raw comparisons only. The candidate c may depend arbitrarily on w. -/
def observed (F : Finset (L → B)) (w c : U → L → Bool)
    (targets : U → Finset U) (t : ℕ) (u : U) :=
  (clean w c targets u).sup fun a => clipped F (t+1) (errors (w u) (w a))

theorem verify (F : Finset (L → B)) (w c : U → L → Bool)
    (targets : U → Finset U) (t : ℕ)
    (enough : t+1 ≤ Fintype.card L) (sep : Separates F (t+1))
    (same : ∀ u a, a ∈ targets u → c a = c u)
    (many : ∀ u, t < (targets u).card) :
    ((∀ u, (clean w c targets u).Nonempty) ∧ (∑ u, observed F w c targets t u) ≤ t) ↔
      (∑ u, err w c u) ≤ t := by
  have exactCounts (ok : ∀ u, (clean w c targets u).Nonempty) (u : U) :
      observed F w c targets t u = min (t+1) (err w c u) := by
    have one (a : U) (ha : a ∈ clean w c targets u) :
        clipped F (t+1) (errors (w u) (w a)) = min (t+1) (err w c u) := by
      obtain ⟨inset, equal⟩ := mem_filter.mp ha
      rw [equal, same u a inset, clipped_exact _ _ _ enough sep]
      rfl
    apply le_antisymm
    · exact Finset.sup_le (fun a ha => (one a ha).le)
    · obtain ⟨a,ha⟩ := ok u
      exact le_sup_of_le ha (one a ha).ge
  constructor
  · rintro ⟨ok, h⟩
    simp only [exactCounts ok] at h
    exact (sum_iff _ _).mp h
  · intro h
    have ok := fun u => exists_clean w c targets t h u (many u)
    refine ⟨ok, ?_⟩
    simp only [exactCounts ok]
    exact (sum_iff _ _).mpr h

end Representatives

#print axioms periodTest
#print axioms fiberVote
#print axioms clipped_exact
#print axioms exists_clean
#print axioms verify
end Period
