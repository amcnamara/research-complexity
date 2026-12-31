import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ApexPrefixes
open Finset

/-- X and Z are integer codes for prefix and tail. -/
def price (H t X Z : ℤ) := 2*H*t*X - H*X^2 + (t-X)*Z

theorem expose {H j X Z : ℤ} (hz : 0 ≤ Z) (small : Z < H) :
    price H j X Z ≤ H*j^2 ∧ (price H j X Z = H*j^2 ↔ X = j) := by
  have pos : 0 < H := by omega
  unfold price
  rcases lt_trichotomy X j with h|rfl|h
  · have m : H ≤ H*(j-X) := by nlinarith
    have sharp := mul_pos (show 0 < j-X by omega) (show 0 < H*(j-X)-Z by omega)
    exact ⟨by nlinarith, ⟨fun e => by nlinarith, fun e => by omega⟩⟩
  · exact ⟨by nlinarith, by simp; ring⟩
  · have m : H ≤ H*(X-j) := by nlinarith
    have sharp := mul_pos (show 0 < X-j by omega) (show 0 < H*(X-j)+Z by omega)
    exact ⟨by nlinarith, ⟨fun e => by nlinarith, fun e => by omega⟩⟩

theorem direction (H j X Z : ℤ) :
    price H (j+1) X Z - price H j X Z = 2*H*X + Z := by
  unfold price
  ring

theorem separates (H j Z Z' : ℤ) (h : Z ≠ Z') : 2*H*j + Z ≠ 2*H*j + Z' := by
  omega

/-- Every admitted index except possibly the two extremes has
    an admitted index to either side. No general position required. -/
def middle (s : Finset ℕ) (j : ℕ) : Prop :=
    j ∉ s ∨ ((∃ i ∈ s, i < j) ∧ (∃ k ∈ s, j < k))

theorem extremes (s : Finset ℕ) :
    ∃ bad : Finset ℕ, bad.card ≤ 2 ∧ ∀ j ∉ bad, middle s j := by
  classical
  let L := s.filter fun i => ∀ k ∈ s, i ≤ k
  let R := s.filter fun i => ∀ k ∈ s, k ≤ i
  have hl : L.card ≤ 1 := by
    apply card_le_one.mpr
    intro i a k b
    obtain ⟨hi, le⟩ := mem_filter.mp a
    obtain ⟨hk, ge⟩ := mem_filter.mp b
    exact le_antisymm (le k hk) (ge i hi)
  have hr : R.card ≤ 1 := by
    apply card_le_one.mpr
    intro i a k b
    obtain ⟨hi, le⟩ := mem_filter.mp a
    obtain ⟨hk, ge⟩ := mem_filter.mp b
    exact le_antisymm (ge i hi) (le k hk)
  refine ⟨L ∪ R,(card_union_le _ _).trans (by omega),?_⟩
  intro j hj
  apply or_iff_not_imp_left.mpr
  intro jj
  have a := not_not.mp jj
  constructor
  · by_contra! no
    exact hj (mem_union.mpr (.inl (mem_filter.mpr ⟨a,no⟩)))
  · by_contra! no
    exact hj (mem_union.mpr (.inr (mem_filter.mpr ⟨a,no⟩)))

theorem common (ss : List (Finset ℕ)) :
    ∃ bad : Finset ℕ, bad.card ≤ 2 * ss.length ∧
      ∀ j ∉ bad, ∀ s ∈ ss, middle s j := by
  induction ss with
  | nil => exact ⟨∅, by simp, by simp⟩
  | cons s t ih =>
    obtain ⟨A, ha, pa⟩ := extremes s
    obtain ⟨B, hb, pb⟩ := ih
    refine ⟨A ∪ B, (card_union_le _ _).trans ?_, ?_⟩
    · rw [List.length_cons]
      omega
    · intro j ne z hz
      rcases List.mem_cons.mp hz with rfl|h
      · exact pa j (fun h => ne (mem_union.mpr (.inl h)))
      · exact pb j (fun h => ne (mem_union.mpr (.inr h))) z h

theorem survive (q : ℕ) (ss : List (Finset ℕ)) :
    ∃ J : Finset ℕ, (2^q : ℕ) ≤ J.card + 2 * ss.length ∧
      ∀ j ∈ J, j < 2^q ∧ ∀ s ∈ ss, middle s j := by
  obtain ⟨B,c,p⟩ := common ss
  refine ⟨range (2^q) \ B, ?_, ?_⟩
  · have sub : range (2^q) ⊆ (range (2^q) \ B) ∪ B := by
      intro j hj
      by_cases h : j ∈ B
      · exact mem_union.mpr (.inr h)
      · exact mem_union.mpr (.inl (mem_sdiff.mpr ⟨hj,h⟩))
    have h := (card_le_card sub).trans (card_union_le _ _)
    rw [card_range] at h
    omega
  · intro j hj
    obtain ⟨h,e⟩ := mem_sdiff.mp hj
    exact ⟨mem_range.mp h,p j e⟩

/-- At a retained equality every tied row annihilates the
    direction, including simultaneous ties. -/
theorem active_flat {s : Finset ℕ} {j : ℕ} (kept : middle s j) (inside : j ∈ s)
    (a b : ℝ) (valid : ∀ i ∈ s, 0 ≤ a + i*b) (tie : a + j*b = 0) :
    b = 0 := by
  obtain ⟨⟨i,hi,ij⟩,k,hk,jk⟩ := kept.resolve_left (not_not.mpr inside)
  have x : (i : ℝ) < j := by exact_mod_cast ij
  have y : (j : ℝ) < k := by exact_mod_cast jk
  rcases lt_trichotomy b 0 with neg|zero|pos
  · linarith [mul_lt_mul_of_neg_right y neg, valid k hk]
  · exact zero
  · linarith [mul_lt_mul_of_pos_right x pos, valid i hi]

/-- On the three prices u+ε(v-d), u+εv, u+ε(v+d) the identity
    and local concavity give the midpoint test for the projected
    face difference. The constant and linear offsets cancel. -/
theorem face_test (ε H Y C A B : ℝ) (y c j g : ℤ → ℝ)
    (pos : 0 < ε)
    (id : ∀ i, i = -1 ∨ i = 0 ∨ i = 1 →
      H+ε*y i+g i = Y+ε*(c i+A+i*B)+C+ε*j i)
    (concave : g (-1)+g 1 ≤ 2*g 0)
    (convex : 2*j 0 ≤ j (-1)+j 1) :
    2*(y 0-c 0) ≤ (y (-1)-c (-1))+(y 1-c 1) := by
  have a := id (-1) (.inl rfl)
  have b := id 0 (.inr (.inl rfl))
  have d := id 1 (.inr (.inr rfl))
  norm_num at a b d
  apply le_of_mul_le_mul_left _ pos
  linarith [mul_le_mul_of_nonneg_left convex pos.le]

/-- Across an arrangement wall the linear-piece difference is a
    multiple of its normal. A nonzero transverse test fixes the sign. -/
theorem oriented (c rate jump : ℝ) (hne : rate ≠ 0)
    (test : 0 ≤ c*|rate|) (orientation : 0 ≤ jump) : 0 ≤ c*jump := by
  have h := nonneg_of_mul_nonneg_left test (abs_pos.mpr hne)
  exact mul_nonneg h orientation

#print axioms expose
#print axioms direction
#print axioms separates
#print axioms extremes
#print axioms common
#print axioms survive
#print axioms active_flat
#print axioms face_test
#print axioms oriented
end ApexPrefixes
