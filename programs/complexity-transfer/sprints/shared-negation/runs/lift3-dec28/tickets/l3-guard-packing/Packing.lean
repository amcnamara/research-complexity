import Mathlib.Data.Finset.Max
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace GuardPacking

-- On one slice use an injected flag for each candidate early label.
-- Cut can optionally accept the highest (clipped) positive levels.
def Paid (R D : X → Prop) (out : X → Bool) :=
  (∀ x, R x → out x = true) ∧ (∀ x, D x → out x = false)

def Match (label : X → ℕ) (flag : ℕ → X → Bool) (x : X) :=
  flag (label x) x = true ∧ ∀ a, flag a x = true → label x ≤ a

theorem forced {X : Type} (R D regular : X → Prop) (label wt : X → ℕ)
    (lo top d : ℕ) (flag : ℕ → X → Bool) (cut hit : X → Bool)
    (on : ∀ x, R x → lo ≤ label x → flag (label x) x = true)
    (off : ∀ x, D x → ∀ a, a < label x → flag a x = false)
    (strict : ∀ x, ∀ a, flag a x = true → a < label x → cut x = true)
    (clipped : ∀ x, R x → lo ≤ label x → ¬ regular x → cut x = true)
    (reject : ∀ x, D x → cut x = true → ∃ a, flag a x = true ∧ a < label x)
    (near : ∀ x, R x → top < wt x + d → hit x = true)
    (miss : ∀ x, D x → hit x = false)
    (hard : ¬ Paid R D (fun x => hit x || cut x)) :
    ∃ x, R x ∧ wt x + d ≤ top ∧
        (label x < lo ∨ (regular x ∧ Match label flag x)) := by
  classical
  by_contra none
  apply hard
  constructor
  · intro x hx
    by_cases far : wt x + d ≤ top
    · have inside : lo ≤ label x := le_of_not_gt fun h => none ⟨x,hx,far,Or.inl h⟩
      by_cases value : cut x = true
      · simp [value]
      have reg : regular x := by_contra fun h => value (clipped x hx inside h)
      exact False.elim (none ⟨x,hx,far,Or.inr ⟨reg,on x hx inside,
        fun a ha => le_of_not_gt fun less => value (strict x a ha less)⟩⟩)
    · simp [near x hx (by omega)]
  · intro x hx
    have low : cut x ≠ true := by
      intro yes
      obtain ⟨a,ha,lt⟩ := reject x hx yes
      rw [off x hx a lt] at ha
      contradiction
    simp [miss x hx, Bool.eq_false_iff.mpr low]

-- Flags of the same interval are evaluated on the same product.
theorem aligned {X : Type} (label : X → ℕ) (flag : ℕ → X → Bool) (x y : X)
    (hx : Match label flag x) (hy : Match label flag y)
    (down : label y ≤ label x)
    (mono : ∀ a, flag a y = true → flag a x = true) :
    label x = label y :=
  le_antisymm (hx.2 _ (mono _ hy.1)) down

-- A matched pair of weight-shifted prefixes pays for real weight loss
-- even when the integer transcript drop rounds to zero.
theorem rounded (x y a b w B : ℕ) (width : 0 < w) (span : 0 < B)
    (old : b ≤ a)
    (same : (a + x/w)/B = (b + y/w)/B) :
    x < y + B*w := by
  by_contra fail
  have lower := Nat.div_le_div_right (c := w) (show y + B*w ≤ x by omega)
  rw [Nat.add_mul_div_right _ _ width] at lower
  have move := Nat.div_le_div_right (c := B) (show b + y/w + B ≤ a + x/w by omega)
  rw [Nat.add_div_right _ span] at move
  omega

-- A contiguous run of matched saves has index diameter at most k.
-- Encode an entry by 0 and later saves by their index since entry.
theorem packing (m r k : ℕ) (region : ℕ → ℕ)
    (start : region 0 < r)
    (order : ∀ i ≤ m, ∀ j ≤ i, region i ≤ region j)
    (width : ∀ i j, i < j → j ≤ m → region i = region (i+1) →
      region i = region j → j-i ≤ k+1) :
    m+1 ≤ r*(k+2) := by
  let S := Finset.range (m+1)
  let block := fun b => S.filter (fun i => region i = b)
  have bound (b : ℕ) : (block b).card ≤ k+2 := by
    by_cases h : (block b).Nonempty
    · let a := (block b).min' h
      have ha : a ∈ block b := Finset.min'_mem _ _
      obtain ⟨_,eq⟩ := Finset.mem_filter.mp ha
      have sub : block b ⊆ (Finset.range (k+2)).image (fun i => i+a) := by
        intro j hj
        have small : a ≤ j := Finset.min'_le _ _ hj
        obtain ⟨hb,eqj⟩ := Finset.mem_filter.mp hj
        have lim := Finset.mem_range.mp hb
        refine Finset.mem_image.mpr ⟨j-a, Finset.mem_range.mpr ?_, by omega⟩
        by_cases ha' : a < j
        · have l := order (a+1) (by omega) a (by omega)
          have g := order j (by omega) (a+1) (by omega)
          have t := width a j ha' (by omega) (by omega) (by omega)
          omega
        · omega
      exact (Finset.card_le_card sub).trans
        (Finset.card_image_le.trans (le_of_eq (Finset.card_range _)))
    · simp [Finset.not_nonempty_iff_eq_empty.mp h]
  have sub : S ⊆ (Finset.range r).biUnion block := by
    intro i hi
    have le := Finset.mem_range.mp hi
    have g := order i (by omega) 0 (by omega)
    exact Finset.mem_biUnion.mpr ⟨region i,Finset.mem_range.mpr (by omega),
      Finset.mem_filter.mpr ⟨hi,rfl⟩⟩
  calc
    m+1 = S.card := (Finset.card_range _).symm
    _ ≤ _ := Finset.card_le_card sub
    _ ≤ _ := Finset.card_biUnion_le
    _ ≤ ∑ _b ∈ Finset.range r, (k+2) := Finset.sum_le_sum (fun b _ => bound b)
    _ = r*(k+2) := by simp

#print axioms forced
#print axioms aligned
#print axioms rounded
#print axioms packing
end GuardPacking
