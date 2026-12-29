import Fibers

/-! Reduction to three numerical counts, with no probabilistic premise about the
dependence between tests on the two address tables. -/
namespace SingleUse
open Likelihood Finset
open scoped Classical
noncomputable section

variable {I J B : Type} [Fintype I] [Fintype J] [Fintype B] [DecidableEq J]
variable (T : Tree I J B) (σ : I → J)

def excess (a : Obs I J B) :=
  univ.filter (fun b => 2 * (a.2 b).card < Fintype.card J * (a.2 b ∩ active σ).card)

def many (a : Obs I J B) :=
  Fintype.card I < Fintype.card J * (excess σ a).card

def fewOptions := univ.filter (confined T σ)
def biased := univ.filter (fun y => many σ (view T y))

def separation (o : I) (c : B) :=
  4 ^ Fintype.card I * (fewOptions T σ).card +
  Fintype.card J ^ Fintype.card I * (biased T σ).card <
  (goodWires σ o c).card * Fintype.card J ^ Fintype.card I

theorem upper (pos : 0 < Fintype.card J) :
    (∑ a ∈ failures T σ, weighted (Fintype.card J) (imageOf a.1) (active σ) a.2) ≤
      4 ^ Fintype.card I * (fewOptions T σ).card +
      Fintype.card J ^ Fintype.card I * (biased T σ).card := by
  have manyBound (a : Obs I J B) : (imageOf a.1).card ≤ Fintype.card I :=
    card_image_le.trans (card_le_univ _)
  have bnd := transfer (failures T σ) (active σ) pos
    (fun a => imageOf a.1) (excess σ) Prod.snd manyBound
    (by
      intro a b out
      exact le_of_not_gt (fun h => out (mem_filter.mpr ⟨mem_univ b,h⟩)))
  have real (a) (ha : a ∈ failures T σ) : ∃ y, view T y = a := by
    obtain ⟨y, _, eq⟩ := mem_image.mp ha
    exact ⟨y,eq⟩
  refine bnd.trans (Nat.add_le_add (Nat.mul_le_mul_left _ ?_) (Nat.mul_le_mul_left _ ?_))
  · rw [totalCount T _ real]
    apply card_le_card
    intro y hy
    exact mem_filter.mpr ⟨mem_univ _, (failure_iff T σ y).mp (mem_filter.mp hy).2⟩
  · rw [totalCount T _ (fun a h => real a (mem_filter.mp h).1)]
    apply card_le_card
    intro y hy
    exact mem_filter.mpr ⟨mem_univ _, (mem_filter.mp (mem_filter.mp hy).2).2⟩

theorem lower (o : I) (c : B)
    (all : ∀ a ∈ goodWires σ o c, confined T σ a) :
    (goodWires σ o c).card * Fintype.card J ^ Fintype.card I ≤
      ∑ a ∈ failures T σ, weighted (Fintype.card J) (imageOf a.1) (active σ) a.2 := by
  have maps (a) (ha : a ∈ goodWires σ o c) :
      view T a ∈ failures T σ := (failure_iff T σ a).mpr (all a ha)
  have id := sum_fiberwise_of_maps_to maps (fun _ => (1 : ℕ))
  simp only [sum_const, nsmul_eq_mul, Nat.cast_id, mul_one] at id
  rw [← id, sum_mul]
  apply sum_le_sum
  exact fun a _ => eligibleCount T σ o c a _

/-- A numerical strict inequality alone forces opposite legal transcripts. -/
theorem collision (o : I) (c : B) (pos : 0 < Fintype.card J)
    (sep : separation T σ o c) :
    ∃ x y, promised x c true ∧ promised y c false ∧ trace T x = trace T y ∧
      ∀ t, bit0 y t = bit0 x t ∧ (name y t).isSome = (name x t).isSome := by
  have ex : ¬ (∀ a ∈ goodWires σ o c, confined T σ a) := by
    intro h
    exact Nat.not_lt_of_ge ((lower T σ o c h).trans (upper T σ pos)) sep
  simp only [confined, not_forall, Classical.not_imp] at ex
  obtain ⟨a, ha, i, b, cellTest, spare⟩ := ex
  obtain ⟨legal, ⟨f, ok⟩, anchor, dark⟩ := (mem_filter.mp ha).2
  have avoid (j : I) : (data σ a).γ j ≠ b :=
    fun e => spare (mem_image.mpr ⟨j,mem_univ j,e⟩)
  have result := pair T (data σ a) f o i b legal ok avoid (dark b spare) cellTest
  change (data σ a).γ o = c at anchor
  rw [← anchor]
  exact ⟨data σ a, change (data σ a) i b, result⟩

#print axioms lower
#print axioms upper
#print axioms collision
end
end SingleUse
