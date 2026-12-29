import Mathlib.Data.Finset.Max

/-! Each successive column is either level with the preceding site
or one row lower. Normalize by subtracting the reference lift at
the first site. -/
namespace SeamCone

def pulse (d j y : Int) := if y = j then -d else 0
def rises (p : Int) := p = 0 ∨ p = 1

def full (a b c : Int) : Int :=
  if a%3 = b%3 ∨ b%3 = c%3 ∨ a%3 = c%3 then 0 else
    if (b-a)%3 = 1 then 1 else -1

def square (δ down y : Int) (left right : Bool) :=
  let l := fun t => t + (if left then pulse (2-δ) 0 t else 0)
  let r := fun t => t+δ + (if right then pulse (1+δ) (-down) t else 0)
  (full (l y) (r y) (l (y+1)), full (r (y+1)) (l (y+1)) (r y))

-- All cells touched by either active site start within these three offsets.
theorem inside (δ k y : Int) (hd : rises δ) (hk : rises k)
    (hy : -2 ≤ y ∧ y ≤ 0) :
    square δ k y true true = (0, 0) := by
  have ys : y = -2 ∨ y = -1 ∨ y = 0 := by omega
  rcases hd with rfl|rfl <;> rcases hk with rfl|rfl <;>
    rcases ys with rfl|rfl|rfl <;> decide

theorem terminal (δ : Int) (hd : rises δ) :
    square δ 0 (-1) true false = (0,1) ∧ square δ 0 0 true false = (0,0) := by
  rcases hd with rfl|rfl <;> decide

def radius (W x y : Int) := min (min x (2*W-x)) (min y (2*W-y))
def raw (W x y : Int) := y+x/2-3*W/2

theorem star (W x y : Int) (hw : 20 ≤ W) (he : W%2 = 0)
    (hx : 3 ≤ x ∧ x ≤ W) (hy : 3*W/2-x ≤ y ∧ y ≤ 3*W/2-1) :
    -radius W x y ≤ raw W x y ∧ raw W x y ≤ radius W x y := by
  unfold radius raw
  omega

theorem far (W x y : Int) (hw : 20 ≤ W) (he : W%2 = 0)
    (hx : W-1 ≤ x ∧ x ≤ W) (hy : 3*W/2-x ≤ y ∧ y ≤ 3*W/2-2) :
    -radius W (x+1) y ≤ raw W (x+1) y ∧ raw W (x+1) y ≤ radius W (x+1) y := by
  unfold radius raw
  omega

-- Lower bound on the number of surviving positions after one layer.
theorem step (S F : Finset ℤ) (hs : S.Nonempty) :
    S.card+1 ≤ ((S ∪ S.image (fun t => t-1)) \ F).card + F.card := by
  let m := S.min' hs
  have fresh : m-1 ∉ S := by
    intro h
    have e : m ≤ m-1 := Finset.min'_le S _ h
    omega
  have sub : insert (m-1) S ⊆ S ∪ S.image (fun t => t-1) := by
    intro x hx
    rcases Finset.mem_insert.mp hx with rfl|h
    · exact Finset.mem_union_right _ (Finset.mem_image.mpr ⟨m, S.min'_mem hs, rfl⟩)
    · exact Finset.mem_union_left _ h
  let T := S ∪ S.image (fun t => t-1)
  have incl : T ⊆ (T \ F) ∪ F := by
    intro x hx
    by_cases h : x ∈ F
    · exact Finset.mem_union_right _ h
    · exact Finset.mem_union_left _ (Finset.mem_sdiff.mpr ⟨hx,h⟩)
  rw [← Finset.card_insert_of_not_mem fresh]
  exact (Finset.card_le_card sub).trans ((Finset.card_le_card incl).trans
    (Finset.card_union_le _ _))

#print axioms inside
#print axioms terminal
#print axioms star
#print axioms far
#print axioms step
end SeamCone
