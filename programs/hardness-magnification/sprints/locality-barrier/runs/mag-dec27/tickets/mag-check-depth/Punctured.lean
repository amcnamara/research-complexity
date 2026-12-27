import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Linarith

/- A diagonal witness for the two-word restriction. A flat through z
   has the closure property in the conclusion. -/
namespace DistinctLists
open Finset

variable {G : Type*} [AddCommGroup G] [Fintype G] [DecidableEq G]

private theorem few_triples (T : Finset G) (m : ℕ)
    (hm : 65536 ≤ m) (hG : Fintype.card G = m * m) (hT : T.card ≤ 2 * m) :
    ∃ z ∉ T, ((T ×ˢ T ×ˢ T).filter (fun p => p.1 - (p.2.1 - p.2.2) = z)).card ≤ 9 * m := by
  let A := univ \ T
  let C := T ×ˢ T ×ˢ T
  let f : G × G × G → G := fun p => p.1 - (p.2.1 - p.2.2)
  by_contra! bad
  have bound : A.card * (9 * m) ≤ C.card := by
    calc
      _ = ∑ _ ∈ A, 9 * m := by simp
      _ ≤ ∑ z ∈ A, (C.filter (fun p => f p = z)).card :=
        sum_le_sum fun z hz => (bad z (mem_sdiff.mp hz).2).le
      _ ≤ C.card := by
        rw [sum_card_fiberwise_eq_card_filter C A f]
        exact card_filter_le _ _
  have hu : A.card + T.card = m * m := by
    rw [← hG, ← card_univ]
    exact card_sdiff_add_card_eq_card (subset_univ T)
  have hc : C.card ≤ 2 * m * (2 * m * (2 * m)) := by
    simp only [C, card_product]
    exact Nat.mul_le_mul hT (Nat.mul_le_mul hT hT)
  have h1 : 8 * (m * m) < 9 * A.card := by
    nlinarith only [hu, hT, Nat.mul_le_mul_right m hm, hm]
  nlinarith only [bound, hc, Nat.mul_lt_mul_of_pos_right h1 (show 0 < m by omega)]

/-- A common z works for every candidate flat, regardless of how it is selected. -/
theorem small_punctured_flats (T : Finset G) (m : ℕ)
    (hm : 65536 ≤ m) (hG : Fintype.card G = m * m) (hT : T.card ≤ 2 * m) :
    ∃ z ∉ T, ∀ A : Finset G, z ∈ A →
      (∀ a ∈ A, ∀ b ∈ A, z + (a - b) ∈ A) →
      (∀ a ∈ A, a ≠ z → a ∈ T) → 8 * A.card < m := by
  obtain ⟨z, hz, h⟩ := few_triples T m hm hG hT
  refine ⟨z, hz, ?_⟩
  intro A ha closed puncture
  let B := A.erase z
  let f : G × G → G × G × G := fun p => (z + (p.1 - p.2), p)
  have hs : B.offDiag.card ≤ 9 * m := by
    refine le_trans (card_le_card_of_injOn f ?_ ?_) h
    · intro p hp
      obtain ⟨hp₁, hp₂, ne⟩ := mem_offDiag.mp hp
      obtain ⟨n₁, a₁⟩ := mem_erase.mp hp₁
      obtain ⟨n₂, a₂⟩ := mem_erase.mp hp₂
      have hne : z + (p.1 - p.2) ≠ z := by
        simpa only [ne_eq, add_eq_left, sub_eq_zero] using ne
      exact mem_filter.mpr ⟨mem_product.mpr ⟨puncture _ (closed _ a₁ _ a₂) hne,
        mem_product.mpr ⟨puncture _ a₁ n₁, puncture _ a₂ n₂⟩⟩, add_sub_cancel_right _ _⟩
    · intro p _ q _ e
      exact congrArg Prod.snd e
  have hb : B.card + 1 = A.card := card_erase_add_one ha
  rw [offDiag_card] at hs
  by_contra! large
  have h₁ : 8191 ≤ B.card := by omega
  have h₂ : B.card * B.card ≤ 9 * m + B.card := by omega
  nlinarith only [hb, large, h₁, h₂, Nat.mul_le_mul_right B.card h₁]

private def flat (S : Finset (G × G)) : Prop :=
  ∀ a ∈ S, ∀ b ∈ S, ∀ c ∈ S, a + (b - c) ∈ S

private def safe (T : Finset G) (S : Finset (G × G)) : Prop :=
  ∀ p ∈ S, p.1 ∉ T → p.2 ∉ T → p.1 = p.2

