import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace NegativeMenus

/-- If c coordinates are common to the selected left and right words,
    extra active coordinates can only decrease the block score. -/
theorem pairBound (a b c h : ℤ) (hc : 0 ≤ c) (ha : c ≤ a) (hb : c ≤ b) :
    2*h*c - a*b ≤ h^2 - (h-c)^2 := by
  nlinarith [mul_le_mul ha hb hc (hc.trans ha)]

/-- Both within-side penalty sums, using ordered distinct groups.
    Only one active group on each side can attain the upper bound. -/
theorem simultaneous (a b : ℤ) :
    a*b - a*(a-1) - b*(b-1) ≤ 1 ∧
    (a*b - a*(a-1) - b*(b-1) = 1 ↔ a = 1 ∧ b = 1) := by
  have key : 2 * (1 - (a*b - a*(a-1) - b*(b-1))) =
      (a-b)^2 + (a-1)^2 + (b-1)^2 := by ring
  have p := sq_nonneg (a-b)
  have q := sq_nonneg (a-1)
  have r := sq_nonneg (b-1)
  constructor
  · linarith
  constructor
  · intro h
    have h₁ : (a-1)^2 = 0 := by linarith
    have h₂ : (b-1)^2 = 0 := by linarith
    exact ⟨sub_eq_zero.mp (sq_eq_zero_iff.mp h₁), sub_eq_zero.mp (sq_eq_zero_iff.mp h₂)⟩
  · rintro ⟨rfl, rfl⟩
    norm_num

/-- Column on exactly one group pair, with the same active word on each side. -/
theorem localSlack (h c : ℤ) :
    h^2 - (2*h*c - c*c) = (h-c)^2 := by ring

/-- Alphabet A can be the disjoint pairs with nonempty row. For every
    optimizer, the projection onto each coordinate lies in a small set.
    The optimizer classes need neither independence nor disjointness. -/
theorem productCover {I A V : Type} [Fintype I] [Fintype A] [Fintype V]
    (allowed : V → I → Finset A) (B : ℕ)
    (size : ∀ v i, (allowed v i).card ≤ B)
    (cover : ∀ x : I → A, ∃ v, ∀ i, x i ∈ allowed v i) :
    Fintype.card A ^ Fintype.card I ≤ Fintype.card V * B ^ Fintype.card I := by
  classical
  let box (v : V) := Fintype.piFinset (allowed v)
  have volumes (v : V) : (box v).card ≤ B ^ Fintype.card I := by
    unfold box
    rw [Fintype.card_piFinset]
    calc
      _ ≤ ∏ _i : I, B := Finset.prod_le_prod' (fun i _ => size v i)
      _ = _ := by simp
  have all : (Finset.univ : Finset (I → A)) ⊆ Finset.univ.biUnion box := by
    intro x _
    obtain ⟨v, hv⟩ := cover x
    exact Finset.mem_biUnion.mpr ⟨v, Finset.mem_univ _, Fintype.mem_piFinset.mpr hv⟩
  calc
    _ = (Finset.univ : Finset (I → A)).card := by simp [Fintype.card_fun]
    _ ≤ _ := Finset.card_le_card all
    _ ≤ ∑ v, (box v).card := Finset.card_biUnion_le
    _ ≤ ∑ _v : V, B ^ Fintype.card I := Finset.sum_le_sum (fun v _ => volumes v)
    _ = _ := by simp

#print axioms pairBound
#print axioms simultaneous
#print axioms localSlack
#print axioms productCover

end NegativeMenus
