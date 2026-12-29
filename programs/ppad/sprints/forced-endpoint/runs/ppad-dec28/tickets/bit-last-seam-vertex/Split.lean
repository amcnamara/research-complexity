import Mathlib.Data.Finset.Max

namespace SeamSplit

def prev (S : Finset ℤ) := S ∪ S.image (fun x => x+1)

-- Two eligible heights separated by an ineligible one. The shifted
-- maximum below the hole and the shifted overall maximum are both new.
theorem gap (S : Finset ℤ) (l h p : ℤ)
    (hl : l ∈ S) (hh : h ∈ S) (hp : p ∉ S)
    (ha : l < p) (hb : p < h) :
    S.card+2 ≤ (prev S).card := by
  let B := S.filter (fun i => i < p)
  have hn : B.Nonempty := ⟨l, Finset.mem_filter.mpr ⟨hl, ha⟩⟩
  let y := B.max' hn
  have hy : y ∈ S ∧ y < p := Finset.mem_filter.mp (B.max'_mem hn)
  let z := S.max' ⟨h,hh⟩
  have hz : z ∈ S := S.max'_mem _
  have hz' : h ≤ z := Finset.le_max' _ _ hh
  have fresh : y+1 ∉ S := by
    intro he
    have he' : y+1 < p := by
      have : y+1 ≠ p := by intro e; rw [e] at he; exact hp he
      omega
    have elt : y+1 ∈ B := Finset.mem_filter.mpr ⟨he,he'⟩
    have : y+1 ≤ y := Finset.le_max' B _ elt
    omega
  have fresh' : z+1 ∉ insert (y+1) S := by
    intro he
    rcases Finset.mem_insert.mp he with he'|he'
    · omega
    · have : z+1 ≤ z := Finset.le_max' S _ he'
      omega
  have incl : insert (z+1) (insert (y+1) S) ⊆ prev S := by
    intro i hi
    rcases Finset.mem_insert.mp hi with rfl|u
    · exact Finset.mem_union_right _
        (Finset.mem_image.mpr ⟨z,hz,rfl⟩)
    rcases Finset.mem_insert.mp u with rfl|v
    · exact Finset.mem_union_right _
        (Finset.mem_image.mpr ⟨y,hy.1,rfl⟩)
    · exact Finset.mem_union_left _ v
  have e := Finset.card_le_card incl
  rw [Finset.card_insert_of_not_mem fresh',
      Finset.card_insert_of_not_mem fresh] at e
  exact e

-- The upper endpoint is present. With a vacancy, either the low
-- endpoint is absent or an internal gap contributes an extra site.
theorem lower (S : Finset ℤ) (l p h : ℤ)
    (hl : l ∈ S) (hh : h ∈ S) (hp : p ∉ S) (ha : l ≤ p) (hb : p ≤ h) :
    S.card+2 ≤ (prev S).card := by
  have : l ≠ p := by intro e; subst l; exact hp hl
  have : h ≠ p := by intro e; subst h; exact hp hh
  exact gap S l h p hl hh hp (by omega) (by omega)

theorem clipped (n m i j k : ℤ)
    (cut : n+2-i-(1-j) ≤ k) :
    (m+j-i)-k ≤ (m-n)-1 := by omega

-- A band with no heights below or above the absent site cannot
-- acquire any such height in one step without crossing the path.
theorem separate (x y i j : ℤ) (hx : x = y ∨ x = y+1)
    (hi : i = j ∨ i = j+1) :
    (y < j → x ≤ i) ∧ (y > j → x ≥ i) := by omega

-- One marked layer per candidate, each strictly inside its join.
theorem spacing (a b m d e : ℤ)
    (hx : 4*a < d ∧ d < 4*a+6)
    (hy : 4*b < e ∧ e < 4*b+6)
    (hm : 1 ≤ m ∧ e-d < m) :
    b-a+1 ≤ m/4+2 := by omega

theorem capacity (T k r : ℤ) (big : 69 ≤ T)
    (small : k < 2*T-10)
    (order : T-r/4 + max 0 (T-r/2) ≤ k) :
    (2*T-10)+14 ≤ r+1+k ∧ 0 < 2*T-10 := by omega

theorem finish (W g u b c paid saved k r more L extra : ℤ)
    (trigger : W ≤ u+(1-extra)+L)
    (loss : L ≤ b+extra-paid+14)
    (supply : g+14 ≤ r+1+k) (order : k = paid+saved)
    (budget : u+b+c+1+more ≤ W+g-1) :
    1 ≤ r+1-(c-saved)-more := by omega

#print axioms gap
#print axioms lower
#print axioms clipped
#print axioms separate
#print axioms spacing
#print axioms capacity
#print axioms finish
end SeamSplit