private theorem first_bad {T : Finset G} {m : ℕ}
    {S : Finset (G × G)} {z : G}
    (small : ∀ A : Finset G, z ∈ A →
      (∀ a ∈ A, ∀ b ∈ A, z + (a - b) ∈ A) →
      (∀ a ∈ A, a ≠ z → a ∈ T) → 8 * A.card < m)
    (hz : z ∉ T) (hs : (z,z) ∈ S) (closed : flat S) (good : safe T S)
    (hT : T.card ≤ 2 * m) :
    4 * (S.filter (fun p => p.1 ∈ T)).card < m * m := by
  let A := univ.filter fun a => (z,a) ∈ S
  have key : ∀ a, a ∈ A ↔ (z,a) ∈ S := by simp [A]
  have bound : 8 * A.card < m := by
    apply small A ((key z).mpr hs)
    · intro a ha b hb
      apply (key _).mpr
      simpa using closed _ hs _ ((key _).mp ha) _ ((key _).mp hb)
    · intro a ha ne
      by_contra na
      exact ne (good _ ((key _).mp ha) hz na).symm
  have fiber : ∀ u : G, (S.filter (fun p => p.1 = u)).card ≤ A.card := by
    intro u
    by_cases e : ∃ v, (u,v) ∈ S
    · obtain ⟨v, hv⟩ := e
      refine card_le_card_of_injOn (fun p : G × G => z + (p.2 - v)) ?_ ?_
      · rintro ⟨a,b⟩ hp
        obtain ⟨hab, eu⟩ := mem_filter.mp hp
        change a = u at eu
        subst a
        apply (key _).mpr
        simpa using closed _ hs _ hab _ hv
      · intro p hp q hq h
        exact Prod.ext ((mem_filter.mp hp).2.trans (mem_filter.mp hq).2.symm)
          (sub_left_injective (add_left_cancel h))
    · have h : S.filter (fun p => p.1 = u) = ∅ := by
        ext p
        rw [mem_filter]
        constructor
        · rintro ⟨hp, rfl⟩
          exact False.elim (e ⟨p.2, hp⟩)
        · simp
      simp [h]
  have h : (S.filter (fun p => p.1 ∈ T)).card ≤ (2 * m) * A.card := by
    rw [← sum_card_fiberwise_eq_card_filter S T Prod.fst]
    calc
      _ ≤ ∑ _ ∈ T, A.card := sum_le_sum fun u _ => fiber u
      _ = T.card * A.card := by simp
      _ ≤ _ := Nat.mul_le_mul_right _ hT
  nlinarith only [h, Nat.mul_lt_mul_of_pos_left bound (show 0 < m by omega)]

/-- The same z forces every large affine leaf avoiding safe off-diagonal
    points to be precisely the diagonal. -/
theorem diagonal_leaf (T : Finset G) (m : ℕ)
    (hm : 65536 ≤ m) (hG : Fintype.card G = m * m) (hT : T.card ≤ 2 * m) :
    ∃ z ∉ T, ∀ S : Finset (G × G), (z,z) ∈ S → m * m ≤ S.card →
      (∀ a ∈ S, ∀ b ∈ S, ∀ c ∈ S, a + (b - c) ∈ S) →
      (∀ p ∈ S, p.1 ∉ T → p.2 ∉ T → p.1 = p.2) →
      S = (univ : Finset G).diag := by
  obtain ⟨z, hz, small⟩ := small_punctured_flats T m hm hG hT
  refine ⟨z, hz, ?_⟩
  intro S hs size closed good
  have h₁ := first_bad small hz hs closed good hT
  let R := S.image Prod.swap
  have flip : ∀ p, p ∈ R ↔ p.swap ∈ S := by
    intro p
    constructor
    · intro hp
      obtain ⟨q,hq,rfl⟩ := mem_image.mp hp
      exact hq
    · exact fun h => mem_image.mpr ⟨p.swap, h, rfl⟩
  have hr : flat R := fun a ha b hb c hc =>
    (flip _).mpr (closed _ ((flip _).mp ha) _ ((flip _).mp hb) _ ((flip _).mp hc))
  have gr : safe T R := fun p hp h₁ h₂ => (good _ ((flip _).mp hp) h₂ h₁).symm
  have h₂ : 4 * (S.filter (fun p => p.2 ∈ T)).card < m * m := by
    refine lt_of_le_of_lt (Nat.mul_le_mul_left 4 ?_)
      (first_bad small hz ((flip (z,z)).mpr hs) hr gr hT)
    refine card_le_card_of_injOn Prod.swap ?_ ?_
    · intro p hp
      exact mem_filter.mpr ⟨(flip _).mpr (mem_filter.mp hp).1, (mem_filter.mp hp).2⟩
    · exact fun _ _ _ _ e => congrArg Prod.swap e
  apply eq_of_subset_of_card_le _ (by simpa [hG] using size)
  intro p hp
  apply mem_diag.mpr
  refine ⟨mem_univ _, ?_⟩
  by_contra ne
  let O := S.filter (fun x => x.1 ≠ x.2)
  have up : O.card ≤ (S.filter (fun x => x.1 ∈ T)).card +
      (S.filter (fun x => x.2 ∈ T)).card := by
    refine le_trans (card_le_card ?_) (card_union_le _ _)
    intro x hx
    obtain ⟨hx, nx⟩ := mem_filter.mp hx
    by_cases h : x.1 ∈ T
    · exact mem_union_left _ (mem_filter.mpr ⟨hx,h⟩)
    · exact mem_union_right _ (mem_filter.mpr ⟨hx,by
        by_contra h'
        exact nx (good _ hx h h')⟩)
  have lo : (S.filter (fun x => x.1 = x.2)).card ≤ O.card := by
    refine card_le_card_of_injOn (fun x => p + (x - (z,z))) ?_ ?_
    · intro x hx
      obtain ⟨hx, e⟩ := mem_filter.mp hx
      refine mem_filter.mpr ⟨closed _ hp _ hx _ hs, ?_⟩
      change p.1 + (x.1 - z) ≠ p.2 + (x.2 - z)
      rw [e]
      exact fun h => ne (add_right_cancel h)
    · exact fun _ _ _ _ e => sub_left_injective (add_left_cancel e)
  have partition : (S.filter (fun x => x.1 = x.2)).card + O.card = S.card :=
    filter_card_add_filter_neg_card_eq_card _
  omega

#print axioms small_punctured_flats
#print axioms diagonal_leaf
end DistinctLists
